# [TODO] add gradients

init python:
    renpy.register_textshader(
        "rainbow",
        variables="""
            uniform float u_time;
            uniform vec2 u_model_size;
            varying vec2 v_uv;
            attribute vec4 a_position;
        """,
        vertex_300="""
            v_uv = a_position.xy / u_model_size.xy;
        """,
        fragment_300="""
            vec4 c0 = vec4(0.694, 0.337, 0.341, 1.0); // #B15657
            vec4 c1 = vec4(0.741, 0.451, 0.361, 1.0); // #BD735C
            vec4 c2 = vec4(0.835, 0.612, 0.388, 1.0); // #D59C63
            vec4 c3 = vec4(0.737, 0.663, 0.392, 1.0); // #BCA964
            vec4 c4 = vec4(0.443, 0.576, 0.612, 1.0); // #71939C
            vec4 c5 = vec4(0.486, 0.396, 0.592, 1.0); // #7C6597
            vec4 c6 = vec4(0.604, 0.349, 0.533, 1.0); // #9A5988
            vec4 c7 = vec4(0.608, 0.263, 0.345, 1.0); // #9B4358

            float speed = u_time * 0.5; 
            float factor = fract(v_uv.x - speed);
            vec4 color;
            float step_val = 1.0 / 7.0;

            if (factor < step_val * 1.0) {
                color = mix(c0, c1, factor / step_val);
            } else if (factor < step_val * 2.0) {
                color = mix(c1, c2, (factor - step_val * 1.0) / step_val);
            } else if (factor < step_val * 3.0) {
                color = mix(c2, c3, (factor - step_val * 2.0) / step_val);
            } else if (factor < step_val * 4.0) {
                color = mix(c3, c4, (factor - step_val * 3.0) / step_val);
            } else if (factor < step_val * 5.0) {
                color = mix(c4, c5, (factor - step_val * 4.0) / step_val);
            } else if (factor < step_val * 6.0) {
                color = mix(c5, c6, (factor - step_val * 5.0) / step_val);
            } else {
                color = mix(c6, c7, (factor - step_val * 6.0) / step_val);
            }
            gl_FragColor *= color;
        """
    )

    renpy.register_textshader(
        "despaired",
        variables="""
            uniform float u_time;
            uniform vec2 u_model_size;
            varying vec2 v_uv;
            attribute vec4 a_position;
        """,
        vertex_300="""
            v_uv = a_position.xy / u_model_size.xy;
        """,
        fragment_300="""
            vec4 c0 = vec4(0.243, 0.184, 0.196, 1.0); // #3e2f32
            vec4 c1 = vec4(0.404, 0.275, 0.325, 1.0); // #674653
            vec4 c2 = vec4(0.561, 0.255, 0.271, 1.0); // #8f4145
            vec4 c3 = vec4(0.914, 0.804, 0.765, 1.0); // #e9cdc3
            vec4 c4 = vec4(0.243, 0.184, 0.196, 1.0); // #3e2f32
            vec4 c5 = vec4(0.404, 0.275, 0.325, 1.0); // #674653
            vec4 c6 = vec4(0.561, 0.255, 0.271, 1.0); // #8f4145
            vec4 c7 = vec4(0.914, 0.804, 0.765, 1.0); // #e9cdc3

            float speed = u_time * 0.4; 
            float factor = fract(v_uv.x - speed);
            vec4 color;
            float step_val = 1.0 / 7.0;

            if (factor < step_val * 1.0) {
                color = mix(c0, c1, factor / step_val);
            } else if (factor < step_val * 2.0) {
                color = mix(c1, c2, (factor - step_val * 1.0) / step_val);
            } else if (factor < step_val * 3.0) {
                color = mix(c2, c3, (factor - step_val * 2.0) / step_val);
            } else if (factor < step_val * 4.0) {
                color = mix(c3, c4, (factor - step_val * 3.0) / step_val);
            } else if (factor < step_val * 5.0) {
                color = mix(c4, c5, (factor - step_val * 4.0) / step_val);
            } else if (factor < step_val * 6.0) {
                color = mix(c5, c6, (factor - step_val * 5.0) / step_val);
            } else {
                color = mix(c6, c7, (factor - step_val * 6.0) / step_val);
            }
            gl_FragColor *= color;
        """
    )

    renpy.register_textshader(
        "meat",
        variables="""
            uniform float u_time;
            uniform vec2 u_model_size;
            varying vec2 v_uv;
            attribute vec4 a_position;
        """,
        vertex_300="""
            v_uv = a_position.xy / u_model_size.xy;
        """,
        fragment_300="""
            vec4 c0 = vec4(0.714, 0.376, 0.373, 1.0); // #b6605f
            vec4 c1 = vec4(0.451, 0.592, 0.624, 1.0); // #73979f
            vec4 c2 = vec4(0.451, 0.592, 0.624, 1.0); // #73979f
            vec4 c3 = vec4(0.714, 0.376, 0.373, 1.0); // #b6605f
            vec4 c4 = vec4(0.714, 0.376, 0.373, 1.0); // #b6605f
            vec4 c5 = vec4(0.451, 0.592, 0.624, 1.0); // #73979f
            vec4 c6 = vec4(0.451, 0.592, 0.624, 1.0); // #73979f
            vec4 c7 = vec4(0.714, 0.376, 0.373, 1.0); // #b6605f

            float speed = u_time * 0.4; 
            float factor = fract(v_uv.x - speed);
            vec4 color;
            float step_val = 1.0 / 7.0;

            if (factor < step_val * 1.0) {
                color = mix(c0, c1, factor / step_val);
            } else if (factor < step_val * 2.0) {
                color = mix(c1, c2, (factor - step_val * 1.0) / step_val);
            } else if (factor < step_val * 3.0) {
                color = mix(c2, c3, (factor - step_val * 2.0) / step_val);
            } else if (factor < step_val * 4.0) {
                color = mix(c3, c4, (factor - step_val * 3.0) / step_val);
            } else if (factor < step_val * 5.0) {
                color = mix(c4, c5, (factor - step_val * 4.0) / step_val);
            } else if (factor < step_val * 6.0) {
                color = mix(c5, c6, (factor - step_val * 5.0) / step_val);
            } else {
                color = mix(c6, c7, (factor - step_val * 6.0) / step_val);
            }
            gl_FragColor *= color;
        """
    )

    renpy.register_textshader(
        "kuroneko",
        variables="""
            uniform float u_time;
            uniform vec2 u_model_size;
            varying vec2 v_uv;
            attribute vec4 a_position;
        """,
        vertex_300="""
            v_uv = a_position.xy / u_model_size.xy;
        """,
        fragment_300="""
            vec4 c0 = vec4(0.302, 0.302, 0.302, 1.0); // #4d4d4d
            vec4 c1 = vec4(0.812, 0.812, 0.812, 1.0); // #cfcfcf
            vec4 c2 = vec4(0.812, 0.812, 0.812, 1.0); // #cfcfcf
            vec4 c3 = vec4(0.302, 0.302, 0.302, 1.0); // #4d4d4d
            vec4 c4 = vec4(0.302, 0.302, 0.302, 1.0); // #4d4d4d
            vec4 c5 = vec4(0.812, 0.812, 0.812, 1.0); // #cfcfcf
            vec4 c6 = vec4(0.812, 0.812, 0.812, 1.0); // #cfcfcf
            vec4 c7 = vec4(0.302, 0.302, 0.302, 1.0); // #4d4d4d

            float speed = u_time * 0.4; 
            float factor = fract(v_uv.x - speed);
            vec4 color;
            float step_val = 1.0 / 7.0;

            if (factor < step_val * 1.0) {
                color = mix(c0, c1, factor / step_val);
            } else if (factor < step_val * 2.0) {
                color = mix(c1, c2, (factor - step_val * 1.0) / step_val);
            } else if (factor < step_val * 3.0) {
                color = mix(c2, c3, (factor - step_val * 2.0) / step_val);
            } else if (factor < step_val * 4.0) {
                color = mix(c3, c4, (factor - step_val * 3.0) / step_val);
            } else if (factor < step_val * 5.0) {
                color = mix(c4, c5, (factor - step_val * 4.0) / step_val);
            } else if (factor < step_val * 6.0) {
                color = mix(c5, c6, (factor - step_val * 5.0) / step_val);
            } else {
                color = mix(c6, c7, (factor - step_val * 6.0) / step_val);
            }
            gl_FragColor *= color;
        """
    )

    renpy.register_textshader(
        "md",
        variables="""
            uniform float u_time;
            uniform vec2 u_model_size;
            varying vec2 v_uv;
            attribute vec4 a_position;
        """,
        vertex_300="""
            v_uv = a_position.xy / u_model_size.xy;
        """,
        fragment_300="""
            vec4 c0 = vec4(0.451, 0.502, 0.624, 1.0); // #73809f
            vec4 c1 = vec4(0.451, 0.600, 0.553, 1.0); // #73998d
            vec4 c2 = vec4(0.506, 0.435, 0.624, 1.0); // #816f9f
            vec4 c3 = vec4(0.365, 0.314, 0.439, 1.0); // #5d5070
            vec4 c4 = vec4(0.451, 0.502, 0.624, 1.0); // #73809f
            vec4 c5 = vec4(0.451, 0.600, 0.553, 1.0); // #73998d
            vec4 c6 = vec4(0.506, 0.435, 0.624, 1.0); // #816f9f
            vec4 c7 = vec4(0.365, 0.314, 0.439, 1.0); // #5d5070

            float speed = u_time * 0.4; 
            float factor = fract(v_uv.x - speed);
            vec4 color;
            float step_val = 1.0 / 7.0;

            if (factor < step_val * 1.0) {
                color = mix(c0, c1, factor / step_val);
            } else if (factor < step_val * 2.0) {
                color = mix(c1, c2, (factor - step_val * 1.0) / step_val);
            } else if (factor < step_val * 3.0) {
                color = mix(c2, c3, (factor - step_val * 2.0) / step_val);
            } else if (factor < step_val * 4.0) {
                color = mix(c3, c4, (factor - step_val * 3.0) / step_val);
            } else if (factor < step_val * 5.0) {
                color = mix(c4, c5, (factor - step_val * 4.0) / step_val);
            } else if (factor < step_val * 6.0) {
                color = mix(c5, c6, (factor - step_val * 5.0) / step_val);
            } else {
                color = mix(c6, c7, (factor - step_val * 6.0) / step_val);
            }
            gl_FragColor *= color;
        """
    )



##################################################
################ CUSTOM USER COLORS!!!!!!!!!!!!!!
##################################################

    renpy.register_textshader(
        "alien",
        variables="""
            uniform float u_time;
            uniform vec2 u_model_size;
            varying vec2 v_uv;
            attribute vec4 a_position;
        """,
        vertex_300="""
            v_uv = a_position.xy / u_model_size.xy;
        """,
        fragment_300="""
            vec4 c0 = vec4(0.494, 0.549, 0.337, 1.0); // #7e8c56
            vec4 c1 = vec4(0.627, 0.553, 0.376, 1.0); // #a08d60
            vec4 c2 = vec4(0.718, 0.612, 0.341, 1.0); // #b79c57
            vec4 c3 = vec4(0.380, 0.424, 0.314, 1.0); // #616c50
            vec4 c4 = vec4(0.494, 0.549, 0.337, 1.0); // #7e8c56
            vec4 c5 = vec4(0.627, 0.553, 0.376, 1.0); // #a08d60
            vec4 c6 = vec4(0.718, 0.612, 0.341, 1.0); // #b79c57
            vec4 c7 = vec4(0.380, 0.424, 0.314, 1.0); // #616c50

            float speed = u_time * 0.4; 
            float factor = fract(v_uv.x - speed);
            vec4 color;
            float step_val = 1.0 / 7.0;

            if (factor < step_val * 1.0) {
                color = mix(c0, c1, factor / step_val);
            } else if (factor < step_val * 2.0) {
                color = mix(c1, c2, (factor - step_val * 1.0) / step_val);
            } else if (factor < step_val * 3.0) {
                color = mix(c2, c3, (factor - step_val * 2.0) / step_val);
            } else if (factor < step_val * 4.0) {
                color = mix(c3, c4, (factor - step_val * 3.0) / step_val);
            } else if (factor < step_val * 5.0) {
                color = mix(c4, c5, (factor - step_val * 4.0) / step_val);
            } else if (factor < step_val * 6.0) {
                color = mix(c5, c6, (factor - step_val * 5.0) / step_val);
            } else {
                color = mix(c6, c7, (factor - step_val * 6.0) / step_val);
            }
            gl_FragColor *= color;
        """
    )

    renpy.register_textshader(
        "buge",
        variables="""
            uniform float u_time;
            uniform vec2 u_model_size;
            varying vec2 v_uv;
            attribute vec4 a_position;
        """,
        vertex_300="""
            v_uv = a_position.xy / u_model_size.xy;
        """,
        fragment_300="""
            vec4 c0 = vec4(0.573, 0.000, 0.000, 1.0); // #920000
            vec4 c1 = vec4(0.843, 0.365, 0.125, 1.0); // #d75d20
            vec4 c2 = vec4(1.000, 0.471, 0.204, 1.0); // #ff7834
            vec4 c3 = vec4(1.000, 0.855, 0.427, 1.0); // #ffda6d
            vec4 c4 = vec4(1.000, 0.855, 0.427, 1.0); // #ffda6d
            vec4 c5 = vec4(1.000, 0.471, 0.204, 1.0); // #ff7834
            vec4 c6 = vec4(0.843, 0.365, 0.125, 1.0); // #d75d20
            vec4 c7 = vec4(0.573, 0.000, 0.000, 1.0); // #920000

            float speed = u_time * 0.4; 
            float factor = fract(v_uv.x - speed);
            vec4 color;
            float step_val = 1.0 / 7.0;

            if (factor < step_val * 1.0) {
                color = mix(c0, c1, factor / step_val);
            } else if (factor < step_val * 2.0) {
                color = mix(c1, c2, (factor - step_val * 1.0) / step_val);
            } else if (factor < step_val * 3.0) {
                color = mix(c2, c3, (factor - step_val * 2.0) / step_val);
            } else if (factor < step_val * 4.0) {
                color = mix(c3, c4, (factor - step_val * 3.0) / step_val);
            } else if (factor < step_val * 5.0) {
                color = mix(c4, c5, (factor - step_val * 4.0) / step_val);
            } else if (factor < step_val * 6.0) {
                color = mix(c5, c6, (factor - step_val * 5.0) / step_val);
            } else {
                color = mix(c6, c7, (factor - step_val * 6.0) / step_val);
            }
            gl_FragColor *= color;
        """
    )

    renpy.register_textshader(
        "cats",
        variables="""
            uniform float u_time;
            uniform vec2 u_model_size;
            varying vec2 v_uv;
            attribute vec4 a_position;
        """,
        vertex_300="""
            v_uv = a_position.xy / u_model_size.xy;
        """,
        fragment_300="""
            vec4 c0 = vec4(0.729, 0.549, 0.576, 1.0); // #ba8c93
            vec4 c1 = vec4(0.773, 0.282, 0.463, 1.0); // #c54876
            vec4 c2 = vec4(0.765, 0.369, 0.306, 1.0); // #c35e4e
            vec4 c3 = vec4(0.769, 0.475, 0.306, 1.0); // #c4794e
            vec4 c4 = vec4(0.729, 0.549, 0.576, 1.0); // #ba8c93
            vec4 c5 = vec4(0.773, 0.282, 0.463, 1.0); // #c54876
            vec4 c6 = vec4(0.765, 0.369, 0.306, 1.0); // #c35e4e
            vec4 c7 = vec4(0.769, 0.475, 0.306, 1.0); // #c4794e

            float speed = u_time * 0.4; 
            float factor = fract(v_uv.x - speed);
            vec4 color;
            float step_val = 1.0 / 7.0;

            if (factor < step_val * 1.0) {
                color = mix(c0, c1, factor / step_val);
            } else if (factor < step_val * 2.0) {
                color = mix(c1, c2, (factor - step_val * 1.0) / step_val);
            } else if (factor < step_val * 3.0) {
                color = mix(c2, c3, (factor - step_val * 2.0) / step_val);
            } else if (factor < step_val * 4.0) {
                color = mix(c3, c4, (factor - step_val * 3.0) / step_val);
            } else if (factor < step_val * 5.0) {
                color = mix(c4, c5, (factor - step_val * 4.0) / step_val);
            } else if (factor < step_val * 6.0) {
                color = mix(c5, c6, (factor - step_val * 5.0) / step_val);
            } else {
                color = mix(c6, c7, (factor - step_val * 6.0) / step_val);
            }
            gl_FragColor *= color;
        """
    )