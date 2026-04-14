import os
import sys
import pygame as pg

os.chdir(os.path.dirname(os.path.abspath(__file__)))


def main():
    pg.display.set_caption("はばたけ！こうかとん")
    screen = pg.display.set_mode((800, 600))
    clock  = pg.time.Clock()
    # 練習1 画像をロード
    bg_img = pg.image.load("fig/pg_bg.jpg")
    # 練習3: こうかとんの画像をロードして、左右反転jする
    kt_img = pg.image.load("fig/3.png")
    kt_img = pg.transform.flip(kt_img, True, False)
    tmr = 0

    # 練習5 背景を動かす
    x = 0
    while True:
        for event in pg.event.get():
            if event.type == pg.QUIT: return
        x -= 20
        #練習2 スクリーンSurfaceにblitする
        screen.blit(bg_img, [x, 0])
        # 練習4 こうかとんのSurfaceをBlitoする
        screen.blit(kt_img, (300, 200))
        pg.display.update()
        tmr += 1        
        # 練習6 FPSを200に変更
        # 変更
        clock.tick(200)


if __name__ == "__main__":
    pg.init()
    main()
    pg.quit()
    sys.exit()