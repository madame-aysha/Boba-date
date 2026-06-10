from flask import Flask

main = Flask(__name__)

@main.route('/')
def date():
    return '''
    <!DOCTYPE html>
    <html>

    <head>
        <title>BOBA TREAT CHAI</title>

        <style>

            body{
                text-align:center;
                font-family:Arial;
                background-color:#ffe6f2;
                margin-top:100px;
            }

            h1{
                color:#ff1493;
            }

            button{
                padding:12px 25px;
                font-size:20px;
                margin:15px;
                border:none;
                border-radius:10px;
                cursor:pointer;
            }
            #buttonBox{
    position: relative;
    width: 300px;
    height: 100px;
    margin: auto;
}

#noBtn{
    position: absolute;
    left: 40px;
    top: 20px;
    background-color: #90ee90;
}

#yesBtn{
    position: absolute;
    left: 170px;
    top: 20px;
    background-color: #ff9999;
}
            #noBtn{
                position:absolute;
                background-color:#90ee90;
            }

            #yesBtn{
                background-color:#ff9999;
            }

        </style>

    </head>

    <body>

        <h1>Hi dost! ❤️</h1>

        <p> Amake boba khawabi? </p>

        <div id="buttonBox">
    <button id="noBtn">no</button>

    <button id="yesBtn"
    onclick="window.location.href='/yes'">
    Yes
    </button>
</div>

        <script>

            const noButton =
            document.getElementById("noBtn");

            noButton.addEventListener(
            "mouseover",
            function(){

                let x =
                Math.random() *
                (window.innerWidth - 120);

                let y =
                Math.random() *
                (window.innerHeight - 70);

                noButton.style.left =
                x + "px";

                noButton.style.top =
                y + "px";

            });

        </script>

    </body>

    </html>
    '''


@main.route('/yes')
def yes():
    return '''
    <html>

    <body style="
    background-color:#ffe6f2;
    text-align:center;
    font-family:Arial;
    margin-top:150px;">

    <h1>Hihihi, knew it. LUV YA :) ❤️</h1>

    </body>

    </html>
    '''


if __name__ == '__main__':
    main.run(debug=True)