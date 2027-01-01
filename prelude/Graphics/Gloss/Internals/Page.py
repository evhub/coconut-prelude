#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x7c2275d8

# Compiled with Coconut version 3.4.0-post_dev140
# This file was compiled from ../../../../prelude-source/Graphics/Gloss/Internals/Page.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Graphics.Gloss.Internals.Page: what the browser does for gloss: draws the shapes
that it's sent on a canvas, and tells of keys, the mouse, and its size.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev140', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))))
    _coconut_pop_path = False
    _coconut_other_header = None
    if _coconut_cached__coconut__ is None or getattr(_coconut_cached__coconut__, "_coconut_header_info", None) != _coconut_header_info and _coconut_os.path.dirname(_coconut_cached__coconut__.__file__ or "") != _coconut_file_dir:
        # (when the header in sys.modules is another package's, compiled by another version of Coconut or with other options,
        #  use the header that was already loaded for this package if there is one, since running it again would give
        #  this module different built-ins than the rest of its package, and put the other package's header back afterwards)
        _coconut_other_header = _coconut_cached__coconut__
        if _coconut_other_header is not None:
            _coconut_sys.modules['_coconut_cached__coconut__'] = _coconut_other_header
        _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
        _coconut_loaded_header = _coconut_headers.get(_coconut_header_info, _coconut_headers.get(_coconut_file_dir))
        if _coconut_loaded_header is not None:
            _coconut_sys.modules['__coconut__'] = _coconut_loaded_header
        else:
            _coconut_sys.modules.pop('__coconut__', None)
            _coconut_sys.path.insert(0, _coconut_file_dir)
            _coconut_pop_path = True
            # (pickling what the header defines needs the name that other processes can import it by)
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-3])
            if not _coconut_module_name:
                _coconut_module_name = _coconut_os.path.splitext(_coconut_os.path.basename(_coconut_file_dir))[0]
                if not (_coconut_module_name[:1].isalpha() and _coconut_module_name.replace("_", "").isalnum() and _coconut_os.path.exists(_coconut_os.path.join(_coconut_file_dir, "__init__.py"))):
                    _coconut_module_name = None
            if _coconut_module_name:
                _coconut_full_module_name = str(_coconut_module_name + ".__coconut__")
                import __coconut__ as _coconut__coconut__
                _coconut__coconut__.__name__ = _coconut_full_module_name
                for _coconut_v in vars(_coconut__coconut__).values():
                    if getattr(_coconut_v, "__module__", None) == '__coconut__':
                        try:
                            _coconut_v.__module__ = _coconut_full_module_name
                        except AttributeError:
                            _coconut_v_type = type(_coconut_v)
                            if getattr(_coconut_v_type, "__module__", None) == '__coconut__':
                                _coconut_v_type.__module__ = _coconut_full_module_name
                _coconut_sys.modules[_coconut_full_module_name] = _coconut__coconut__
from __coconut__ import *  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_unionable, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_iter, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_lazy_list, _coconut_isinstance, _coconut_checkable, _coconut_matched_class, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_chain, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotated, _coconut_lazy_annotated_method, _coconut_lazy_annotated_in, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
if not TYPE_CHECKING:
    if _coconut_pop_path:
        _coconut_sys.path.pop(0)
        _coconut_loaded_header = _coconut_sys.modules.get('__coconut__')
        if _coconut_loaded_header is not None:
            _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
            _coconut_headers.setdefault(getattr(_coconut_loaded_header, "_coconut_header_info", None), _coconut_loaded_header)
            _coconut_headers.setdefault(_coconut_os.path.dirname(getattr(_coconut_loaded_header, "__file__", None) or ""), _coconut_loaded_header)
    if _coconut_other_header is not None:
        _coconut_sys.modules['__coconut__'] = _coconut_other_header
if not TYPE_CHECKING:
    try:
        __file__ = _coconut_os.path.abspath(__file__) if __file__ else __file__
    except NameError:
        pass
    else:
        if __file__ and '__coconut_cache__' in __file__:
            _coconut_file_comps = []
            while __file__:
                __file__, _coconut_file_comp = _coconut_os.path.split(__file__)
                if not _coconut_file_comp:
                    _coconut_file_comps.append(__file__)
                    break
                if _coconut_file_comp != '__coconut_cache__':
                    _coconut_file_comps.append(_coconut_file_comp)
            __file__ = _coconut_os.path.join(*reversed(_coconut_file_comps))

# Compiled Coconut: -----------------------------------------------------------



import base64 as _base64  #6 (line in Coconut source)
import json as _json  #7 (line in Coconut source)
if TYPE_CHECKING:  #8 (line in Coconut source)
    import typing as T  #8 (line in Coconut source)
else:  #8 (line in Coconut source)
    try:  #8 (line in Coconut source)
        T = _coconut.typing  #8 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #8 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #8 (line in Coconut source)

from prelude.base.types import Just  #10 (line in Coconut source)
from prelude.base.types import Maybe  #10 (line in Coconut source)
from prelude.base.types import nothing  #10 (line in Coconut source)
from prelude.Codec.Picture.Png import encodePng  #11 (line in Coconut source)
from prelude.Graphics.Gloss.Data.Bitmap import BitmapData  #12 (line in Coconut source)
from prelude.Graphics.Gloss.Data.Bitmap import imageOfBitmapData  #12 (line in Coconut source)
from prelude.Graphics.Gloss.Data.Bitmap import rectAtOrigin  #12 (line in Coconut source)
from prelude.Graphics.Gloss.Data.Bitmap import Rectangle  #12 (line in Coconut source)
from prelude.Graphics.Gloss.Data.Bitmap import TopToBottom  #12 (line in Coconut source)
from prelude.Graphics.Gloss.Data.Color import Color  #15 (line in Coconut source)
from prelude.Graphics.Gloss.Data.Picture import Arc  #16 (line in Coconut source)
from prelude.Graphics.Gloss.Data.Picture import Bitmap  #16 (line in Coconut source)
from prelude.Graphics.Gloss.Data.Picture import BitmapSection  #16 (line in Coconut source)
from prelude.Graphics.Gloss.Data.Picture import Circle  #16 (line in Coconut source)
from prelude.Graphics.Gloss.Data.Picture import Line  #16 (line in Coconut source)
from prelude.Graphics.Gloss.Data.Picture import Picture  #16 (line in Coconut source)
from prelude.Graphics.Gloss.Data.Picture import Polygon  #16 (line in Coconut source)
from prelude.Graphics.Gloss.Data.Picture import Text  #16 (line in Coconut source)
from prelude.Graphics.Gloss.Data.Picture import ThickArc  #16 (line in Coconut source)
from prelude.Graphics.Gloss.Data.Picture import ThickCircle  #16 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Graphics.Gloss.Internals.Event")  # NOQA (every key)  #28 (line in Coconut source)
from prelude.Graphics.Gloss.Internals.Event import *  # NOQA (every key)  #28 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (every key)  #28 (line in Coconut source)
from prelude.Graphics.Gloss.Internals.Font import strokes  #29 (line in Coconut source)
from prelude.Graphics.Gloss.Internals.Placed import Placed  #30 (line in Coconut source)
from prelude.Graphics.Gloss.Internals.Placed import sweep  #30 (line in Coconut source)

#: what opens a window: a function of its title, size, position, whether it's the
#: whole page, its background, and what to call with each thing that happens
SCRIPT = r"""(function (title, size, place, full, background, send) {
    const canvas = document.createElement('canvas'), ctx = canvas.getContext('2d');
    const held = {};
    let images = {}, last = [], ratio = 1, wheel = 0, mouse = [0, 0], open = true;
    document.title = title;
    document.body.style.cssText = 'margin: 0; overflow: hidden; background: ' + (full ? background : '#ddd');
    canvas.style.cssText = 'position: absolute; display: block;' + (
        full ? 'left: 0; top: 0'
        : place[0] || place[1] ? 'left: ' + place[0] + 'px; top: ' + place[1] + 'px'
        : 'left: 50vw; top: 50vh; transform: translate(-50%, -50%)');
    document.body.appendChild(canvas);

    function resize() {
        if (full) { size = [window.innerWidth, window.innerHeight]; }
        ratio = window.devicePixelRatio || 1;
        canvas.width = Math.round(size[0] * ratio);
        canvas.height = Math.round(size[1] * ratio);
        canvas.style.width = size[0] + 'px';
        canvas.style.height = size[1] + 'px';
    }
    function trace(points) {
        for (let i = 0; i < points.length; i++) {
            if (i) { ctx.lineTo(points[i][0], points[i][1]); } else { ctx.moveTo(points[i][0], points[i][1]); }
        }
    }
    function draw() {
        ctx.setTransform(1, 0, 0, 1, 0, 0);
        ctx.clearRect(0, 0, canvas.width, canvas.height);
        ctx.fillStyle = background;
        ctx.fillRect(0, 0, canvas.width, canvas.height);
        for (const [color, matrix, kind, ...args] of last) {
            // (a path keeps the places that its points had when they were added,
            // so lines are a pixel wide however much their points are scaled)
            ctx.setTransform(ratio, 0, 0, -ratio, canvas.width / 2, canvas.height / 2);
            ctx.transform(...matrix);
            ctx.fillStyle = ctx.strokeStyle = color;
            ctx.beginPath();
            if (kind === 'image') {
                const [id, x, y, w, h] = args;
                if (images[id] && images[id].complete) {
                    ctx.scale(1, -1);
                    ctx.imageSmoothingEnabled = false;
                    ctx.drawImage(images[id], x, y, w, h, -w / 2, -h / 2, w, h);
                }
                continue;
            }
            if (kind === 'ring') {
                const [inner, outer, start, end] = args;
                ctx.arc(0, 0, outer, start, end);
                if (inner > 0) { ctx.arc(0, 0, inner, end, start, true); }
                else if (end - start < 2 * Math.PI - 1e-9) { ctx.lineTo(0, 0); }
            } else if (kind === 'arc') {
                ctx.arc(0, 0, args[0], args[1], args[2]);
            } else {
                args[0].forEach(trace);
            }
            ctx.setTransform(ratio, 0, 0, ratio, 0, 0);
            if (kind === 'ring' || kind === 'fill') { ctx.fill('evenodd'); } else { ctx.stroke(); }
        }
    }
    function tell(...args) { if (open) { send(args); } }
    function at(e) {
        const box = canvas.getBoundingClientRect();
        mouse = [e.clientX - box.left - size[0] / 2, size[1] / 2 - (e.clientY - box.top)];
    }
    function press(what, name, down, e) {
        tell('key', what, name, down, !!e.shiftKey, !!e.ctrlKey, !!e.altKey, ...mouse);
    }
    function release(code, e) {
        if (code in held) { press('key', held[code], false, e); delete held[code]; }
    }

    window.addEventListener('keydown', function (e) {
        if (e.metaKey || ['F5', 'F11', 'F12'].includes(e.key) || (e.ctrlKey && 'rwtnlc'.includes(e.key))) { return; }
        e.preventDefault();
        if (!e.repeat) {
            // (a key that's let go of after shift is still the same key)
            held[e.code] = e.location === 3 ? e.code : e.location === 2 ? e.key + 'Right' : e.key;
            press('key', held[e.code], true, e);
        }
    });
    window.addEventListener('keyup', e => release(e.code, e));
    window.addEventListener('blur', () => Object.keys(held).forEach(code => release(code, {})));
    canvas.addEventListener('mousedown', function (e) { at(e); press('mouse', e.button, true, e); });
    window.addEventListener('mouseup', function (e) { at(e); press('mouse', e.button, false, e); });
    window.addEventListener('mousemove', function (e) { at(e); tell('motion', ...mouse); });
    window.addEventListener('contextmenu', e => e.preventDefault());
    canvas.addEventListener('wheel', function (e) {
        e.preventDefault();
        at(e);
        for (wheel += e.deltaY * (e.deltaMode ? 34 : 1); Math.abs(wheel) >= 100; wheel -= 100 * Math.sign(wheel)) {
            press('wheel', Math.sign(wheel), true, e);
            press('wheel', Math.sign(wheel), false, e);
        }
    }, {passive: false});
    window.addEventListener('resize', function () {
        resize();
        draw();
        if (full) { tell('resize', ...size); }
    });
    window.gloss = {
        show: function (shapes, added) {
            const used = {};
            for (const shape of shapes) { if (shape[2] === 'image') { used[shape[3]] = images[shape[3]]; } }
            for (const [id, url] of added) { used[id] = new Image(); used[id].onload = draw; used[id].src = url; }
            images = used;
            last = shapes;
            const next = function () { draw(); tell('ready'); };
            // (a page that can't be seen isn't asked for frames)
            if (document.hidden) { setTimeout(next, 200); } else { requestAnimationFrame(next); }
        },
        end: function (message) {
            open = false;
            if (message) { document.body.textContent = message; }
        }
    };
    resize();
    tell('resize', ...size);
    tell('ready');
})"""  #153 (line in Coconut source)


# Drawing:


def cssColor(c: Color) -> str:  #159 (line in Coconut source)
    @_coconut_tco  #160 (line in Coconut source)
    def _coconut_where_part_0(x: float) -> int:  #160 (line in Coconut source)
        return _coconut_tail_call_of(round)(255 * max(0, min(1, x)))  #161 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_part_0, None, lambda: {"float": lambda: float, "int": lambda: int})  #161 (line in Coconut source)


    return f"rgba({_coconut_where_part_0(c.red)}, {_coconut_where_part_0(c.green)}, {_coconut_where_part_0(c.blue)}, {round(max(0, min(1, c.alpha)), 4)})"  #160 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(cssColor)  #159 (line in Coconut source)


class Frame(_coconut.NamedTuple("Frame", [("shapes", '_coconut.typing.Sequence[T.Any]'), ("images", 'T.Mapping[int, BitmapData]')])):  #164 (line in Coconut source)
    """What to draw, as the page takes it, and the bitmaps in it by what they're called there."""  #165 (line in Coconut source)


    __slots__ = ()  #164 (line in Coconut source)
    _coconut_is_data = True  #164 (line in Coconut source)
    __match_args__ = ('shapes', 'images')  #164 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #164 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #164 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #164 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #164 (line in Coconut source)
    def __eq__(self, other):  #164 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #164 (line in Coconut source)
    def __hash__(self):  #164 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #164 (line in Coconut source)
    if not TYPE_CHECKING:  #164 (line in Coconut source)
        shapes: _coconut.typing.Sequence[T.Any]  #164 (line in Coconut source)
        images: T.Mapping[int, BitmapData]  #164 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #164 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #164 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #164 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #164 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #164 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (shapes, images,) = _coconut.data_field_getters(2)  #164 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #164 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('shapes', 'images'))  #164 (line in Coconut source)

def frameOf(parts: _coconut.typing.Iterable[Placed]) -> Frame:  #168 (line in Coconut source)
    _coconut_where_drawn_0 = [(x, _shape(x.picture)) for x in parts]  #173 (line in Coconut source)


    return Frame(  #169 (line in Coconut source)
        [[cssColor(x.color), x.matrix, *shape] for x, (shape, _) in _coconut_where_drawn_0],  #170 (line in Coconut source)
        {id(bitmap): bitmap for _, (_, bitmap) in _coconut_where_drawn_0 if bitmap is not None})  #171 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(frameOf)  #168 (line in Coconut source)


if TYPE_CHECKING:  #176 (line in Coconut source)
    @_coconut_tco  #176 (line in Coconut source)
    def _shape(picture: Picture) -> (_coconut.typing.Tuple[_coconut.typing.Sequence[T.Any], _coconut.typing.Optional[BitmapData]]):  #176 (line in Coconut source)
        """What the page needs to draw something, and the bitmap if it's one."""  #176 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Polygon, 'Polygon', 1)  # type: _coconut_matched_fields  #179 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Line, 'Line', 1)  # type: _coconut_matched_fields  #180 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Text, 'Text', 1)  # type: _coconut_matched_fields  #181 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Circle, 'Circle', 1)  # type: _coconut_matched_fields  #182 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, ThickCircle, 'ThickCircle', 2)  # type: _coconut_matched_fields  #183 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, Arc, 'Arc', 3)  # type: _coconut_matched_fields  #184 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, ThickArc, 'ThickArc', 4)  # type: _coconut_matched_fields  #185 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, Bitmap, 'Bitmap', 1)  # type: _coconut_matched_fields  #186 (line in Coconut source)
        _coconut_case_fields_8 = _coconut_match_fields(None, BitmapSection, 'BitmapSection', 2)  # type: _coconut_matched_fields  #189 (line in Coconut source)
        if _coconut.isinstance(picture, Polygon):  #179 (line in Coconut source)
            _coconut_case_path_0 = _coconut.data_fields_tuple(_coconut.fields_of(Polygon)(picture))[0]  #179 (line in Coconut source)
            return (["fill", [_coconut_case_path_0,]], None)  #179 (line in Coconut source)
        if _coconut.isinstance(picture, Line):  #180 (line in Coconut source)
            _coconut_case_path_1 = _coconut.data_fields_tuple(_coconut.fields_of(Line)(picture))[0]  #180 (line in Coconut source)
            return (["line", [_coconut_case_path_1,]], None)  #180 (line in Coconut source)
        if _coconut.isinstance(picture, Text):  #181 (line in Coconut source)
            s = _coconut.data_fields_tuple(_coconut.fields_of(Text)(picture))[0]  #181 (line in Coconut source)
            return (["line", strokes(s)], None)  #181 (line in Coconut source)
        if _coconut.isinstance(picture, Circle):  #182 (line in Coconut source)
            _coconut_case_r_0 = _coconut.data_fields_tuple(_coconut.fields_of(Circle)(picture))[0]  #182 (line in Coconut source)
            return (_ring(_coconut_case_r_0, 0.0, 0.0, 360.0), None)  #182 (line in Coconut source)
        if _coconut.isinstance(picture, ThickCircle):  #183 (line in Coconut source)
            _coconut_case_r_1 = _coconut.data_fields_tuple(_coconut.fields_of(ThickCircle)(picture))[0]  #183 (line in Coconut source)
            _coconut_case_thickness_0 = _coconut.data_fields_tuple(_coconut.fields_of(ThickCircle)(picture))[1]  #183 (line in Coconut source)
            return (_ring(_coconut_case_r_1, _coconut_case_thickness_0, 0.0, 360.0), None)  #183 (line in Coconut source)
        if _coconut.isinstance(picture, Arc):  #184 (line in Coconut source)
            _coconut_case_start_0 = _coconut.data_fields_tuple(_coconut.fields_of(Arc)(picture))[0]  #184 (line in Coconut source)
            _coconut_case_end_0 = _coconut.data_fields_tuple(_coconut.fields_of(Arc)(picture))[1]  #184 (line in Coconut source)
            _coconut_case_r_2 = _coconut.data_fields_tuple(_coconut.fields_of(Arc)(picture))[2]  #184 (line in Coconut source)
            return (_ring(_coconut_case_r_2, 0.0, _coconut_case_start_0, _coconut_case_end_0), None)  #184 (line in Coconut source)
        if _coconut.isinstance(picture, ThickArc):  #185 (line in Coconut source)
            _coconut_case_start_1 = _coconut.data_fields_tuple(_coconut.fields_of(ThickArc)(picture))[0]  #185 (line in Coconut source)
            _coconut_case_end_1 = _coconut.data_fields_tuple(_coconut.fields_of(ThickArc)(picture))[1]  #185 (line in Coconut source)
            _coconut_case_r_3 = _coconut.data_fields_tuple(_coconut.fields_of(ThickArc)(picture))[2]  #185 (line in Coconut source)
            _coconut_case_thickness_1 = _coconut.data_fields_tuple(_coconut.fields_of(ThickArc)(picture))[3]  #185 (line in Coconut source)
            return (_ring(_coconut_case_r_3, _coconut_case_thickness_1, _coconut_case_start_1, _coconut_case_end_1), None)  #185 (line in Coconut source)
        if _coconut.isinstance(picture, Bitmap):  #186 (line in Coconut source)
            _coconut_case_bitmap_0 = _coconut.data_fields_tuple(_coconut.fields_of(Bitmap)(picture))[0]  #186 (line in Coconut source)
            return _shape(  #186 (line in Coconut source)
                BitmapSection(rectAtOrigin(*_coconut_case_bitmap_0.bitmapSize), _coconut_case_bitmap_0))  #187 (line in Coconut source)
        if _coconut.isinstance(picture, BitmapSection):  #189 (line in Coconut source)
            section = _coconut.data_fields_tuple(_coconut.fields_of(BitmapSection)(picture))[0]  #189 (line in Coconut source)
            _coconut_case_bitmap_1 = _coconut.data_fields_tuple(_coconut.fields_of(BitmapSection)(picture))[1]  #189 (line in Coconut source)
            return (["image", id(_coconut_case_bitmap_1), *fromTop(section, _coconut_case_bitmap_1)], _coconut_case_bitmap_1)  #190 (line in Coconut source)
        return (["line", []], None)  #191 (line in Coconut source)


else:  #176 (line in Coconut source)
    @_coconut_tco  #176 (line in Coconut source)
    @_coconut_match_params('1 picture', {"picture": 'Picture', "return": '(_coconut.typing.Tuple[_coconut.typing.Sequence[T.Any], _coconut.typing.Optional[BitmapData]])'})  #176 (line in Coconut source)
    def _shape(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #176 (line in Coconut source)
        """What the page needs to draw something, and the bitmap if it's one."""  #176 (line in Coconut source)
        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #176 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #176 (line in Coconut source)
        while True:  #176 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #176 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #176 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #176 (line in Coconut source)
            if not _coconut_match_check_0:  #179 (line in Coconut source)
                if _coconut_match_args_len == 1:  #179 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #179 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_0, Polygon if TYPE_CHECKING or _coconut_type(Polygon) is _coconut_type else _coconut_checkable(Polygon)):  #179 (line in Coconut source)
                        _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, Polygon, 'Polygon', 1)  # type: _coconut_matched_fields  #179 (line in Coconut source)
                        if _coconut_match_temp_1 is not None:  #179 (line in Coconut source)
                            _coconut_match_set_name_path = _coconut_match_temp_1[0]  #179 (line in Coconut source)
                            if not _coconut_match_kwargs:  #179 (line in Coconut source)
                                _coconut_match_check_0 = True  #179 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #179 (line in Coconut source)
                            _coconut_match_check_0 = None  #179 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_0, Polygon, 'Polygon', 1, ())  #179 (line in Coconut source)
                if _coconut_match_check_0:  #179 (line in Coconut source)
                    path = _coconut_match_set_name_path  #179 (line in Coconut source)

                    return (["fill", [path,]], None)  #179 (line in Coconut source)

            if not _coconut_match_check_0:  #180 (line in Coconut source)
                if _coconut_match_args_len == 1:  #180 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0]  #180 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_2, Line if TYPE_CHECKING or _coconut_type(Line) is _coconut_type else _coconut_checkable(Line)):  #180 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, Line, 'Line', 1)  # type: _coconut_matched_fields  #180 (line in Coconut source)
                        if _coconut_match_temp_3 is not None:  #180 (line in Coconut source)
                            _coconut_match_set_name_path = _coconut_match_temp_3[0]  #180 (line in Coconut source)
                            if not _coconut_match_kwargs:  #180 (line in Coconut source)
                                _coconut_match_check_0 = True  #180 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #180 (line in Coconut source)
                            _coconut_match_check_0 = None  #180 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_2, Line, 'Line', 1, ())  #180 (line in Coconut source)
                if _coconut_match_check_0:  #180 (line in Coconut source)
                    path = _coconut_match_set_name_path  #180 (line in Coconut source)

                    return (["line", [path,]], None)  #180 (line in Coconut source)

            if not _coconut_match_check_0:  #181 (line in Coconut source)
                if _coconut_match_args_len == 1:  #181 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0]  #181 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_4, Text if TYPE_CHECKING or _coconut_type(Text) is _coconut_type else _coconut_checkable(Text)):  #181 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, Text, 'Text', 1)  # type: _coconut_matched_fields  #181 (line in Coconut source)
                        if _coconut_match_temp_5 is not None:  #181 (line in Coconut source)
                            _coconut_match_set_name_s = _coconut_match_temp_5[0]  #181 (line in Coconut source)
                            if not _coconut_match_kwargs:  #181 (line in Coconut source)
                                _coconut_match_check_0 = True  #181 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_5 is None:  #181 (line in Coconut source)
                            _coconut_match_check_0 = None  #181 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_4, Text, 'Text', 1, ())  #181 (line in Coconut source)
                if _coconut_match_check_0:  #181 (line in Coconut source)
                    s = _coconut_match_set_name_s  #181 (line in Coconut source)

                    return (["line", strokes(s)], None)  #181 (line in Coconut source)

            if not _coconut_match_check_0:  #182 (line in Coconut source)
                if _coconut_match_args_len == 1:  #182 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[0]  #182 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_6, Circle if TYPE_CHECKING or _coconut_type(Circle) is _coconut_type else _coconut_checkable(Circle)):  #182 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, Circle, 'Circle', 1)  # type: _coconut_matched_fields  #182 (line in Coconut source)
                        if _coconut_match_temp_7 is not None:  #182 (line in Coconut source)
                            _coconut_match_set_name_r = _coconut_match_temp_7[0]  #182 (line in Coconut source)
                            if not _coconut_match_kwargs:  #182 (line in Coconut source)
                                _coconut_match_check_0 = True  #182 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_7 is None:  #182 (line in Coconut source)
                            _coconut_match_check_0 = None  #182 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_6, Circle, 'Circle', 1, ())  #182 (line in Coconut source)
                if _coconut_match_check_0:  #182 (line in Coconut source)
                    r = _coconut_match_set_name_r  #182 (line in Coconut source)

                    return (_ring(r, 0.0, 0.0, 360.0), None)  #182 (line in Coconut source)

            if not _coconut_match_check_0:  #183 (line in Coconut source)
                if _coconut_match_args_len == 1:  #183 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[0]  #183 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_8, ThickCircle if TYPE_CHECKING or _coconut_type(ThickCircle) is _coconut_type else _coconut_checkable(ThickCircle)):  #183 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, ThickCircle, 'ThickCircle', 2)  # type: _coconut_matched_fields  #183 (line in Coconut source)
                        if _coconut_match_temp_9 is not None:  #183 (line in Coconut source)
                            _coconut_match_set_name_r = _coconut_match_temp_9[0]  #183 (line in Coconut source)
                            _coconut_match_set_name_thickness = _coconut_match_temp_9[1]  #183 (line in Coconut source)
                            if not _coconut_match_kwargs:  #183 (line in Coconut source)
                                _coconut_match_check_0 = True  #183 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_9 is None:  #183 (line in Coconut source)
                            _coconut_match_check_0 = None  #183 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_8, ThickCircle, 'ThickCircle', 2, ())  #183 (line in Coconut source)
                if _coconut_match_check_0:  #183 (line in Coconut source)
                    r = _coconut_match_set_name_r  #183 (line in Coconut source)
                    thickness = _coconut_match_set_name_thickness  #183 (line in Coconut source)

                    return (_ring(r, thickness, 0.0, 360.0), None)  #183 (line in Coconut source)

            if not _coconut_match_check_0:  #184 (line in Coconut source)
                if _coconut_match_args_len == 1:  #184 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[0]  #184 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_10, Arc if TYPE_CHECKING or _coconut_type(Arc) is _coconut_type else _coconut_checkable(Arc)):  #184 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_10, Arc, 'Arc', 3)  # type: _coconut_matched_fields  #184 (line in Coconut source)
                        if _coconut_match_temp_11 is not None:  #184 (line in Coconut source)
                            _coconut_match_set_name_start = _coconut_match_temp_11[0]  #184 (line in Coconut source)
                            _coconut_match_set_name_end = _coconut_match_temp_11[1]  #184 (line in Coconut source)
                            _coconut_match_set_name_r = _coconut_match_temp_11[2]  #184 (line in Coconut source)
                            if not _coconut_match_kwargs:  #184 (line in Coconut source)
                                _coconut_match_check_0 = True  #184 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_11 is None:  #184 (line in Coconut source)
                            _coconut_match_check_0 = None  #184 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_10, Arc, 'Arc', 3, ())  #184 (line in Coconut source)
                if _coconut_match_check_0:  #184 (line in Coconut source)
                    start = _coconut_match_set_name_start  #184 (line in Coconut source)
                    end = _coconut_match_set_name_end  #184 (line in Coconut source)
                    r = _coconut_match_set_name_r  #184 (line in Coconut source)

                    return (_ring(r, 0.0, start, end), None)  #184 (line in Coconut source)

            if not _coconut_match_check_0:  #185 (line in Coconut source)
                if _coconut_match_args_len == 1:  #185 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[0]  #185 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_12, ThickArc if TYPE_CHECKING or _coconut_type(ThickArc) is _coconut_type else _coconut_checkable(ThickArc)):  #185 (line in Coconut source)
                        _coconut_match_temp_13 = _coconut_match_fields(_coconut_match_temp_12, ThickArc, 'ThickArc', 4)  # type: _coconut_matched_fields  #185 (line in Coconut source)
                        if _coconut_match_temp_13 is not None:  #185 (line in Coconut source)
                            _coconut_match_set_name_start = _coconut_match_temp_13[0]  #185 (line in Coconut source)
                            _coconut_match_set_name_end = _coconut_match_temp_13[1]  #185 (line in Coconut source)
                            _coconut_match_set_name_r = _coconut_match_temp_13[2]  #185 (line in Coconut source)
                            _coconut_match_set_name_thickness = _coconut_match_temp_13[3]  #185 (line in Coconut source)
                            if not _coconut_match_kwargs:  #185 (line in Coconut source)
                                _coconut_match_check_0 = True  #185 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_13 is None:  #185 (line in Coconut source)
                            _coconut_match_check_0 = None  #185 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_12, ThickArc, 'ThickArc', 4, ())  #185 (line in Coconut source)
                if _coconut_match_check_0:  #185 (line in Coconut source)
                    start = _coconut_match_set_name_start  #185 (line in Coconut source)
                    end = _coconut_match_set_name_end  #185 (line in Coconut source)
                    r = _coconut_match_set_name_r  #185 (line in Coconut source)
                    thickness = _coconut_match_set_name_thickness  #185 (line in Coconut source)

                    return (_ring(r, thickness, start, end), None)  #185 (line in Coconut source)

            if not _coconut_match_check_0:  #186 (line in Coconut source)
                if _coconut_match_args_len == 1:  #186 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[0]  #186 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_14, Bitmap if TYPE_CHECKING or _coconut_type(Bitmap) is _coconut_type else _coconut_checkable(Bitmap)):  #186 (line in Coconut source)
                        _coconut_match_temp_15 = _coconut_match_fields(_coconut_match_temp_14, Bitmap, 'Bitmap', 1)  # type: _coconut_matched_fields  #186 (line in Coconut source)
                        if _coconut_match_temp_15 is not None:  #186 (line in Coconut source)
                            _coconut_match_set_name_bitmap = _coconut_match_temp_15[0]  #186 (line in Coconut source)
                            if not _coconut_match_kwargs:  #186 (line in Coconut source)
                                _coconut_match_check_0 = True  #186 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_15 is None:  #186 (line in Coconut source)
                            _coconut_match_check_0 = None  #186 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_14, Bitmap, 'Bitmap', 1, ())  #186 (line in Coconut source)
                if _coconut_match_check_0:  #186 (line in Coconut source)
                    bitmap = _coconut_match_set_name_bitmap  #186 (line in Coconut source)

                    try:  #186 (line in Coconut source)
                        _coconut_tre_check_0 = _shape is _coconut_recursive_func_0  #186 (line in Coconut source)
                    except _coconut.NameError:  #186 (line in Coconut source)
                        _coconut_tre_check_0 = False  #186 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #186 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(  #186 (line in Coconut source)
                            BitmapSection(rectAtOrigin(*bitmap.bitmapSize), bitmap))  #187 (line in Coconut source)
                        continue  #186 (line in Coconut source)
                    else:  #186 (line in Coconut source)
                        return _coconut_tail_call_of(_shape)(  #186 (line in Coconut source)
                            BitmapSection(rectAtOrigin(*bitmap.bitmapSize), bitmap))  #187 (line in Coconut source)


            if not _coconut_match_check_0:  #189 (line in Coconut source)
                if _coconut_match_args_len == 1:  #189 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_args[0]  #189 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_16, BitmapSection if TYPE_CHECKING or _coconut_type(BitmapSection) is _coconut_type else _coconut_checkable(BitmapSection)):  #189 (line in Coconut source)
                        _coconut_match_temp_17 = _coconut_match_fields(_coconut_match_temp_16, BitmapSection, 'BitmapSection', 2)  # type: _coconut_matched_fields  #189 (line in Coconut source)
                        if _coconut_match_temp_17 is not None:  #189 (line in Coconut source)
                            _coconut_match_set_name_section = _coconut_match_temp_17[0]  #189 (line in Coconut source)
                            _coconut_match_set_name_bitmap = _coconut_match_temp_17[1]  #189 (line in Coconut source)
                            if not _coconut_match_kwargs:  #189 (line in Coconut source)
                                _coconut_match_check_0 = True  #189 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_17 is None:  #189 (line in Coconut source)
                            _coconut_match_check_0 = None  #189 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_16, BitmapSection, 'BitmapSection', 2, ())  #189 (line in Coconut source)
                if _coconut_match_check_0:  #189 (line in Coconut source)
                    section = _coconut_match_set_name_section  #189 (line in Coconut source)
                    bitmap = _coconut_match_set_name_bitmap  #189 (line in Coconut source)

                    return (["image", id(bitmap), *fromTop(section, bitmap)], bitmap)  #190 (line in Coconut source)

            if not _coconut_match_check_0:  #191 (line in Coconut source)
                if _coconut_match_args_len == 1:  #191 (line in Coconut source)
                    if not _coconut_match_kwargs:  #191 (line in Coconut source)
                        _coconut_match_check_0 = True  #191 (line in Coconut source)
                if _coconut_match_check_0:  #191 (line in Coconut source)

                    return (["line", []], None)  #191 (line in Coconut source)



            if not _coconut_match_check_0:  #176 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _shape', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #176 (line in Coconut source)
            return None  #176 (line in Coconut source)

    _coconut_recursive_func_0 = _shape  #176 (line in Coconut source)



def fromTop(section: Rectangle, bitmap: BitmapData) -> (_coconut.typing.Tuple[int, int, int, int]):  #194 (line in Coconut source)
    """Where a section is in an image whose first row is at the top, and its size."""  #195 (line in Coconut source)
    _coconut_where_x_0, _coconut_where_y_0 = section.rectPos  #202 (line in Coconut source)
    _coconut_where_width_0, _coconut_where_height_0 = section.rectSize  #203 (line in Coconut source)
    _coconut_where_full_0 = bitmap.bitmapSize[1]  #204 (line in Coconut source)


    return (  #196 (line in Coconut source)
        _coconut_where_x_0, _coconut_where_y_0 if bitmap.bitmapFormat.rowOrder == TopToBottom() else _coconut_where_full_0 - _coconut_where_y_0 - _coconut_where_height_0, _coconut_where_width_0, _coconut_where_height_0)  #198 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromTop)  #194 (line in Coconut source)


def _ring(radius: float, thickness: float, start: float, end: float) -> _coconut.typing.Sequence[T.Any]:  #207 (line in Coconut source)
    _coconut_where_r_0, _coconut_where_w_0 = abs(radius), abs(thickness)  #211 (line in Coconut source)
    _coconut_where_first_0, _coconut_where_along_0 = sweep(start, end)  #212 (line in Coconut source)


    return (["arc", _coconut_where_r_0, _coconut_where_first_0, _coconut_where_first_0 + _coconut_where_along_0] if thickness == 0  #208 (line in Coconut source)
        else ["ring", max(0, _coconut_where_r_0 - _coconut_where_w_0 / 2), _coconut_where_r_0 + _coconut_where_w_0 / 2, _coconut_where_first_0, _coconut_where_first_0 + _coconut_where_along_0])  #209 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_ring)  #207 (line in Coconut source)


@_coconut_tco  #215 (line in Coconut source)
def toJSON(x: T.Any) -> str:  #215 (line in Coconut source)
    return _coconut_tail_call_of(_json.dumps)(x, separators=(",", ":"))  #215 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toJSON)  #215 (line in Coconut source)


def dataURL(bitmap: BitmapData) -> str:  #218 (line in Coconut source)
    return ("data:image/png;base64,"  #219 (line in Coconut source)
        + _base64.b64encode(encodePng(imageOfBitmapData(bitmap))).decode())  #220 (line in Coconut source)


# Events:

if not TYPE_CHECKING: _coconut_lazy_annotate_def(dataURL)  #218 (line in Coconut source)


_SPECIAL: T.Dict[str, SpecialKey] = {  #226 (line in Coconut source)
    " ": KeySpace(),  #227 (line in Coconut source)
    "Escape": KeyEsc(),  #228 (line in Coconut source)
    "ArrowUp": KeyUp(),  #229 (line in Coconut source)
    "ArrowDown": KeyDown(),  #230 (line in Coconut source)
    "ArrowLeft": KeyLeft(),  #231 (line in Coconut source)
    "ArrowRight": KeyRight(),  #232 (line in Coconut source)
    "Tab": KeyTab(),  #233 (line in Coconut source)
    "Enter": KeyEnter(),  #234 (line in Coconut source)
    "Backspace": KeyBackspace(),  #235 (line in Coconut source)
    "Insert": KeyInsert(),  #236 (line in Coconut source)
    "NumLock": KeyNumLock(),  #237 (line in Coconut source)
    "NumLockRight": KeyNumLock(),  #238 (line in Coconut source)
    "Delete": KeyDelete(),  #239 (line in Coconut source)
    "PageUp": KeyPageUp(),  #240 (line in Coconut source)
    "PageDown": KeyPageDown(),  #241 (line in Coconut source)
    "Home": KeyHome(),  #242 (line in Coconut source)
    "End": KeyEnd(),  #243 (line in Coconut source)
    "Shift": KeyShiftL(),  #244 (line in Coconut source)
    "ShiftRight": KeyShiftR(),  #245 (line in Coconut source)
    "Control": KeyCtrlL(),  #246 (line in Coconut source)
    "ControlRight": KeyCtrlR(),  #247 (line in Coconut source)
    "Alt": KeyAltL(),  #248 (line in Coconut source)
    "AltRight": KeyAltR(),  #249 (line in Coconut source)
    "AltGraph": KeyAltR(),  #250 (line in Coconut source)
    "AltGraphRight": KeyAltR(),  #251 (line in Coconut source)
    "NumpadDivide": KeyPadDivide(),  #252 (line in Coconut source)
    "NumpadMultiply": KeyPadMultiply(),  #253 (line in Coconut source)
    "NumpadSubtract": KeyPadSubtract(),  #254 (line in Coconut source)
    "NumpadAdd": KeyPadAdd(),  #255 (line in Coconut source)
    "NumpadDecimal": KeyPadDecimal(),  #256 (line in Coconut source)
    "NumpadEqual": KeyPadEqual(),  #257 (line in Coconut source)
    "NumpadEnter": KeyPadEnter()  #258 (line in Coconut source)
    } | {  #259 (line in Coconut source)
    f"F{i}": key for i, key in enumerate([  #260 (line in Coconut source)
        KeyF1(), KeyF2(), KeyF3(), KeyF4(), KeyF5(), KeyF6(), KeyF7(), KeyF8(), KeyF9(),  #261 (line in Coconut source)
        KeyF10(), KeyF11(), KeyF12(), KeyF13(), KeyF14(), KeyF15(), KeyF16(), KeyF17(),  #262 (line in Coconut source)
        KeyF18(), KeyF19(), KeyF20(), KeyF21(), KeyF22(), KeyF23(), KeyF24(), KeyF25()],  #263 (line in Coconut source)
    1)  #264 (line in Coconut source)
    } | {  #265 (line in Coconut source)
    f"Numpad{i}": key for i, key in enumerate([  #266 (line in Coconut source)
        KeyPad0(), KeyPad1(), KeyPad2(), KeyPad3(), KeyPad4(), KeyPad5(), KeyPad6(),  #267 (line in Coconut source)
        KeyPad7(), KeyPad8(), KeyPad9()])}  #268 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #226 (line in Coconut source)

_BUTTONS: T.Dict[int, MouseButton] = {  #272 (line in Coconut source)
    0: LeftButton(), 1: MiddleButton(), 2: RightButton()}  #273 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #272 (line in Coconut source)


if TYPE_CHECKING:  #277 (line in Coconut source)
    @_coconut_tco  #277 (line in Coconut source)
    def _key(what: str, name: T.Any) -> Key:  #277 (line in Coconut source)

        if what == "mouse":  #279 (line in Coconut source)
            number = name  #279 (line in Coconut source)
            return Mouse(_BUTTONS.get(number, AdditionalButton(number)))  #279 (line in Coconut source)
        if what == "wheel":  #280 (line in Coconut source)
            way = name  #280 (line in Coconut source)
            return Mouse(WheelUp() if way < 0 else WheelDown())  #280 (line in Coconut source)
        _coconut_case_name_0 = name  #281 (line in Coconut source)
        if _coconut_case_name_0 in _SPECIAL:  #281 (line in Coconut source)
            return Special(_SPECIAL[_coconut_case_name_0])  #281 (line in Coconut source)
        _coconut_case_name_1 = name  #282 (line in Coconut source)
        if len(_coconut_case_name_1) == 1:  #282 (line in Coconut source)
            return Char(_coconut_case_name_1)  #282 (line in Coconut source)
        return Special(KeyUnknown())  #283 (line in Coconut source)


else:  #277 (line in Coconut source)
    @_coconut_tco  #277 (line in Coconut source)
    @_coconut_match_params('1 what, name', {"what": 'str', "name": 'T.Any', "return": 'Key'})  #277 (line in Coconut source)
    def _key(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #277 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #277 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #277 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #277 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #277 (line in Coconut source)
        if not _coconut_match_check_1:  #279 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #279 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("number" in _coconut_match_kwargs)):  #279 (line in Coconut source)
                if _coconut_match_args[0] == "mouse":  #279 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("number")  #279 (line in Coconut source)
                    _coconut_match_set_name_number = _coconut_match_temp_18  #279 (line in Coconut source)
                    if not _coconut_match_kwargs:  #279 (line in Coconut source)
                        _coconut_match_check_1 = True  #279 (line in Coconut source)
            if _coconut_match_check_1:  #279 (line in Coconut source)
                number = _coconut_match_set_name_number  #279 (line in Coconut source)

                return _coconut_tail_call_of(Mouse)(_BUTTONS.get(number, AdditionalButton(number)))  #279 (line in Coconut source)

        if not _coconut_match_check_1:  #280 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #280 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("way" in _coconut_match_kwargs)):  #280 (line in Coconut source)
                if _coconut_match_args[0] == "wheel":  #280 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("way")  #280 (line in Coconut source)
                    _coconut_match_set_name_way = _coconut_match_temp_19  #280 (line in Coconut source)
                    if not _coconut_match_kwargs:  #280 (line in Coconut source)
                        _coconut_match_check_1 = True  #280 (line in Coconut source)
            if _coconut_match_check_1:  #280 (line in Coconut source)
                way = _coconut_match_set_name_way  #280 (line in Coconut source)

                return _coconut_tail_call_of(Mouse)(WheelUp() if way < 0 else WheelDown())  #280 (line in Coconut source)

        if not _coconut_match_check_1:  #281 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #281 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("name" in _coconut_match_kwargs)):  #281 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("name")  #281 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_temp_20  #281 (line in Coconut source)
                if not _coconut_match_kwargs:  #281 (line in Coconut source)
                    _coconut_match_check_1 = True  #281 (line in Coconut source)
            if _coconut_match_check_1:  #281 (line in Coconut source)
                name = _coconut_match_set_name_name  #281 (line in Coconut source)
                if name in _SPECIAL:  #281 (line in Coconut source)

                    return _coconut_tail_call_of(Special)(_SPECIAL[name])  #281 (line in Coconut source)
                else:  #281 (line in Coconut source)
                    _coconut_match_check_1 = False  #281 (line in Coconut source)

        if not _coconut_match_check_1:  #282 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #282 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("name" in _coconut_match_kwargs)):  #282 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("name")  #282 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_temp_21  #282 (line in Coconut source)
                if not _coconut_match_kwargs:  #282 (line in Coconut source)
                    _coconut_match_check_1 = True  #282 (line in Coconut source)
            if _coconut_match_check_1:  #282 (line in Coconut source)
                name = _coconut_match_set_name_name  #282 (line in Coconut source)
                if len(name) == 1:  #282 (line in Coconut source)

                    return _coconut_tail_call_of(Char)(name)  #282 (line in Coconut source)
                else:  #282 (line in Coconut source)
                    _coconut_match_check_1 = False  #282 (line in Coconut source)

        if not _coconut_match_check_1:  #283 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #283 (line in Coconut source)
            if _coconut_match_args_len == 2:  #283 (line in Coconut source)
                if not _coconut_match_kwargs:  #283 (line in Coconut source)
                    _coconut_match_check_1 = True  #283 (line in Coconut source)
            if _coconut_match_check_1:  #283 (line in Coconut source)

                return _coconut_tail_call_of(Special)(KeyUnknown())  #283 (line in Coconut source)



        if _coconut_match_check_1 is False:  #277 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _key', _coconut_match_args, _coconut_match_kwargs)  #277 (line in Coconut source)




@_coconut_tco  #286 (line in Coconut source)
def _state(is_down: bool) -> KeyState:  #286 (line in Coconut source)
    if is_down:  #286 (line in Coconut source)
        return _coconut_tail_call_of(Down)()  #286 (line in Coconut source)
    return _coconut_tail_call_of(Up)()  #286 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_state)  #286 (line in Coconut source)


if TYPE_CHECKING:  #289 (line in Coconut source)
    @_coconut_tco  #289 (line in Coconut source)
    def eventOf(said: T.Any) -> Maybe[Event]:  #289 (line in Coconut source)
        """What the page said happened, if it isn't that it's ready for the next frame."""  #289 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((said,)))  #292 (line in Coconut source)
        if _coconut.isinstance(said, _coconut.abc.Sequence) and not _coconut.isinstance(said, (_coconut.str, _coconut.bytes)) and _coconut.len(said) == 9 and _coconut.bool():  #292 (line in Coconut source)
            _coconut_case_item_0 = said[0]  # pyright: ignore[reportGeneralTypeIssues]  #292 (line in Coconut source)
            assert _coconut_case_item_0 == "key"  #292 (line in Coconut source)
            what = said[1]  # pyright: ignore[reportGeneralTypeIssues]  #292 (line in Coconut source)
            name = said[2]  # pyright: ignore[reportGeneralTypeIssues]  #292 (line in Coconut source)
            is_down = said[3]  # pyright: ignore[reportGeneralTypeIssues]  #292 (line in Coconut source)
            shift = said[4]  # pyright: ignore[reportGeneralTypeIssues]  #292 (line in Coconut source)
            ctrl = said[5]  # pyright: ignore[reportGeneralTypeIssues]  #292 (line in Coconut source)
            alt = said[6]  # pyright: ignore[reportGeneralTypeIssues]  #292 (line in Coconut source)
            _coconut_case_x_0 = said[7]  # pyright: ignore[reportGeneralTypeIssues]  #292 (line in Coconut source)
            _coconut_case_y_0 = said[8]  # pyright: ignore[reportGeneralTypeIssues]  #292 (line in Coconut source)
            return Just(EventKey(  #292 (line in Coconut source)
                _key(what, name),  #293 (line in Coconut source)
                _state(is_down),  #294 (line in Coconut source)
                Modifiers(_state(shift), _state(ctrl), _state(alt)),  #295 (line in Coconut source)
                (_coconut_case_x_0, _coconut_case_y_0)))  #296 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((said,)))  #298 (line in Coconut source)
        if _coconut.isinstance(said, _coconut.abc.Sequence) and not _coconut.isinstance(said, (_coconut.str, _coconut.bytes)) and _coconut.len(said) == 3 and _coconut.bool():  #298 (line in Coconut source)
            _coconut_case_item_1 = said[0]  # pyright: ignore[reportGeneralTypeIssues]  #298 (line in Coconut source)
            assert _coconut_case_item_1 == "motion"  #298 (line in Coconut source)
            _coconut_case_x_1 = said[1]  # pyright: ignore[reportGeneralTypeIssues]  #298 (line in Coconut source)
            _coconut_case_y_1 = said[2]  # pyright: ignore[reportGeneralTypeIssues]  #298 (line in Coconut source)
            return Just(EventMotion((_coconut_case_x_1, _coconut_case_y_1)))  #298 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((said,)))  #299 (line in Coconut source)
        if _coconut.isinstance(said, _coconut.abc.Sequence) and not _coconut.isinstance(said, (_coconut.str, _coconut.bytes)) and _coconut.len(said) == 3 and _coconut.bool():  #299 (line in Coconut source)
            _coconut_case_item_2 = said[0]  # pyright: ignore[reportGeneralTypeIssues]  #299 (line in Coconut source)
            assert _coconut_case_item_2 == "resize"  #299 (line in Coconut source)
            width = said[1]  # pyright: ignore[reportGeneralTypeIssues]  #299 (line in Coconut source)
            height = said[2]  # pyright: ignore[reportGeneralTypeIssues]  #299 (line in Coconut source)
            return Just(EventResize((width, height)))  #299 (line in Coconut source)
        return nothing  #300 (line in Coconut source)


else:  #289 (line in Coconut source)
    @_coconut_tco  #289 (line in Coconut source)
    @_coconut_match_params('1 said', {"said": 'T.Any', "return": 'Maybe[Event]'})  #289 (line in Coconut source)
    def eventOf(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #289 (line in Coconut source)
        """What the page said happened, if it isn't that it's ready for the next frame."""  #289 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #289 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #289 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #289 (line in Coconut source)
        if not _coconut_match_check_2:  #292 (line in Coconut source)
            if _coconut_match_args_len == 1:  #292 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[0]  #292 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_22, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_22, _coconut.list) or _coconut.isinstance(_coconut_match_temp_22, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_22, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_22) == 9) and (_coconut_match_temp_22[0] == "key"):  #292 (line in Coconut source)
                    _coconut_match_set_name_what = _coconut_match_temp_22[1]  #292 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_match_temp_22[2]  #292 (line in Coconut source)
                    _coconut_match_set_name_is_down = _coconut_match_temp_22[3]  #292 (line in Coconut source)
                    _coconut_match_set_name_shift = _coconut_match_temp_22[4]  #292 (line in Coconut source)
                    _coconut_match_set_name_ctrl = _coconut_match_temp_22[5]  #292 (line in Coconut source)
                    _coconut_match_set_name_alt = _coconut_match_temp_22[6]  #292 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_22[7]  #292 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_22[8]  #292 (line in Coconut source)
                    if not _coconut_match_kwargs:  #292 (line in Coconut source)
                        _coconut_match_check_2 = True  #292 (line in Coconut source)
            if _coconut_match_check_2:  #292 (line in Coconut source)
                what = _coconut_match_set_name_what  #292 (line in Coconut source)
                name = _coconut_match_set_name_name  #292 (line in Coconut source)
                is_down = _coconut_match_set_name_is_down  #292 (line in Coconut source)
                shift = _coconut_match_set_name_shift  #292 (line in Coconut source)
                ctrl = _coconut_match_set_name_ctrl  #292 (line in Coconut source)
                alt = _coconut_match_set_name_alt  #292 (line in Coconut source)
                x = _coconut_match_set_name_x  #292 (line in Coconut source)
                y = _coconut_match_set_name_y  #292 (line in Coconut source)
                if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_22, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_22, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_22, _coconut.str_like_types)):  #292 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(["key", what, name, is_down, shift, ctrl, alt, x, y])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #292 (line in Coconut source)

                return _coconut_tail_call_of(Just)(EventKey(  #292 (line in Coconut source)
                    _key(what, name),  #293 (line in Coconut source)
                    _state(is_down),  #294 (line in Coconut source)
                    Modifiers(_state(shift), _state(ctrl), _state(alt)),  #295 (line in Coconut source)
                    (x, y)))  #296 (line in Coconut source)

        if not _coconut_match_check_2:  #298 (line in Coconut source)
            if not TYPE_CHECKING:  #298 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.len(_coconut_match_args[0]) if (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list) or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[0], "ndim", 1) != 0)) else -1) if _coconut_match_args_len == 1 else -1  #298 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 3:  #298 (line in Coconut source)
                if _coconut_match_args_len == 1:  #298 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_args[0]  #298 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_23, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_23, _coconut.list) or _coconut.isinstance(_coconut_match_temp_23, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_23, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_23) == 3) and (_coconut_match_temp_23[0] == "motion"):  #298 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_23[1]  #298 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_23[2]  #298 (line in Coconut source)
                        if not _coconut_match_kwargs:  #298 (line in Coconut source)
                            _coconut_match_check_2 = True  #298 (line in Coconut source)
                if _coconut_match_check_2:  #298 (line in Coconut source)
                    x = _coconut_match_set_name_x  #298 (line in Coconut source)
                    y = _coconut_match_set_name_y  #298 (line in Coconut source)
                    if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_23, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_23, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_23, _coconut.str_like_types)):  #298 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(["motion", x, y])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #298 (line in Coconut source)

                    return _coconut_tail_call_of(Just)(EventMotion((x, y)))  #298 (line in Coconut source)

        if not _coconut_match_check_2:  #299 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 3:  #299 (line in Coconut source)
                if _coconut_match_args_len == 1:  #299 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_args[0]  #299 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_24, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_24, _coconut.list) or _coconut.isinstance(_coconut_match_temp_24, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_24, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_24) == 3) and (_coconut_match_temp_24[0] == "resize"):  #299 (line in Coconut source)
                        _coconut_match_set_name_width = _coconut_match_temp_24[1]  #299 (line in Coconut source)
                        _coconut_match_set_name_height = _coconut_match_temp_24[2]  #299 (line in Coconut source)
                        if not _coconut_match_kwargs:  #299 (line in Coconut source)
                            _coconut_match_check_2 = True  #299 (line in Coconut source)
                if _coconut_match_check_2:  #299 (line in Coconut source)
                    width = _coconut_match_set_name_width  #299 (line in Coconut source)
                    height = _coconut_match_set_name_height  #299 (line in Coconut source)
                    if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_24, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_24, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_24, _coconut.str_like_types)):  #299 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(["resize", width, height])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #299 (line in Coconut source)

                    return _coconut_tail_call_of(Just)(EventResize((width, height)))  #299 (line in Coconut source)

        if not _coconut_match_check_2:  #300 (line in Coconut source)
            if _coconut_match_args_len == 1:  #300 (line in Coconut source)
                if not _coconut_match_kwargs:  #300 (line in Coconut source)
                    _coconut_match_check_2 = True  #300 (line in Coconut source)
            if _coconut_match_check_2:  #300 (line in Coconut source)

                return nothing  #300 (line in Coconut source)



        if _coconut_match_check_2 is False:  #289 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def eventOf', _coconut_match_args, _coconut_match_kwargs)  #289 (line in Coconut source)




__all__ = [  #303 (line in Coconut source)
    "SCRIPT", "cssColor", "Frame", "frameOf", "fromTop", "toJSON", "dataURL", "eventOf"]  #304 (line in Coconut source)
