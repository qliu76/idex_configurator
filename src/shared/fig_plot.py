import logging
import pyqtgraph as pg
import PySide6.QtCore as qtc
from PySide6.QtGui import QFont
from PySide6.QtWidgets import QFrame

log = logging.getLogger(__name__)


class Pyqtfig:
    def __init__(
        self,
        background: str = "w",
        p_list: list = [],
        uv_list: list = [],
        title: str = "",
        xlabel: str = "",
        ylabel: str = "",
        y2label: str = "",
        with_legend: bool = False,
    ) -> None:
        """
        initiate Pyqtfig class

        Args:
            background (str, optional): background color. Defaults to "w".
            p_list (list): pressure name list. Defaults to empty list.
            uv_list (list): uv name list. Defaults to empty list.
            title (str, optional): plot title. Defaults to "".
            xlabel (str, optional): plot x axis label. Defaults to "".
            ylabel (str, optional): plot y axis label. Defaults to "".
            y2label (str, optional): y2 axis label. Defaults to "".
            with_legend (bool, optional): w/wo legend. Defaults to False.
        """
        super(Pyqtfig, self).__init__()
        self.p_list = p_list
        self.uv_list = uv_list
        self.background = background
        self.title = title
        self.xlabel = xlabel
        self.ylabel = ylabel
        self.y2label = y2label
        self.with_legend = with_legend

        styles = {"font-size": "18px"}
        tick_font = QFont("Times", 10, QFont.Bold)
        self.canvas = pg.PlotWidget()
        grid = pg.GridItem()
        grid.setPen(color="grey")
        self.canvas.addItem(grid)
        self.canvas.setContentsMargins(0, 0, 0, 0)
        self.p1 = self.canvas.plotItem
        self.p1.hideButtons()
        self.y_axis = self.p1.getAxis("left")
        self.x_axis = self.p1.getAxis("bottom")
        self.y_axis.setTickFont(tick_font)
        self.y_axis.setStyle(tickTextOffset=10)
        self.x_axis.setTickFont(tick_font)
        self.canvas.setBackground(self.background)
        self.pen1 = pg.mkPen(color="k", width=2)
        self.canvas.setTitle(self.title, color="black", size="18pt")
        self.y_axis.setLabel(self.ylabel, **styles)
        self.x_axis.setLabel(self.xlabel, **styles)

        if self.with_legend:
            self.canvas.addLegend()

    def initialization(self) -> None:
        """
        initialize the lines in the plot
        """
        count = 0
        if len(self.p_list) != 0:
            count += 1
        if len(self.uv_list) != 0:
            count += 1
        self.line_count = count
        if self.line_count == 2:
            style2 = {"font-size": "18px", "color": "red"}
            self.canvas.showAxis("right")
            self.vb2 = pg.ViewBox()
            self.p1.scene().addItem(self.vb2)
            self.ax2 = self.p1.getAxis("right")
            self.ax2.linkToView(self.vb2)
            tick_font = QFont("Times", 10, QFont.Bold)
            self.ax2.setTickFont(tick_font)
            self.vb2.setXLink(self.p1)
            self.ax2.setLabel(self.y2label, **style2)
            self.pen2 = pg.mkPen(color="red", width=2)

        if len(self.p_list) != 0:
            self.pressure_lines = {}
            for pressure in self.p_list:
                self.pressure_lines[pressure] = self.canvas.plot(
                    [],
                    [],
                    name=pressure,
                    pen=self.pen1,
                )
        if len(self.uv_list) != 0:
            self.uv_lines = {}
            for uv_name in self.uv_list:
                self.uv_lines[uv_name] = self.canvas.plot(
                    [],
                    [],
                    name=uv_name,
                    pen=self.pen2,
                )
                self.vb2.addItem(self.uv_lines[uv_name])
            self.p1.vb.sigResized.connect(self.updateViews)

    def updateViews(self) -> None:
        """
        update view if 2nd axis exists
        """
        self.vb2.setGeometry(self.p1.vb.sceneBoundingRect())
        self.vb2.linkedViewChanged(self.p1.vb, self.vb2.XAxis)


class VLine(QFrame):
    """
    class for building vertical lines.
    this is a subclass of QFrame, and used to divide sections in status bar
    """

    def __init__(self) -> None:
        super(VLine, self).__init__()
        self.setFrameShape(QFrame.VLine)
        self.setFrameShadow(QFrame.Sunken)


class Plot_fig:
    """
    class for building a real time plot
    inherited from qtc.QObject
    """

    def __init__(self, p_list, uv_list) -> None:
        """
        initiate a canvas to draw real time plot

        Parameters
        ----------
        p_list (list): pressure name list..
        uv_list (list/): uv name list.
        """
        super(Plot_fig, self).__init__()
        self.rt_plot_fig = Pyqtfig(
            background="w",
            p_list=p_list,
            uv_list=uv_list,
            title="Real Time Plot",
            xlabel="Time (sec)",
            ylabel="Pressure (psi)",
            y2label="UV (mAu)",
            with_legend=True,
        )
        self.plot_vline: bool = False
        self.vline1s: list = []

    @qtc.Slot(bool)
    def draw_vline(self, new_line: bool) -> None:
        """
        whether to draw a vertical line

        Parameters
        ----------
        new_line : bool
            whether to draw a new vertical line
            and set self.plot_vline to new_line.
        """
        self.plot_vline = new_line

    @qtc.Slot(bool)
    def delete_vlines(self, to_delete: bool) -> None:
        """
        delete all vertical line in the figure

        Parameters
        ----------
        to_delete : bool
            True: delete all vertical lines
        """
        if to_delete:
            for vline in self.vline1s:
                self.rt_plot_fig.canvas.removeItem(vline)
            self.vline1s.clear()

    @qtc.Slot(list, list, list)
    def plot_update(
        self,
        time: list[float],
        pressure: list[list[float]],
        uv: list[list[float]],
    ) -> None:
        """
        plot real time pressure and UV curves

        Parameters
        ----------
        time : list[float]
            time array
        pressure : list[float]
            pressure array
        uv : list[float]
            uv adsorption unit array
        """
        if len(pressure) > 0:
            if len(pressure[0] > 0):
                for i, pressure_data in enumerate(pressure):
                    self.rt_plot_fig.pressure_lines[
                        self.rt_plot_fig.p_list[i]
                    ].setData(time, pressure_data)
        if len(uv) > 0:
            if len(uv[0] > 0):
                for i, uv_data in enumerate(uv):
                    self.rt_plot_fig.uv_lines[
                        self.rt_plot_fig.uv_list[i]
                    ].setData(time, uv_data)

        if self.plot_vline:
            vline1 = self.rt_plot_fig.p1.addLine(
                x=time[-1], pen={"color": "#6080b3"}
            )
            self.vline1s.append(vline1)
            self.plot_vline = False
