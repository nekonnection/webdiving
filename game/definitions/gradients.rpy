# [TODO] add alt cursors gradients

init python:
    renpy.register_textshader(
        "rainbow_gradient",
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
        "meat_gradient",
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
            vec4 c0 = vec4(0.451, 0.592, 0.624, 1.0); // #73979f
            vec4 c1 = vec4(0.714, 0.376, 0.373, 1.0); // #b6605f
            vec4 c2 = vec4(0.451, 0.592, 0.624, 1.0);
            vec4 c3 = vec4(0.714, 0.376, 0.373, 1.0);
            vec4 c4 = vec4(0.451, 0.592, 0.624, 1.0);
            vec4 c5 = vec4(0.714, 0.376, 0.373, 1.0);
            vec4 c6 = vec4(0.451, 0.592, 0.624, 1.0);
            vec4 c7 = vec4(0.714, 0.376, 0.373, 1.0);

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
        "despaired_gradient",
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
            vec4 c4 = vec4(0.243, 0.184, 0.196, 1.0); 
            vec4 c5 = vec4(0.404, 0.275, 0.325, 1.0); 
            vec4 c6 = vec4(0.561, 0.255, 0.271, 1.0); 
            vec4 c7 = vec4(0.914, 0.804, 0.765, 1.0); 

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
        "monochrome_gradient",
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
            vec4 c0 = vec4();
            vec4 c1 = vec4();
            vec4 c2 = vec4();
            vec4 c3 = vec4();
            vec4 c4 = vec4();
            vec4 c5 = vec4();
            vec4 c6 = vec4();
            vec4 c7 = vec4();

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
        "bone_gradient",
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
            vec4 c0 = vec4();
            vec4 c1 = vec4();
            vec4 c2 = vec4();
            vec4 c3 = vec4();
            vec4 c4 = vec4();
            vec4 c5 = vec4();
            vec4 c6 = vec4();
            vec4 c7 = vec4();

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