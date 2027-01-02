#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xb1e56634

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../prelude-source/Granite/Flame.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Granite.Flame: flame graphs of the difference between two measurements, as SVG.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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



from itertools import accumulate  #5 (line in Coconut source)
if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

from prelude.Granite.Color import Color  #8 (line in Coconut source)
from prelude.Granite.Color import colorHex  #8 (line in Coconut source)
from prelude.Granite.Internal.Util import escXml  #9 (line in Coconut source)
from prelude.Granite.Internal.Util import showD  #9 (line in Coconut source)
from prelude.Granite.Internal.Util import truncatePx  #9 (line in Coconut source)
from prelude.Granite.Render.Svg import attr  #10 (line in Coconut source)
from prelude.Granite.Render.Svg import svgDoc  #10 (line in Coconut source)
from prelude.Granite.Render.Svg import svgRect  #10 (line in Coconut source)


class FlameNode(_coconut.NamedTuple("FlameNode", [("fnLabel", 'str'), ("fnPos", 'float'), ("fnNeg", 'float'), ("fnChildren", '_coconut.typing.Sequence[FlameNode]')])):  #13 (line in Coconut source)
    """
    data FlameNode = FlameNode { fnLabel :: Text, fnPos, fnNeg :: Double, fnChildren :: [FlameNode] }
    -- a function, how many more and fewer bytes it has, and what it calls
    """  #17 (line in Coconut source)

    __slots__ = ()  #13 (line in Coconut source)
    _coconut_is_data = True  #13 (line in Coconut source)
    __match_args__ = ('fnLabel', 'fnPos', 'fnNeg', 'fnChildren')  #13 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #13 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #13 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #13 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #13 (line in Coconut source)
    def __eq__(self, other):  #13 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #13 (line in Coconut source)
    def __hash__(self):  #13 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #13 (line in Coconut source)
    if not TYPE_CHECKING:  #13 (line in Coconut source)
        fnLabel: str  #13 (line in Coconut source)
        fnPos: float  #13 (line in Coconut source)
        fnNeg: float  #13 (line in Coconut source)
        fnChildren: _coconut.typing.Sequence[FlameNode]  #13 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #13 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #13 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #13 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #13 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #13 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (fnLabel, fnPos, fnNeg, fnChildren,) = _coconut.data_field_getters(4)  #13 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #13 (line in Coconut source)
    def __new__(cls, fnLabel: str, fnPos: float, fnNeg: float, fnChildren: _coconut.typing.Sequence[FlameNode]=()):  #13 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (fnLabel, fnPos, fnNeg, fnChildren))  #13 (line in Coconut source)
    if not TYPE_CHECKING:  #13 (line in Coconut source)
        _coconut_data_defaults = {3: __new__.__defaults__[0]}  #13 (line in Coconut source)
        _field_defaults = {"fnChildren": __new__.__defaults__[0]}  #13 (line in Coconut source)
    __record_syntax__ = True  #19 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('fnLabel', 'fnPos', 'fnNeg', 'fnChildren'))  #19 (line in Coconut source)

class FlameOpts(_coconut.NamedTuple("FlameOpts", [("foWidth", 'float'), ("foRowH", 'float'), ("foMaxDepth", 'int'), ("foTitle", 'str'), ("foMinPx", 'float')])):  #22 (line in Coconut source)
    """
    data FlameOpts = FlameOpts { foWidth, foRowH :: Double, foMaxDepth :: Int, foTitle :: Text, foMinPx :: Double }
    """  #31 (line in Coconut source)

    __slots__ = ()  #22 (line in Coconut source)
    _coconut_is_data = True  #22 (line in Coconut source)
    __match_args__ = ('foWidth', 'foRowH', 'foMaxDepth', 'foTitle', 'foMinPx')  #22 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #22 (line in Coconut source)
    def __eq__(self, other):  #22 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #22 (line in Coconut source)
    def __hash__(self):  #22 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #22 (line in Coconut source)
    if not TYPE_CHECKING:  #22 (line in Coconut source)
        foWidth: float  #22 (line in Coconut source)
        foRowH: float  #22 (line in Coconut source)
        foMaxDepth: int  #22 (line in Coconut source)
        foTitle: str  #22 (line in Coconut source)
        foMinPx: float  #22 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #22 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #22 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #22 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #22 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #22 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (foWidth, foRowH, foMaxDepth, foTitle, foMinPx,) = _coconut.data_field_getters(5)  #22 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #22 (line in Coconut source)
    def __new__(cls,  #22 (line in Coconut source)
        foWidth: float=1200,  #23 (line in Coconut source)
        foRowH: float=18,  #24 (line in Coconut source)
        foMaxDepth: int=24,  #25 (line in Coconut source)
        foTitle: str="Differential flame graph",  #26 (line in Coconut source)
        foMinPx: float=1.5):  #27 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (foWidth, foRowH, foMaxDepth, foTitle, foMinPx))  #22 (line in Coconut source)
    if not TYPE_CHECKING:  #22 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4]}  #22 (line in Coconut source)
        _field_defaults = {"foWidth": __new__.__defaults__[0], "foRowH": __new__.__defaults__[1], "foMaxDepth": __new__.__defaults__[2], "foTitle": __new__.__defaults__[3], "foMinPx": __new__.__defaults__[4]}  #22 (line in Coconut source)
    __record_syntax__ = True  #33 (line in Coconut source)


    #: defFlameOpts :: FlameOpts
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('foWidth', 'foRowH', 'foMaxDepth', 'foTitle', 'foMinPx'))  #33 (line in Coconut source)

defFlameOpts = FlameOpts()  #37 (line in Coconut source)

_RED = Color(206, 80, 80)  #39 (line in Coconut source)
_BLUE = Color(80, 100, 206)  #40 (line in Coconut source)


class _Frame(_coconut.NamedTuple("_Frame", [("node", 'FlameNode'), ("depth", 'int'), ("x", 'float'), ("width", 'float')])):  #43 (line in Coconut source)
    __slots__ = ()  #43 (line in Coconut source)
    _coconut_is_data = True  #43 (line in Coconut source)
    __match_args__ = ('node', 'depth', 'x', 'width')  #43 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #43 (line in Coconut source)
    def __eq__(self, other):  #43 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #43 (line in Coconut source)
    def __hash__(self):  #43 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #43 (line in Coconut source)
    if not TYPE_CHECKING:  #43 (line in Coconut source)
        node: FlameNode  #43 (line in Coconut source)
        depth: int  #43 (line in Coconut source)
        x: float  #43 (line in Coconut source)
        width: float  #43 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #43 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #43 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #43 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #43 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #43 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (node, depth, x, width,) = _coconut.data_field_getters(4)  #43 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #43 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('node', 'depth', 'x', 'width'))  #43 (line in Coconut source)


@_coconut_tco  #46 (line in Coconut source)
def flameDiff(root: FlameNode, opts: FlameOpts=defFlameOpts) -> str:  #46 (line in Coconut source)
    """
    flameDiff :: FlameNode -> FlameOpts -> Text
    -- each as wide as its bytes, more in red and fewer in blue, above what it calls
    """  #50 (line in Coconut source)
    _coconut_where_frames_0 = list(_frames(opts, _Frame(root, 0, 0, opts.foWidth)))  #56 (line in Coconut source)
    _coconut_where_top_0 = 24 if opts.foTitle else 0  #57 (line in Coconut source)
    _coconut_where_heading_0 = (  #58 (line in Coconut source)
        "<text"  #59 (line in Coconut source)
        + attr("x", 8)  #60 (line in Coconut source)
        + attr("y", 16)  #61 (line in Coconut source)
        + attr("font-size", 13)  #62 (line in Coconut source)
        + attr("font-weight", "600")  #63 (line in Coconut source)
        + attr("fill", "#222")  #64 (line in Coconut source)
        + f">{escXml(opts.foTitle)}</text>\n"  #65 (line in Coconut source)
        if opts.foTitle  #66 (line in Coconut source)
        else "")  #67 (line in Coconut source)


    return _coconut_tail_call_of(svgDoc)(  #51 (line in Coconut source)
        opts.foWidth,  #52 (line in Coconut source)
        _coconut_where_top_0 + (max((f.depth for f in _coconut_where_frames_0), default=0) + 1) * opts.foRowH + 4,  #53 (line in Coconut source)
        _coconut_where_heading_0 + "".join(_coconut.map(_coconut_partial(_drawn, opts, _coconut_where_top_0), _coconut_where_frames_0)))  #54 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(flameDiff)  #46 (line in Coconut source)


def _churn(node: FlameNode) -> float:  #71 (line in Coconut source)
    return node.fnPos + node.fnNeg  #71 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_churn)  #71 (line in Coconut source)


def _frames(opts: FlameOpts, frame: _Frame) -> _coconut.typing.Iterable[_Frame]:  #74 (line in Coconut source)
    """A frame and those below it, without any that are too narrow or too deep."""  #75 (line in Coconut source)
    return (()  #76 (line in Coconut source)
        if frame.depth > opts.foMaxDepth or frame.width < opts.foMinPx  #78 (line in Coconut source)
        else _coconut_chain(_coconut_lazy_list(_coconut_func() for _coconut_func in (lambda: (frame,), lambda: (f for child in _children(frame) for f in _frames(opts, child))))))  #79 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_frames)  #74 (line in Coconut source)


def _children(frame: _Frame) -> T.List[_Frame]:  #83 (line in Coconut source)
    """What a frame calls, from the widest."""  #84 (line in Coconut source)
    _coconut_where_total_0 = _churn(frame.node)  #93 (line in Coconut source)
    _coconut_where_nodes_0 = sorted(frame.node.fnChildren, key=_churn, reverse=True)  #94 (line in Coconut source)
    _coconut_where_widths_0 = (  #95 (line in Coconut source)
        [_churn(node) / _coconut_where_total_0 * frame.width for node in _coconut_where_nodes_0] if _coconut_where_total_0 > 0 else [])  #96 (line in Coconut source)


    return ([  #85 (line in Coconut source)
            _Frame(node, frame.depth + 1, x, width)  #87 (line in Coconut source)
            for node, x, width in zip(_coconut_where_nodes_0, accumulate([frame.x, *_coconut_where_widths_0]), _coconut_where_widths_0)] if  #88 (line in Coconut source)
        _coconut_where_total_0 > 0  #90 (line in Coconut source)
        else [])  #91 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_children)  #83 (line in Coconut source)


def _drawn(opts: FlameOpts, top: float, frame: _Frame) -> str:  #100 (line in Coconut source)
    _coconut_where_node_0 = frame.node  #111 (line in Coconut source)
    _coconut_where_y_0 = top + frame.depth * opts.foRowH  #112 (line in Coconut source)
    _coconut_where_height_0 = opts.foRowH - 1  #113 (line in Coconut source)
    _coconut_where_more_0 = _coconut_where_node_0.fnPos / _churn(_coconut_where_node_0) * frame.width if _churn(_coconut_where_node_0) > 0 else 0  #114 (line in Coconut source)


    return ("<g><title>"  #101 (line in Coconut source)
        + escXml(  #102 (line in Coconut source)
            f"{_coconut_where_node_0.fnLabel} (+{_megabytes(_coconut_where_node_0.fnPos)} / -{_megabytes(_coconut_where_node_0.fnNeg)})")  #103 (line in Coconut source)
        + "</title>"  #105 (line in Coconut source)
        + _rect(frame.x, _coconut_where_y_0, _coconut_where_more_0, _coconut_where_height_0, _RED)  #106 (line in Coconut source)
        + _rect(frame.x + _coconut_where_more_0, _coconut_where_y_0, frame.width - _coconut_where_more_0, _coconut_where_height_0, _BLUE)  #107 (line in Coconut source)
        + (_label(frame, _coconut_where_y_0 + _coconut_where_height_0 - 4) if frame.width >= 24 else "")  #108 (line in Coconut source)
        + "</g>\n")  #109 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_drawn)  #100 (line in Coconut source)


def _label(frame: _Frame, y: float) -> str:  #117 (line in Coconut source)
    _coconut_where_text_0, _coconut_where___0 = truncatePx(11, frame.width - 6, frame.node.fnLabel)  #125 (line in Coconut source)


    return ("<text"  #118 (line in Coconut source)
        + attr("x", frame.x + 3)  #119 (line in Coconut source)
        + attr("y", y)  #120 (line in Coconut source)
        + attr("font-size", 11)  #121 (line in Coconut source)
        + attr("fill", "#fff")  #122 (line in Coconut source)
        + f">{escXml(_coconut_where_text_0)}</text>\n")  #123 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_label)  #117 (line in Coconut source)


@_coconut_tco  #128 (line in Coconut source)
def _rect(x: float, y: float, w: float, h: float, color: Color) -> str:  #128 (line in Coconut source)
    if w > 0:  #137 (line in Coconut source)
        return _coconut_tail_call_of(svgRect)(  #129 (line in Coconut source)
                x,  #130 (line in Coconut source)
                y,  #131 (line in Coconut source)
                w,  #132 (line in Coconut source)
                h,  #133 (line in Coconut source)
                colorHex(color),  #134 (line in Coconut source)
                attr("stroke", "#ffffff") + attr("stroke-width", 0.5))  #135 (line in Coconut source)
    return ""  #138 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_rect)  #128 (line in Coconut source)


def _megabytes(size: float) -> str:  #142 (line in Coconut source)
    return showD(round(size / 1e6 * 10) / 10) + "MB"  #142 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_megabytes)  #142 (line in Coconut source)


__all__ = [  #145 (line in Coconut source)
    "defFlameOpts",  #146 (line in Coconut source)
    "flameDiff",  #147 (line in Coconut source)
    "FlameNode",  #148 (line in Coconut source)
    "FlameOpts"]  #149 (line in Coconut source)
