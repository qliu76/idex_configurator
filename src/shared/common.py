import PySide6.QtCore as qtc
import logging

from PySide6.QtWidgets import (
    QGraphicsPixmapItem,
    QGraphicsTextItem
)
from PySide6.QtGui import QPixmap, QFont, QColor


log = logging.getLogger(__name__)


class Worker(qtc.QRunnable):
    """
    Worker class inherited from qtc.QRunnable
    """

    def __init__(self, function, *args, **kwargs):
        super(Worker, self).__init__()
        self.function = function
        self.args = args
        self.kwargs = kwargs

    @qtc.Slot()
    def run(self) -> None:
        """
        run function in a Worker thread
        """
        self.function(*self.args, *self.kwargs)


class idex_item(QGraphicsPixmapItem):
    """
    class to generate a picture of the idex component and put it graphic view

    """
    def __init__(self,
                 image_path: str,
                 label: str,
                 status: str,
                 scene: object):
        super().__init__()
        self.label: str = label
        self.status: str = status
        self.image_path: str = image_path
        self.view_scene: object = scene
        self.draw()

    def draw(self) -> None:
        """
        draw the image
        """
        pixmap_or = QPixmap(self.image_path)
        self.pix_map = pixmap_or.scaled(150, 150)
        self.pixmap_item = QGraphicsPixmapItem(self.pix_map)
        self.pixmap_item.setFlag(QGraphicsPixmapItem.ItemIsMovable)
        self.view_scene.addItem(self.pixmap_item)

        self.set_label(self.label)
        self.set_status(self.status)

    def set_label(self, label: str) -> None:
        """
        set the labe of the icon

        Args:
            label (str): label to add to the item
        """
        self.label = label
        self.view_scene.removeItem(self.pixmap_item)
        self.label_item = QGraphicsTextItem(label, self.pixmap_item)
        self.label_item.setDefaultTextColor(QColor("black"))
        self.label_item.setFont(QFont("Arial", 10))
        label_length = self.label_item.boundingRect().width()
        self.label_item.setPos(
            (self.pix_map.width() - label_length) / 2,
            self.pix_map.height(),
        )
        self.view_scene.addItem(self.pixmap_item)

    def set_status(self, status: str) -> None:
        """
        set the status of the item under the icon

        Args:
            status (str): status of the item
        """
        self.status = status
        self.view_scene.removeItem(self.pixmap_item)
        self.status_item = QGraphicsTextItem(status, self.pixmap_item)
        self.status_item.setDefaultTextColor(QColor("red"))
        self.status_item.setFont(QFont("Arial", 10))
        status_length = self.status_item.boundingRect().width()
        status_height = self.status_item.boundingRect().height()
        self.status_item.setPos(
            (self.pix_map.width() - status_length) / 2,
            self.pix_map.height() + status_height,
        )
        self.view_scene.addItem(self.pixmap_item)

    def set_pic(self, image_path: str) -> None:
        """
        set the picture of the item

        Args:
            image_path (str): change the piture of the item
                                to picture specified in image_path
        """
        pos = self.pixmap_item.pos()
        self.view_scene.removeItem(self.pixmap_item)
        self.image_path = image_path
        self.draw()
        self.set_position(pos.x(), pos.y())

    def set_position(self, x: int, y: int) -> None:
        """
        set the position of the picture in the scene

        Args:
            x (int): x position
            y (int): y position
        """
        self.pixmap_item.setPos(x, y)

    def get_position(self) -> tuple:
        """
        get the position of the item

        Returns:
            tuple: (x position, y position)
        """
        return (self.pixmap_item.pos().x(), self.pixmap_item.pos().y())
