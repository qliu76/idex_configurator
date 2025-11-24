import logging
import pyqtgraph as pg
import PySide6.QtCore as qtc
from PySide6.QtGui import QFont
from PySide6.QtWidgets import QFrame

log = logging.getLogger(__name__)


class widget_plot(pg.PlotWidget):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.view_box = self.getPlotItem().getViewBox()
        self.view_box.enableAutoRange()
        self.set_autorange = True

    def mouseDoubleClickEvent(self, event):
        self.view_box.enableAutoRange()
        self.set_autorange = True
        event.accept()

    def wheelEvent(self, event):
        self.view_box.disableAutoRange()
        self.set_autorange = False
        super().wheelEvent(event)
        event.accept()


class Pyqtfig:
    def __init__(
        self,
        background: str = "w",
        y1_list: list = [],
        y2_list: list = [],
        title: str = "",
        xlabel: str = "",
        ylabel: str = "",
        # y2label: str = "",
        with_legend: bool = True,
    ) -> None:
        """
        initiate Pyqtfig class

        Args:
            background (str, optional): background color. Defaults to "w".
            y1_list (list): y1 name list. Defaults to empty list.
            y2_list (list): y2 name list. Defaults to empty list.
            title (str, optional): plot title. Defaults to "".
            xlabel (str, optional): plot x axis label. Defaults to "".
            ylabel (str, optional): plot y axis label. Defaults to "".
            y2label (str, optional): y2 axis label. Defaults to "".
            with_legend (bool, optional): w/wo legend. Defaults to True.
        """
        super(Pyqtfig, self).__init__()
        self.colors = [
            "#1f77b4",
            "#ff7f0e",
            "#2ca02c",
            "#d62728",
            "#9467bd",
            "#8c564b",
            "#e377c2",
            "#7f7f7f",
            "#bcbd22",
            "#17becf",
        ]
        self.y1_list = y1_list
        self.y2_list = y2_list
        self.background = background
        self.title = title
        self.xlabel = xlabel
        self.ylabel = ylabel
        # self.y2label = y2label
        self.with_legend = with_legend

        styles = {"font-size": "20px"}
        tick_font = QFont("Times", 10, QFont.Bold)
        self.canvas = widget_plot()
        grid = pg.GridItem()
        grid.setPen(color="grey")
        self.canvas.addItem(grid)
        self.canvas.setContentsMargins(0, 0, 0, 0)
        self.p1 = self.canvas.plotItem
        self.p1.hideButtons()
        self.p1.showGrid(x=True, y=True)
        self.y_axis = self.p1.getAxis("left")
        self.x_axis = self.p1.getAxis("bottom")
        self.y_axis.setTickFont(tick_font)
        self.y_axis.setStyle(tickTextOffset=10)
        self.x_axis.setTickFont(tick_font)
        self.canvas.setBackground(self.background)
        self.canvas.setTitle(self.title, color="black", size="18pt")
        self.y_axis.setLabel(self.ylabel, **styles)
        self.x_axis.setLabel(self.xlabel, **styles)
        self.y1_lines = {}
        self.y2_lines = {}
        self.ax2 = self.p1.getAxis("right")
        tick_font = QFont("Times", 10, QFont.Bold)
        self.ax2.setTickFont(tick_font)
        if self.with_legend:
            self.canvas.addLegend(brush=pg.mkBrush(255, 255, 255, 100))

    def initialization(self) -> None:
        """
        initialize the lines in the plot
        """
        count = 0
        if len(self.y1_list) != 0:
            count += 1
            self.ylabel = self.y1_list[0]
        if len(self.y2_list) != 0:
            count += 1
            self.y2label = self.y2_list[0]
        self.y_count = count
        self.y1_line_number = 0
        self.p1.vb.setMouseEnabled(y=True)
        self.p1.vb.setMouseMode(self.p1.vb.PanMode)
        self.p1.vb.sigResized.emit(self.p1.vb)
        if self.y_count == 2:
            self.p1.showAxis("right")
            # style2 = {"font-size": "18px", "color": "red"}
            self.canvas.showAxis("right")
            self.vb2 = pg.ViewBox()
            self.p1.scene().addItem(self.vb2)
            self.ax2.linkToView(self.vb2)
            self.vb2.setXLink(self.p1)
            # self.ax2.setLabel(self.y2label, **style2)
            self.pen2 = pg.mkPen(color="red", width=2)
            self.p1.vb.sigResized.connect(self.updateViews)
        else:
            self.p1.hideAxis("right")
        if len(self.y1_list) != 0:
            self.y1_lines = {}
            for i, line_name in enumerate(self.y1_list):
                if i < 3:
                    pen_color = self.colors[i]
                else:
                    if len(self.y2_list) != 0:
                        pen_color = pg.intColor(i-4)
                    else:
                        if i > 7:
                            pen_color = pg.intColor(i-8)
                        else:
                            pen_color = self.colors[i]
                self.y1_lines[line_name] = self.canvas.plot(
                    [],
                    [],
                    name=line_name,
                    pen=pg.mkPen(color=pen_color, width=2),
                )
                self.y1_line_number += 1
                self.p1.vb.addItem(self.y1_lines[line_name])
        if len(self.y2_list) != 0:
            self.y2_lines = {}
            for i, line_name in enumerate(self.y2_list):
                if i > 3:
                    pen_color = pg.intColor(self.y1_line_number + i)
                else:
                    pen_color = self.colors[i+4]
                self.y2_lines[line_name] = self.canvas.plot(
                    [],
                    [],
                    name=line_name + " ---->",
                    pen=pg.mkPen(color=pen_color, width=2),
                )
                self.vb2.addItem(self.y2_lines[line_name])
                self.p1.vb.sigResized.emit(self.p1.vb)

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

    def __init__(self, y1_list, y2_list) -> None:
        """
        initiate a canvas to draw real time plot

        Parameters
        ----------
        y1_list (list): pressure name list..
        y2_list (list/): uv name list.
        """
        super(Plot_fig, self).__init__()
        self.rt_plot_fig = Pyqtfig(
            background="w",
            y1_list=y1_list,
            y2_list=y2_list,
            title="Real Time Plot",
            xlabel="Time (sec)",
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
        y1_data_list: list[list[float]],
        y2_data_list: list[list[float]],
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
        if len(y1_data_list) > 0:
            if len(y1_data_list[0] > 0):
                for i, y1_data in enumerate(y1_data_list):
                    self.rt_plot_fig.y1_lines[
                        self.rt_plot_fig.y1_list[i]
                    ].setData(time, y1_data)
            if self.rt_plot_fig.canvas.set_autorange:
                self.rt_plot_fig.p1.vb.autoRange(
                    padding=0.2,
                    items=self.rt_plot_fig.y1_lines.values()
                )
            else:
                self.rt_plot_fig.p1.vb.disableAutoRange()
        if len(y2_data_list) > 0:
            if len(y2_data_list[0] > 0):
                for i, y2_data in enumerate(y2_data_list):
                    self.rt_plot_fig.y2_lines[
                        self.rt_plot_fig.y2_list[i]
                    ].setData(time, y2_data)
            if self.rt_plot_fig.canvas.set_autorange:
                self.rt_plot_fig.vb2.autoRange(
                    padding=0.2,
                    items=self.rt_plot_fig.y2_lines.values()
                )
            else:
                self.rt_plot_fig.vb2.disableAutoRange()
        if self.plot_vline:
            vline1 = self.rt_plot_fig.p1.addLine(
                x=time[-1], pen={"color": "#6080b3"}
            )
            self.vline1s.append(vline1)
            self.plot_vline = False
