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
    # 練習8 背景の左右反転
    bg_flipped_img = pg.transform.flip(bg_img, True, False)
    # 練習3: こうかとんの画像をロードして、左右反転
    kt_img = pg.image.load("fig/3.png")
    kt_img = pg.transform.flip(kt_img, True, False)
    kt_flipped_img = pg.transform.flip(kt_img, False, False)
    tmr = 0

    # 練習10.1 こうかとんrect取得
    kt_rct = kt_img.get_rect()
    # 練習10.2 初期座標を設定
    kt_rct.center = 300, 200

    while True:
        for event in pg.event.get():
            if event.type == pg.QUIT: return
        x = tmr
        x = tmr % 3200
        # 練習2 スクリーンSurfaceにblitする
        screen.blit(bg_img, (-x, 0))
        # 練習7 残像を回避
        screen.blit(bg_flipped_img, (-x+1600, 0))
        screen.blit(bg_img, (-x+3200, 0))
        # 練習4 こうかとんのSurfaceをblitする
        screen.blit(bg_img, (1600, 0))
        tmr += 1        
        # 練習6 FPSを200に変更
        clock.tick(200)

        # 練習10.3 キー押下状態を取得
        key_list = pg.key.get_pressed()
        # 練習10.4 移動量を設定
        if key_list[pg.K_UP]:
            kt_rct.move_ip((0, -1))
        if key_list[pg.K_DOWN]:
            kt_rct.move_ip((0, 1))
        if key_list[pg.K_LEFT]:
            kt_rct.move_ip((-1, 0))
        if key_list[pg.K_RIGHT]:
            kt_rct.move_ip((1, 0))
        else:
            # 演習1 何も押してないときの左移動
            kt_rct.move_ip(-1, 0)

        screen.blit(kt_img, kt_rct)
        
        pg.display.update()


if __name__ == "__main__":
    pg.init()
    main()
    pg.quit()
    sys.exit()