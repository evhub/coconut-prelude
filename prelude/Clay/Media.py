#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xdb45d55

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/Clay/Media.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Clay.Media (from the clay package): kinds of media and their features, for Clay.Stylesheet's query. Many of its names are
properties' too, so import it as a module: from prelude.Clay import Media.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-1])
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
if TYPE_CHECKING:
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, fmap, starmap, reiterable, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, MatchError, CoconutWarning, MYPY, enumerate, filter, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType]
else:
    from __coconut__ import *
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_StdlibProtocol, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

from prelude.Clay.Property import Value  #8 (line in Coconut source)
from prelude.Clay.Property import value  #8 (line in Coconut source)
from prelude.Clay.Size import _length  #9 (line in Coconut source)
from prelude.Clay.Size import Length  #9 (line in Coconut source)
from prelude.Clay.Stylesheet import Feature  #10 (line in Coconut source)
from prelude.Clay.Stylesheet import MediaType  #10 (line in Coconut source)

#: all, aural, braille, handheld, print, projection, screen, tty, tv, embossed ::
#:     MediaType
all: MediaType = MediaType("all")  #14 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #14 (line in Coconut source)
aural: MediaType = MediaType("aural")  #15 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #15 (line in Coconut source)
braille: MediaType = MediaType("braille")  #16 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #16 (line in Coconut source)
handheld: MediaType = MediaType("handheld")  #17 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #17 (line in Coconut source)
print: MediaType = MediaType("print")  #18 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #18 (line in Coconut source)
projection: MediaType = MediaType("projection")  #19 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #19 (line in Coconut source)
screen: MediaType = MediaType("screen")  #20 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #20 (line in Coconut source)
tty: MediaType = MediaType("tty")  #21 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #21 (line in Coconut source)
tv: MediaType = MediaType("tv")  #22 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #22 (line in Coconut source)
embossed: MediaType = MediaType("embossed")  #23 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #23 (line in Coconut source)


@_coconut_tco  #26 (line in Coconut source)
def _with(name: str, x: T.Any) -> Feature:  #26 (line in Coconut source)
    return _coconut_tail_call_of(Feature)(name, value(x))  #26 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with)  #26 (line in Coconut source)


@_coconut_tco  #29 (line in Coconut source)
def _sized(name: str, x: Length) -> Feature:  #29 (line in Coconut source)
    return _coconut_tail_call_of(Feature)(name, value(_length(x)))  #29 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sized)  #29 (line in Coconut source)


@_coconut_tco  #32 (line in Coconut source)
def _ratio(name: str, ratio: (_coconut.typing.Tuple[int, int])) -> Feature:  #32 (line in Coconut source)
    return _coconut_tail_call_of(Feature)(name, Value(f"{ratio[0]}/{ratio[1]}"))  #33 (line in Coconut source)


#: width, minWidth, maxWidth, height, minHeight, maxHeight, deviceWidth, minDeviceWidth,
#:     maxDeviceWidth, deviceHeight, minDeviceHeight, maxDeviceHeight :: Size LengthUnit
#:     -> Feature
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_ratio)  #32 (line in Coconut source)


width: _coconut.typing.Callable[[Length], Feature] = _coconut_partial(_sized, "width")  #39 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #39 (line in Coconut source)
minWidth: _coconut.typing.Callable[[Length], Feature] = _coconut_partial(_sized, "min-width")  #40 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #40 (line in Coconut source)
maxWidth: _coconut.typing.Callable[[Length], Feature] = _coconut_partial(_sized, "max-width")  #41 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #41 (line in Coconut source)
height: _coconut.typing.Callable[[Length], Feature] = _coconut_partial(_sized, "height")  #42 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #42 (line in Coconut source)
minHeight: _coconut.typing.Callable[[Length], Feature] = _coconut_partial(_sized, "min-height")  #43 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #43 (line in Coconut source)
maxHeight: _coconut.typing.Callable[[Length], Feature] = _coconut_partial(_sized, "max-height")  #44 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #44 (line in Coconut source)
deviceWidth: _coconut.typing.Callable[[Length], Feature] = _coconut_partial(_sized, "device-width")  #45 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #45 (line in Coconut source)
minDeviceWidth: _coconut.typing.Callable[[Length], Feature] = _coconut_partial(_sized, "min-device-width")  #46 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #46 (line in Coconut source)
maxDeviceWidth: _coconut.typing.Callable[[Length], Feature] = _coconut_partial(_sized, "max-device-width")  #47 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #47 (line in Coconut source)
deviceHeight: _coconut.typing.Callable[[Length], Feature] = _coconut_partial(_sized, "device-height")  #48 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #48 (line in Coconut source)
minDeviceHeight: _coconut.typing.Callable[[Length], Feature] = _coconut_partial(_sized, "min-device-height")  #49 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #49 (line in Coconut source)
maxDeviceHeight: _coconut.typing.Callable[[Length], Feature] = _coconut_partial(_sized, "max-device-height")  #50 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #50 (line in Coconut source)

#: aspectRatio, minAspectRatio, maxAspectRatio, deviceAspectRatio, minDeviceAspectRatio,
#:     maxDeviceAspectRatio :: (Integer, Integer) -> Feature
aspectRatio: _coconut.typing.Callable[[(_coconut.typing.Tuple[int, int])], Feature] = _coconut_partial(_ratio, "aspect-ratio")  #54 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #54 (line in Coconut source)
minAspectRatio: _coconut.typing.Callable[[(_coconut.typing.Tuple[int, int])], Feature] = _coconut_partial(_ratio, "min-aspect-ratio")  #55 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #55 (line in Coconut source)
maxAspectRatio: _coconut.typing.Callable[[(_coconut.typing.Tuple[int, int])], Feature] = _coconut_partial(_ratio, "max-aspect-ratio")  #56 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #56 (line in Coconut source)
deviceAspectRatio: _coconut.typing.Callable[[(_coconut.typing.Tuple[int, int])], Feature] = _coconut_partial(_ratio, "device-aspect-ratio")  #57 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #57 (line in Coconut source)
minDeviceAspectRatio: _coconut.typing.Callable[[(_coconut.typing.Tuple[int, int])], Feature] = _coconut_partial(_ratio, "min-device-aspect-ratio")  #58 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #58 (line in Coconut source)
maxDeviceAspectRatio: _coconut.typing.Callable[[(_coconut.typing.Tuple[int, int])], Feature] = _coconut_partial(_ratio, "max-device-aspect-ratio")  #59 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #59 (line in Coconut source)

#: color, monochrome, scan, grid :: Feature
color: Feature = Feature("color")  #62 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #62 (line in Coconut source)
monochrome: Feature = Feature("monochrome")  #63 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #63 (line in Coconut source)
scan: Feature = Feature("scan")  #64 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #64 (line in Coconut source)
grid: Feature = Feature("grid")  #65 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #65 (line in Coconut source)

#: minColor, maxColor, colorIndex, minColorIndex, maxColorIndex, minMonochrome,
#:     maxMonochrome :: Integer -> Feature
minColor: _coconut.typing.Callable[[int], Feature] = _coconut_partial(_with, "min-color")  #69 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #69 (line in Coconut source)
maxColor: _coconut.typing.Callable[[int], Feature] = _coconut_partial(_with, "max-color")  #70 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #70 (line in Coconut source)
colorIndex: _coconut.typing.Callable[[int], Feature] = _coconut_partial(_with, "color-index")  #71 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #71 (line in Coconut source)
minColorIndex: _coconut.typing.Callable[[int], Feature] = _coconut_partial(_with, "min-color-index")  #72 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #72 (line in Coconut source)
maxColorIndex: _coconut.typing.Callable[[int], Feature] = _coconut_partial(_with, "max-color-index")  #73 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #73 (line in Coconut source)
minMonochrome: _coconut.typing.Callable[[int], Feature] = _coconut_partial(_with, "min-monochrome")  #74 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #74 (line in Coconut source)
maxMonochrome: _coconut.typing.Callable[[int], Feature] = _coconut_partial(_with, "max-monochrome")  #75 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #75 (line in Coconut source)

#: resolution, minResolution, maxResolution :: Val a => a -> Feature
resolution: _coconut.typing.Callable[[Resolution], Feature] = _coconut_partial(_with, "resolution")  #78 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #78 (line in Coconut source)
minResolution: _coconut.typing.Callable[[Resolution], Feature] = _coconut_partial(_with, "min-resolution")  #79 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #79 (line in Coconut source)
maxResolution: _coconut.typing.Callable[[Resolution], Feature] = _coconut_partial(_with, "max-resolution")  #80 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #80 (line in Coconut source)


class Resolution(Value):  #83 (line in Coconut source)
    """
    newtype Resolution = Resolution Value
    """  #86 (line in Coconut source)


def dpi(n: int) -> Resolution:  #89 (line in Coconut source)
    """
    dpi :: Integer -> Resolution
    """  #92 (line in Coconut source)
    return Resolution(f"{n}dpi")  #93 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dpi)  #89 (line in Coconut source)


def dppx(n: int) -> Resolution:  #96 (line in Coconut source)
    """
    dppx :: Integer -> Resolution
    """  #99 (line in Coconut source)
    return Resolution(f"{n}dppx")  #100 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dppx)  #96 (line in Coconut source)


class ColorScheme(Value):  #103 (line in Coconut source)
    """
    newtype ColorScheme = ColorScheme Value
    """  #106 (line in Coconut source)


#: light, dark :: ColorScheme
light: ColorScheme = ColorScheme("light")  #110 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #110 (line in Coconut source)
dark: ColorScheme = ColorScheme("dark")  #111 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #111 (line in Coconut source)

#: prefersColorScheme :: ColorScheme -> Feature
prefersColorScheme: _coconut.typing.Callable[[ColorScheme], Feature] = _coconut_partial(_with, "prefers-color-scheme")  #114 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #114 (line in Coconut source)


__all__ = [  #117 (line in Coconut source)
    "all",  #118 (line in Coconut source)
    "aural",  #119 (line in Coconut source)
    "braille",  #120 (line in Coconut source)
    "handheld",  #121 (line in Coconut source)
    "print",  #122 (line in Coconut source)
    "projection",  #123 (line in Coconut source)
    "screen",  #124 (line in Coconut source)
    "tty",  #125 (line in Coconut source)
    "tv",  #126 (line in Coconut source)
    "embossed",  #127 (line in Coconut source)
    "width",  #128 (line in Coconut source)
    "minWidth",  #129 (line in Coconut source)
    "maxWidth",  #130 (line in Coconut source)
    "height",  #131 (line in Coconut source)
    "minHeight",  #132 (line in Coconut source)
    "maxHeight",  #133 (line in Coconut source)
    "deviceWidth",  #134 (line in Coconut source)
    "minDeviceWidth",  #135 (line in Coconut source)
    "maxDeviceWidth",  #136 (line in Coconut source)
    "deviceHeight",  #137 (line in Coconut source)
    "minDeviceHeight",  #138 (line in Coconut source)
    "maxDeviceHeight",  #139 (line in Coconut source)
    "aspectRatio",  #140 (line in Coconut source)
    "minAspectRatio",  #141 (line in Coconut source)
    "maxAspectRatio",  #142 (line in Coconut source)
    "deviceAspectRatio",  #143 (line in Coconut source)
    "minDeviceAspectRatio",  #144 (line in Coconut source)
    "maxDeviceAspectRatio",  #145 (line in Coconut source)
    "color",  #146 (line in Coconut source)
    "monochrome",  #147 (line in Coconut source)
    "scan",  #148 (line in Coconut source)
    "grid",  #149 (line in Coconut source)
    "minColor",  #150 (line in Coconut source)
    "maxColor",  #151 (line in Coconut source)
    "colorIndex",  #152 (line in Coconut source)
    "minColorIndex",  #153 (line in Coconut source)
    "maxColorIndex",  #154 (line in Coconut source)
    "minMonochrome",  #155 (line in Coconut source)
    "maxMonochrome",  #156 (line in Coconut source)
    "resolution",  #157 (line in Coconut source)
    "minResolution",  #158 (line in Coconut source)
    "maxResolution",  #159 (line in Coconut source)
    "light",  #160 (line in Coconut source)
    "dark",  #161 (line in Coconut source)
    "prefersColorScheme",  #162 (line in Coconut source)
    "Resolution",  #163 (line in Coconut source)
    "dpi",  #164 (line in Coconut source)
    "dppx",  #165 (line in Coconut source)
    "ColorScheme"]  #166 (line in Coconut source)
