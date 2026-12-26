#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xc29e5300

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/Clay/Display.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Clay.Display (from the clay package): how and where elements are displayed.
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



from prelude.Clay.Common import webkit  #5 (line in Coconut source)
from prelude.Clay.Property import _call  #6 (line in Coconut source)
from prelude.Clay.Property import merge  #6 (line in Coconut source)
from prelude.Clay.Property import Number  #6 (line in Coconut source)
from prelude.Clay.Property import Value  #6 (line in Coconut source)
from prelude.Clay.Size import _length  #7 (line in Coconut source)
from prelude.Clay.Size import Length  #7 (line in Coconut source)
from prelude.Clay.Stylesheet import Css  #8 (line in Coconut source)
from prelude.Clay.Stylesheet import key  #8 (line in Coconut source)

#: float :: FloatStyle -> Css
float: _coconut.typing.Callable[[FloatStyle], Css] = _coconut_partial(key, "float")  #11 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #11 (line in Coconut source)


class FloatStyle(Value):  #14 (line in Coconut source)
    """
    newtype FloatStyle = FloatStyle Value
    -- it can be none, inherit too
    """  #18 (line in Coconut source)


#: floatLeft, floatRight :: FloatStyle
floatLeft: FloatStyle = FloatStyle("left")  #22 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #22 (line in Coconut source)
floatRight: FloatStyle = FloatStyle("right")  #23 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #23 (line in Coconut source)


class Clear(Value):  #26 (line in Coconut source)
    """
    newtype Clear = Clear Value
    -- it can be none, inherit too
    """  #30 (line in Coconut source)


#: both :: Clear
both: Clear = Clear("both")  #34 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #34 (line in Coconut source)

#: clearLeft :: Clear
clearLeft: Clear = Clear("left")  #37 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #37 (line in Coconut source)

#: clearRight :: Clear
clearRight: Clear = Clear("right")  #40 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #40 (line in Coconut source)

#: clear :: Clear -> Css
clear: _coconut.typing.Callable[[Clear], Css] = _coconut_partial(key, "clear")  #43 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #43 (line in Coconut source)


class Position(Value):  #46 (line in Coconut source)
    """
    newtype Position = Position Value
    -- it can be inherit too
    """  #50 (line in Coconut source)


#: static, absolute, fixed, relative, sticky :: Position
static: Position = Position("static")  #54 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #54 (line in Coconut source)
absolute: Position = Position("absolute")  #55 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #55 (line in Coconut source)
fixed: Position = Position("fixed")  #56 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #56 (line in Coconut source)
relative: Position = Position("relative")  #57 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #57 (line in Coconut source)
sticky: Position = Position(merge(webkit, "sticky"))  #58 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #58 (line in Coconut source)

#: position :: Position -> Css
position: _coconut.typing.Callable[[Position], Css] = _coconut_partial(key, "position")  #61 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #61 (line in Coconut source)


class Display(Value):  #64 (line in Coconut source)
    """
    newtype Display = Display Value
    -- it can be none, inherit too
    """  #68 (line in Coconut source)


#: inline, block, listItem, runIn, inlineBlock, table, displayTable, inlineTable,
#:     tableRowGroup, tableHeaderGroup, tableFooterGroup, tableRow, tableColumnGroup,
#:     tableColumn, tableCell, tableCaption, displayNone, displayInherit, flex,
#:     inlineFlex, grid, inlineGrid :: Display
inline: Display = Display("inline")  #75 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #75 (line in Coconut source)
block: Display = Display("block")  #76 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #76 (line in Coconut source)
listItem: Display = Display("list-item")  #77 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #77 (line in Coconut source)
runIn: Display = Display("runIn")  #78 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #78 (line in Coconut source)
inlineBlock: Display = Display("inline-block")  #79 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #79 (line in Coconut source)
displayTable: Display = Display("table")  #80 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #80 (line in Coconut source)
table: Display = Display("table")  #81 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #81 (line in Coconut source)
inlineTable: Display = Display("inline-table")  #82 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #82 (line in Coconut source)
tableRowGroup: Display = Display("table-row-Group")  #83 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #83 (line in Coconut source)
tableHeaderGroup: Display = Display("table-header-group")  #84 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #84 (line in Coconut source)
tableFooterGroup: Display = Display("table-footer-group")  #85 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #85 (line in Coconut source)
tableRow: Display = Display("table-row")  #86 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #86 (line in Coconut source)
tableColumnGroup: Display = Display("table-column-group")  #87 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #87 (line in Coconut source)
tableColumn: Display = Display("table-column")  #88 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #88 (line in Coconut source)
tableCell: Display = Display("table-cell")  #89 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #89 (line in Coconut source)
tableCaption: Display = Display("table-caption")  #90 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #90 (line in Coconut source)
displayNone: Display = Display("none")  #91 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #91 (line in Coconut source)
displayInherit: Display = Display("inherit")  #92 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #92 (line in Coconut source)
flex: Display = Display("flex")  #93 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #93 (line in Coconut source)
inlineFlex: Display = Display("inline-flex")  #94 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #94 (line in Coconut source)
grid: Display = Display("grid")  #95 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #95 (line in Coconut source)
inlineGrid: Display = Display("inline-grid")  #96 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #96 (line in Coconut source)

#: display :: Display -> Css
display: _coconut.typing.Callable[[Display], Css] = _coconut_partial(key, "display")  #99 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #99 (line in Coconut source)


class Overflow(Value):  #102 (line in Coconut source)
    """
    newtype Overflow = Overflow Value
    -- it can be auto, inherit, hidden, visible too
    """  #106 (line in Coconut source)


#: scroll :: Overflow
scroll: Overflow = Overflow("scroll")  #110 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #110 (line in Coconut source)

#: overflow, overflowX, overflowY :: Overflow -> Css
overflow: _coconut.typing.Callable[[Overflow], Css] = _coconut_partial(key, "overflow")  #113 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #113 (line in Coconut source)
overflowX: _coconut.typing.Callable[[Overflow], Css] = _coconut_partial(key, "overflow-x")  #114 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #114 (line in Coconut source)
overflowY: _coconut.typing.Callable[[Overflow], Css] = _coconut_partial(key, "overflow-y")  #115 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #115 (line in Coconut source)


class Overscroll(Value):  #118 (line in Coconut source)
    """
    newtype Overscroll = Overscroll Value
    -- it can be none, auto, contain, inherit, initial, unset, revert, revertLayer too
    """  #122 (line in Coconut source)


#: overscrollBehavior :: Overscroll -> Css
overscrollBehavior: _coconut.typing.Callable[[Overscroll], Css] = _coconut_partial(key, "overscroll-behavior")  #126 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #126 (line in Coconut source)


@_coconut_tco  #129 (line in Coconut source)
def overscrollBehavior2(x: Overscroll, y: Overscroll) -> Css:  #129 (line in Coconut source)
    """
    overscrollBehavior2 :: Overscroll -> Overscroll -> Css
    """  #132 (line in Coconut source)
    return _coconut_tail_call_of(key)("overscroll-behavior", x, y)  #133 (line in Coconut source)


#: overscrollBehaviorX :: Overscroll -> Css
if not TYPE_CHECKING: _coconut_lazy_annotate_def(overscrollBehavior2)  #129 (line in Coconut source)


overscrollBehaviorX: _coconut.typing.Callable[[Overscroll], Css] = _coconut_partial(key, "overscroll-behavior-x")  #137 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #137 (line in Coconut source)

#: overscrollBehaviorY :: Overscroll -> Css
overscrollBehaviorY: _coconut.typing.Callable[[Overscroll], Css] = _coconut_partial(key, "overscroll-behavior-y")  #140 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #140 (line in Coconut source)

#: overscrollBehaviorBlock :: Overscroll -> Css
overscrollBehaviorBlock: _coconut.typing.Callable[[Overscroll], Css] = _coconut_partial(key, "overscroll-behavior-block")  #143 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #143 (line in Coconut source)

#: overscrollBehaviorInline :: Overscroll -> Css
overscrollBehaviorInline: _coconut.typing.Callable[[Overscroll], Css] = _coconut_partial(key, "overscroll-behavior-inline")  #146 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #146 (line in Coconut source)


class Visibility(Value):  #149 (line in Coconut source)
    """
    newtype Visibility = Visibility Value
    -- it can be inherit, hidden, unset, visible too
    """  #153 (line in Coconut source)


#: separate, collapse :: Visibility
collapse: Visibility = Visibility("collapse")  #157 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #157 (line in Coconut source)
separate: Visibility = Visibility("separate")  #158 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #158 (line in Coconut source)

#: visibility :: Visibility -> Css
visibility: _coconut.typing.Callable[[Visibility], Css] = _coconut_partial(key, "visibility")  #161 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #161 (line in Coconut source)


class Clip(Value):  #164 (line in Coconut source)
    """
    newtype Clip = Clip Value
    -- it can be auto, inherit too
    """  #168 (line in Coconut source)


#: clip :: Clip -> Css
clip: _coconut.typing.Callable[[Clip], Css] = _coconut_partial(key, "clip")  #172 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #172 (line in Coconut source)

#: opacity :: Number -> Css
opacity: _coconut.typing.Callable[[Number], Css] = _coconut_partial(key, "opacity")  #175 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #175 (line in Coconut source)


class PointerEvents(Value):  #178 (line in Coconut source)
    """
    newtype PointerEvents = PointerEvents Value
    -- it can be auto, visible, none, inherit too
    """  #182 (line in Coconut source)


#: visiblePainted, visibleFill, visibleStroke, painted, fillEvents, strokeEvents,
#:     allEvents :: PointerEvents
visiblePainted: PointerEvents = PointerEvents("visiblePainted")  #187 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #187 (line in Coconut source)
visibleFill: PointerEvents = PointerEvents("visibleFill")  #188 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #188 (line in Coconut source)
visibleStroke: PointerEvents = PointerEvents("visibleStroke")  #189 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #189 (line in Coconut source)
painted: PointerEvents = PointerEvents("painted")  #190 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #190 (line in Coconut source)
fillEvents: PointerEvents = PointerEvents("fill")  #191 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #191 (line in Coconut source)
strokeEvents: PointerEvents = PointerEvents("stroke")  #192 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #192 (line in Coconut source)
allEvents: PointerEvents = PointerEvents("all")  #193 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #193 (line in Coconut source)

#: pointerEvents :: PointerEvents -> Css
pointerEvents: _coconut.typing.Callable[[PointerEvents], Css] = _coconut_partial(key, "pointer-events")  #196 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #196 (line in Coconut source)


class VerticalAlignValue(Value):  #199 (line in Coconut source)
    """
    newtype VerticalAlignValue = VerticalAlignValue Value
    -- it can be baseline too
    """  #203 (line in Coconut source)


#: middle, vAlignSub, vAlignSuper, textTop, textBottom, vAlignTop, vAlignBottom,
#:     vAlignBaseline :: VerticalAlignValue
middle: VerticalAlignValue = VerticalAlignValue("middle")  #208 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #208 (line in Coconut source)
vAlignSub: VerticalAlignValue = VerticalAlignValue("sub")  #209 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #209 (line in Coconut source)
vAlignSuper: VerticalAlignValue = VerticalAlignValue("super")  #210 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #210 (line in Coconut source)
textTop: VerticalAlignValue = VerticalAlignValue("text-top")  #211 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #211 (line in Coconut source)
textBottom: VerticalAlignValue = VerticalAlignValue("text-bottom")  #212 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #212 (line in Coconut source)
vAlignTop: VerticalAlignValue = VerticalAlignValue("top")  #213 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #213 (line in Coconut source)
vAlignBottom: VerticalAlignValue = VerticalAlignValue("bottom")  #214 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #214 (line in Coconut source)


class CursorValue(Value):  #217 (line in Coconut source)
    """
    newtype CursorValue = CursorValue Value
    -- it can be inherit, auto, none too
    """  #221 (line in Coconut source)


#: cursorDefault, contextMenu, help, pointer, cursorProgress, wait, cell, crosshair,
#:     cursorText, vText, alias, cursorCopy, move, noDrop, notAllowed, grab, grabbing,
#:     allScroll, colResize, rowResize, nResize, eResize, sResize, wResize, neResize,
#:     nwResize, seResize, swResize, ewResize, nsResize, neswResize, nwseResize, zoomIn,
#:     zoomOut :: CursorValue Value
cursorDefault: CursorValue = CursorValue("default")  #229 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #229 (line in Coconut source)
contextMenu: CursorValue = CursorValue("context-menu")  #230 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #230 (line in Coconut source)
help: CursorValue = CursorValue("help")  #231 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #231 (line in Coconut source)
pointer: CursorValue = CursorValue("pointer")  #232 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #232 (line in Coconut source)
cursorProgress: CursorValue = CursorValue("progress")  #233 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #233 (line in Coconut source)
wait: CursorValue = CursorValue("wait")  #234 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #234 (line in Coconut source)
cell: CursorValue = CursorValue("cell")  #235 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #235 (line in Coconut source)
crosshair: CursorValue = CursorValue("crosshair")  #236 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #236 (line in Coconut source)
cursorText: CursorValue = CursorValue("text")  #237 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #237 (line in Coconut source)
vText: CursorValue = CursorValue("vertical-text")  #238 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #238 (line in Coconut source)
alias: CursorValue = CursorValue("alias")  #239 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #239 (line in Coconut source)
cursorCopy: CursorValue = CursorValue("copy")  #240 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #240 (line in Coconut source)
move: CursorValue = CursorValue("move")  #241 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #241 (line in Coconut source)
noDrop: CursorValue = CursorValue("no-drop")  #242 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #242 (line in Coconut source)
notAllowed: CursorValue = CursorValue("not-allowed")  #243 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #243 (line in Coconut source)
grab: CursorValue = CursorValue("grab")  #244 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #244 (line in Coconut source)
grabbing: CursorValue = CursorValue("grabbing")  #245 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #245 (line in Coconut source)
allScroll: CursorValue = CursorValue("all-scroll")  #246 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #246 (line in Coconut source)
colResize: CursorValue = CursorValue("col-resize")  #247 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #247 (line in Coconut source)
rowResize: CursorValue = CursorValue("row-resize")  #248 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #248 (line in Coconut source)
nResize: CursorValue = CursorValue("n-resize")  #249 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #249 (line in Coconut source)
eResize: CursorValue = CursorValue("e-resize")  #250 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #250 (line in Coconut source)
sResize: CursorValue = CursorValue("s-resize")  #251 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #251 (line in Coconut source)
wResize: CursorValue = CursorValue("w-resize")  #252 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #252 (line in Coconut source)
neResize: CursorValue = CursorValue("ne-resize")  #253 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #253 (line in Coconut source)
nwResize: CursorValue = CursorValue("nw-resize")  #254 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #254 (line in Coconut source)
seResize: CursorValue = CursorValue("se-resize")  #255 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #255 (line in Coconut source)
swResize: CursorValue = CursorValue("sw-resize")  #256 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #256 (line in Coconut source)
ewResize: CursorValue = CursorValue("ew-resize")  #257 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #257 (line in Coconut source)
nsResize: CursorValue = CursorValue("ns-resize")  #258 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #258 (line in Coconut source)
neswResize: CursorValue = CursorValue("nesw-resize")  #259 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #259 (line in Coconut source)
nwseResize: CursorValue = CursorValue("nwse-resize")  #260 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #260 (line in Coconut source)
zoomIn: CursorValue = CursorValue("zoom-in")  #261 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #261 (line in Coconut source)
zoomOut: CursorValue = CursorValue("zoom-out")  #262 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #262 (line in Coconut source)


def rect(t: Length, r: Length, b: Length, l: Length) -> Clip:  #265 (line in Coconut source)
    """
    rect :: Size a -> Size a -> Size a -> Size a -> Clip
    """  #268 (line in Coconut source)
    return Clip(_call("rect", *map(_length, (t, r, b, l))).unValue)  #269 (line in Coconut source)


#: zIndex :: Integer -> Css
if not TYPE_CHECKING: _coconut_lazy_annotate_def(rect)  #265 (line in Coconut source)


zIndex: _coconut.typing.Callable[[int], Css] = _coconut_partial(key, "z-index")  #273 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #273 (line in Coconut source)

#: verticalAlign :: VerticalAlign a => a -> Css
verticalAlign: _coconut.typing.Callable[[_coconut.typing.Union[VerticalAlignValue, Length]], Css] = _coconut_base_compose(_length, (_coconut_partial(key, "vertical-align"), 0, False))  #276 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #276 (line in Coconut source)

#: vAlignBaseline :: VerticalAlignValue
vAlignBaseline: VerticalAlignValue = VerticalAlignValue("baseline")  #279 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #279 (line in Coconut source)

#: cursor :: Cursor a => a -> Css
cursor: _coconut.typing.Callable[[CursorValue], Css] = _coconut_partial(key, "cursor")  #282 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #282 (line in Coconut source)


def cursorUrl(s: str) -> CursorValue:  #285 (line in Coconut source)
    """
    cursorUrl :: Text -> CursorValue Value
    """  #288 (line in Coconut source)
    return CursorValue(f'url("{s}")')  #289 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cursorUrl)  #285 (line in Coconut source)


__all__ = [  #292 (line in Coconut source)
    "float",  #293 (line in Coconut source)
    "floatLeft",  #294 (line in Coconut source)
    "floatRight",  #295 (line in Coconut source)
    "both",  #296 (line in Coconut source)
    "clearLeft",  #297 (line in Coconut source)
    "clearRight",  #298 (line in Coconut source)
    "clear",  #299 (line in Coconut source)
    "static",  #300 (line in Coconut source)
    "absolute",  #301 (line in Coconut source)
    "fixed",  #302 (line in Coconut source)
    "relative",  #303 (line in Coconut source)
    "sticky",  #304 (line in Coconut source)
    "position",  #305 (line in Coconut source)
    "inline",  #306 (line in Coconut source)
    "block",  #307 (line in Coconut source)
    "listItem",  #308 (line in Coconut source)
    "runIn",  #309 (line in Coconut source)
    "inlineBlock",  #310 (line in Coconut source)
    "displayTable",  #311 (line in Coconut source)
    "table",  #312 (line in Coconut source)
    "inlineTable",  #313 (line in Coconut source)
    "tableRowGroup",  #314 (line in Coconut source)
    "tableHeaderGroup",  #315 (line in Coconut source)
    "tableFooterGroup",  #316 (line in Coconut source)
    "tableRow",  #317 (line in Coconut source)
    "tableColumnGroup",  #318 (line in Coconut source)
    "tableColumn",  #319 (line in Coconut source)
    "tableCell",  #320 (line in Coconut source)
    "tableCaption",  #321 (line in Coconut source)
    "displayNone",  #322 (line in Coconut source)
    "displayInherit",  #323 (line in Coconut source)
    "flex",  #324 (line in Coconut source)
    "inlineFlex",  #325 (line in Coconut source)
    "grid",  #326 (line in Coconut source)
    "inlineGrid",  #327 (line in Coconut source)
    "display",  #328 (line in Coconut source)
    "scroll",  #329 (line in Coconut source)
    "overflow",  #330 (line in Coconut source)
    "overflowX",  #331 (line in Coconut source)
    "overflowY",  #332 (line in Coconut source)
    "overscrollBehavior",  #333 (line in Coconut source)
    "overscrollBehaviorX",  #334 (line in Coconut source)
    "overscrollBehaviorY",  #335 (line in Coconut source)
    "overscrollBehaviorBlock",  #336 (line in Coconut source)
    "overscrollBehaviorInline",  #337 (line in Coconut source)
    "collapse",  #338 (line in Coconut source)
    "separate",  #339 (line in Coconut source)
    "visibility",  #340 (line in Coconut source)
    "clip",  #341 (line in Coconut source)
    "opacity",  #342 (line in Coconut source)
    "visiblePainted",  #343 (line in Coconut source)
    "visibleFill",  #344 (line in Coconut source)
    "visibleStroke",  #345 (line in Coconut source)
    "painted",  #346 (line in Coconut source)
    "fillEvents",  #347 (line in Coconut source)
    "strokeEvents",  #348 (line in Coconut source)
    "allEvents",  #349 (line in Coconut source)
    "pointerEvents",  #350 (line in Coconut source)
    "middle",  #351 (line in Coconut source)
    "vAlignSub",  #352 (line in Coconut source)
    "vAlignSuper",  #353 (line in Coconut source)
    "textTop",  #354 (line in Coconut source)
    "textBottom",  #355 (line in Coconut source)
    "vAlignTop",  #356 (line in Coconut source)
    "vAlignBottom",  #357 (line in Coconut source)
    "cursorDefault",  #358 (line in Coconut source)
    "contextMenu",  #359 (line in Coconut source)
    "help",  #360 (line in Coconut source)
    "pointer",  #361 (line in Coconut source)
    "cursorProgress",  #362 (line in Coconut source)
    "wait",  #363 (line in Coconut source)
    "cell",  #364 (line in Coconut source)
    "crosshair",  #365 (line in Coconut source)
    "cursorText",  #366 (line in Coconut source)
    "vText",  #367 (line in Coconut source)
    "alias",  #368 (line in Coconut source)
    "cursorCopy",  #369 (line in Coconut source)
    "move",  #370 (line in Coconut source)
    "noDrop",  #371 (line in Coconut source)
    "notAllowed",  #372 (line in Coconut source)
    "grab",  #373 (line in Coconut source)
    "grabbing",  #374 (line in Coconut source)
    "allScroll",  #375 (line in Coconut source)
    "colResize",  #376 (line in Coconut source)
    "rowResize",  #377 (line in Coconut source)
    "nResize",  #378 (line in Coconut source)
    "eResize",  #379 (line in Coconut source)
    "sResize",  #380 (line in Coconut source)
    "wResize",  #381 (line in Coconut source)
    "neResize",  #382 (line in Coconut source)
    "nwResize",  #383 (line in Coconut source)
    "seResize",  #384 (line in Coconut source)
    "swResize",  #385 (line in Coconut source)
    "ewResize",  #386 (line in Coconut source)
    "nsResize",  #387 (line in Coconut source)
    "neswResize",  #388 (line in Coconut source)
    "nwseResize",  #389 (line in Coconut source)
    "zoomIn",  #390 (line in Coconut source)
    "zoomOut",  #391 (line in Coconut source)
    "zIndex",  #392 (line in Coconut source)
    "verticalAlign",  #393 (line in Coconut source)
    "vAlignBaseline",  #394 (line in Coconut source)
    "cursor",  #395 (line in Coconut source)
    "FloatStyle",  #396 (line in Coconut source)
    "Clear",  #397 (line in Coconut source)
    "Position",  #398 (line in Coconut source)
    "Display",  #399 (line in Coconut source)
    "Overflow",  #400 (line in Coconut source)
    "Overscroll",  #401 (line in Coconut source)
    "overscrollBehavior2",  #402 (line in Coconut source)
    "Visibility",  #403 (line in Coconut source)
    "Clip",  #404 (line in Coconut source)
    "PointerEvents",  #405 (line in Coconut source)
    "VerticalAlignValue",  #406 (line in Coconut source)
    "CursorValue",  #407 (line in Coconut source)
    "rect",  #408 (line in Coconut source)
    "cursorUrl"]  #409 (line in Coconut source)
