#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xdb8926cc

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/Clay/Flexbox.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Clay.Flexbox (from the clay package): flexible boxes.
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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #5 (line in Coconut source)

from prelude.Clay.Property import Value  #7 (line in Coconut source)
from prelude.Clay.Size import _length  #8 (line in Coconut source)
from prelude.Clay.Size import Length  #8 (line in Coconut source)
from prelude.Clay.Stylesheet import Css  #9 (line in Coconut source)
from prelude.Clay.Stylesheet import key  #9 (line in Coconut source)

#: flexEnd :: FlexEnd a => a
flexEnd: T.Any = Value("flex-end")  #12 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #12 (line in Coconut source)

#: flexStart :: FlexStart a => a
flexStart: T.Any = Value("flex-start")  #15 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #15 (line in Coconut source)

#: spaceAround :: SpaceAround a => a
spaceAround: T.Any = Value("space-around")  #18 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #18 (line in Coconut source)

#: spaceBetween :: SpaceBetween a => a
spaceBetween: T.Any = Value("space-between")  #21 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #21 (line in Coconut source)

#: spaceEvenly :: SpaceEvenly a => a
spaceEvenly: T.Any = Value("space-evenly")  #24 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #24 (line in Coconut source)

#: stretch :: Stretch a => a
stretch: T.Any = Value("stretch")  #27 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #27 (line in Coconut source)


class AlignContentValue(Value):  #30 (line in Coconut source)
    """
    newtype AlignContentValue = AlignContentValue Value
    -- it can be inherit, flexStart, flexEnd, center, spaceBetween, spaceAround, spaceEvenly, stretch too
    """  #34 (line in Coconut source)


#: alignContent :: AlignContentValue -> Css
alignContent: _coconut.typing.Callable[[AlignContentValue], Css] = _coconut_partial(key, "align-content")  #38 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #38 (line in Coconut source)


class AlignItemsValue(Value):  #41 (line in Coconut source)
    """
    newtype AlignItemsValue = AlignItemsValue Value
    -- it can be inherit, baseline, center, flexEnd, flexStart, stretch too
    """  #45 (line in Coconut source)


#: alignItems :: AlignItemsValue -> Css
alignItems: _coconut.typing.Callable[[AlignItemsValue], Css] = _coconut_partial(key, "align-items")  #49 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #49 (line in Coconut source)


class AlignSelfValue(Value):  #52 (line in Coconut source)
    """
    newtype AlignSelfValue = AlignSelfValue Value
    -- it can be inherit, auto, baseline, center, flexEnd, flexStart, stretch too
    """  #56 (line in Coconut source)


#: alignSelf :: AlignSelfValue -> Css
alignSelf: _coconut.typing.Callable[[AlignSelfValue], Css] = _coconut_partial(key, "align-self")  #60 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #60 (line in Coconut source)

#: flexBasis :: Size a -> Css
flexBasis: _coconut.typing.Callable[[Length], Css] = _coconut_base_compose(_length, (_coconut_partial(key, "flex-basis"), 0, False))  #63 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #63 (line in Coconut source)


class FlexDirection(Value):  #66 (line in Coconut source)
    """
    newtype FlexDirection = FlexDirection Value
    """  #69 (line in Coconut source)


#: row, rowReverse, column, columnReverse :: FlexDirection
row: FlexDirection = FlexDirection("row")  #73 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #73 (line in Coconut source)
rowReverse: FlexDirection = FlexDirection("row-reverse")  #74 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #74 (line in Coconut source)
column: FlexDirection = FlexDirection("column")  #75 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #75 (line in Coconut source)
columnReverse: FlexDirection = FlexDirection("column-reverse")  #76 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #76 (line in Coconut source)

#: flexDirection :: FlexDirection -> Css
flexDirection: _coconut.typing.Callable[[FlexDirection], Css] = _coconut_partial(key, "flex-direction")  #79 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #79 (line in Coconut source)


@_coconut_tco  #82 (line in Coconut source)
def flexFlow(d: FlexDirection, w: FlexWrap) -> Css:  #82 (line in Coconut source)
    """
    flexFlow :: FlexDirection -> FlexWrap -> Css
    """  #85 (line in Coconut source)
    return _coconut_tail_call_of(key)("flex-flow", d, w)  #86 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(flexFlow)  #82 (line in Coconut source)


class FlexWrap(Value):  #89 (line in Coconut source)
    """
    newtype FlexWrap = FlexWrap Value
    """  #92 (line in Coconut source)


#: nowrap, wrap, wrapReverse :: FlexWrap
nowrap: FlexWrap = FlexWrap("nowrap")  #96 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #96 (line in Coconut source)
wrap: FlexWrap = FlexWrap("wrap")  #97 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #97 (line in Coconut source)
wrapReverse: FlexWrap = FlexWrap("wrap-reverse")  #98 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #98 (line in Coconut source)

#: flexWrap :: FlexWrap -> Css
flexWrap: _coconut.typing.Callable[[FlexWrap], Css] = _coconut_partial(key, "flex-wrap")  #101 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #101 (line in Coconut source)


class JustifyContentValue(Value):  #104 (line in Coconut source)
    """
    newtype JustifyContentValue = JustifyContentValue Value
    -- it can be inherit, center, flexEnd, flexStart, spaceAround, spaceBetween, spaceEvenly, stretch too
    """  #108 (line in Coconut source)


#: justifyContent :: JustifyContentValue -> Css
justifyContent: _coconut.typing.Callable[[JustifyContentValue], Css] = _coconut_partial(key, "justify-content")  #112 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #112 (line in Coconut source)


@_coconut_tco  #115 (line in Coconut source)
def flex(grow: int, shrink: int, basis: Length) -> Css:  #115 (line in Coconut source)
    """
    flex :: Int -> Int -> Size b -> Css
    """  #118 (line in Coconut source)
    return _coconut_tail_call_of(key)("flex", grow, shrink, _length(basis))  #119 (line in Coconut source)


#: flexGrow, flexShrink :: Int -> Css
if not TYPE_CHECKING: _coconut_lazy_annotate_def(flex)  #115 (line in Coconut source)


flexGrow: _coconut.typing.Callable[[int], Css] = _coconut_partial(key, "flex-grow")  #123 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #123 (line in Coconut source)
flexShrink: _coconut.typing.Callable[[int], Css] = _coconut_partial(key, "flex-shrink")  #124 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #124 (line in Coconut source)

#: order :: Int -> Css
order: _coconut.typing.Callable[[int], Css] = _coconut_partial(key, "order")  #127 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #127 (line in Coconut source)


__all__ = [  #130 (line in Coconut source)
    "flexEnd",  #131 (line in Coconut source)
    "flexStart",  #132 (line in Coconut source)
    "spaceAround",  #133 (line in Coconut source)
    "spaceBetween",  #134 (line in Coconut source)
    "spaceEvenly",  #135 (line in Coconut source)
    "stretch",  #136 (line in Coconut source)
    "alignContent",  #137 (line in Coconut source)
    "alignItems",  #138 (line in Coconut source)
    "alignSelf",  #139 (line in Coconut source)
    "flexBasis",  #140 (line in Coconut source)
    "row",  #141 (line in Coconut source)
    "rowReverse",  #142 (line in Coconut source)
    "column",  #143 (line in Coconut source)
    "columnReverse",  #144 (line in Coconut source)
    "flexDirection",  #145 (line in Coconut source)
    "nowrap",  #146 (line in Coconut source)
    "wrap",  #147 (line in Coconut source)
    "wrapReverse",  #148 (line in Coconut source)
    "flexWrap",  #149 (line in Coconut source)
    "justifyContent",  #150 (line in Coconut source)
    "flexGrow",  #151 (line in Coconut source)
    "flexShrink",  #152 (line in Coconut source)
    "order",  #153 (line in Coconut source)
    "AlignContentValue",  #154 (line in Coconut source)
    "AlignItemsValue",  #155 (line in Coconut source)
    "AlignSelfValue",  #156 (line in Coconut source)
    "FlexDirection",  #157 (line in Coconut source)
    "flexFlow",  #158 (line in Coconut source)
    "FlexWrap",  #159 (line in Coconut source)
    "JustifyContentValue",  #160 (line in Coconut source)
    "flex"]  #161 (line in Coconut source)
