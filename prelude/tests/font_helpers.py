#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x2129d1bc

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/tests/font_helpers.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""A small TrueType font for tests, made by hand: a triangle for A, a circle for O, and both for Å."""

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
from __coconut__ import *  # pyright: ignore[reportAssignmentType]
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



from struct import pack  #3 (line in Coconut source)


def _glyph(contours: _coconut.typing.Sequence[_coconut.typing.Sequence[(_coconut.typing.Tuple[int, int, int])]]) -> bytes:  #6 (line in Coconut source)
    """An outline, from points that are (whether it's on the curve, x, y)."""  #7 (line in Coconut source)
    points = [point for contour in contours for point in contour]  #8 (line in Coconut source)
    xs, ys = [x for _, x, _ in points], [y for _, _, y in points]  #9 (line in Coconut source)
    ends = [sum(map(len, contours[:i + 1])) - 1 for i in range(len(contours))]  #10 (line in Coconut source)
    steps = [  #11 (line in Coconut source)
        [after - before for before, after in zip([0, *part], part)] for part in (xs, ys)]  #12 (line in Coconut source)
    return (  #14 (line in Coconut source)
        pack(">hhhhh", len(contours), min(xs), min(ys), max(xs), max(ys))  #15 (line in Coconut source)
        + pack(f">{len(ends)}HH", *ends, 0)  #16 (line in Coconut source)
        + bytes((on for on, _, _ in points))  #17 (line in Coconut source)
        + b"".join((pack(f">{len(part)}h", *part) for part in steps)))  #18 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_glyph)  #6 (line in Coconut source)


SQUARE = _glyph([[(1, 100, 0), (1, 100, 500), (1, 600, 500), (1, 600, 0)],])  #22 (line in Coconut source)
TRIANGLE = _glyph([[(1, 0, 0), (1, 300, 700), (1, 600, 0)],])  #23 (line in Coconut source)
# (a curve through points that aren't written, which are between the ones that are)
CIRCLE = _glyph([[(0, 0, 0), (0, 0, 800), (0, 800, 800), (0, 800, 0)],])  #25 (line in Coconut source)
# the triangle, and half of the circle's size at (200, 750)
BOTH = (  #27 (line in Coconut source)
    pack(">hhhhh", -1, 0, 0, 600, 1150)  #28 (line in Coconut source)
    + pack(">HHbb", 0x0022, 1, 0, 0)  #29 (line in Coconut source)
    + pack(">HHhhh", 0x000B, 2, 200, 750, 0x2000))  #30 (line in Coconut source)


def _padded(raw: bytes) -> bytes:  #34 (line in Coconut source)
    return raw + bytes(-len(raw) % 4)  #34 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_padded)  #34 (line in Coconut source)


def tinyFont(family: str="Tiny", style: int=0) -> bytes:  #37 (line in Coconut source)
    """A font whose em is 1000 units, that goes from 900 above the baseline to 200 below it."""  #38 (line in Coconut source)
    glyphs = list(map(_padded, [SQUARE, TRIANGLE, CIRCLE, BOTH, b""]))  #39 (line in Coconut source)
    places = [sum(map(len, glyphs[:i])) for i in range(len(glyphs) + 1)]  #40 (line in Coconut source)
    # characters from "A" to "A", from "O" to "O", " ", and "Å", in order, each with the glyph that it's for
    kinds = [(32, 4), (65, 1), (79, 2), (0xC5, 3), (0xFFFF, 0)]  #42 (line in Coconut source)
    codes = [code for code, _ in kinds]  #43 (line in Coconut source)
    segments = pack(  #44 (line in Coconut source)
        ">" + "H" * 5 + "H" + "H" * 5 + "H" * 5 + "H" * 5,  #45 (line in Coconut source)
        *codes, 0, *codes, *((glyph - code) % 65536 for code, glyph in kinds), *[0,] * 5)  #46 (line in Coconut source)
    subtable = pack(">HHHHHHH", 4, 14 + len(segments), 0, 10, 8, 2, 2) + segments  #48 (line in Coconut source)
    name = family.encode("utf-16-be")  #49 (line in Coconut source)
    tables = {  #50 (line in Coconut source)
        b"cmap": pack(">HHHHI", 0, 1, 3, 1, 12) + subtable,  #51 (line in Coconut source)
        b"glyf": b"".join(glyphs),  #52 (line in Coconut source)
        b"head": pack(  #53 (line in Coconut source)
            ">IIIIHHQQhhhhHHhhh",  #54 (line in Coconut source)
            65536,  #55 (line in Coconut source)
            0,  #56 (line in Coconut source)
            0,  #57 (line in Coconut source)
            0x5F0F3CF5,  #58 (line in Coconut source)
            0,  #59 (line in Coconut source)
            1000,  #60 (line in Coconut source)
            0,  #61 (line in Coconut source)
            0,  #62 (line in Coconut source)
            0,  #63 (line in Coconut source)
            0,  #64 (line in Coconut source)
            800,  #65 (line in Coconut source)
            1150,  #66 (line in Coconut source)
            style,  #67 (line in Coconut source)
            8,  #68 (line in Coconut source)
            2,  #69 (line in Coconut source)
            1,  #70 (line in Coconut source)
            0),  #71 (line in Coconut source)
        b"hhea": pack(">Ihhh", 65536, 900, -200, 0) + bytes(24) + pack(">H", 4),  #73 (line in Coconut source)
        b"hmtx": pack(">HhHhHhHhh", 700, 100, 600, 0, 850, 0, 600, 0, 0),  #74 (line in Coconut source)
        b"loca": pack(f">{len(places)}I", *places),  #75 (line in Coconut source)
        b"maxp": pack(">IH", 65536, len(glyphs)),  #76 (line in Coconut source)
        b"name": pack(">HHHHHHHHH", 0, 1, 18, 3, 1, 0x409, 1, len(name), 0) + name}  #77 (line in Coconut source)
    starts = (  #79 (line in Coconut source)
        (list)(  #85 (line in Coconut source)
        scan(  #80 (line in Coconut source)
            (_coconut.operator.add),  #81 (line in Coconut source)
            (len(_padded(table)) for table in tables.values()),  #82 (line in Coconut source)
            12 + 16 * len(tables))))  #83 (line in Coconut source)
    return (  #87 (line in Coconut source)
        pack(">IHHHH", 65536, len(tables), 0, 0, 0)  #88 (line in Coconut source)
        + b"".join(  #89 (line in Coconut source)
            (pack(">4sIII", key, 0, start, len(table))  #90 (line in Coconut source)
            for (key, table), start in zip(tables.items(), starts)))  #91 (line in Coconut source)
        + b"".join(map(_padded, tables.values())))  #93 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(tinyFont)  #37 (line in Coconut source)
