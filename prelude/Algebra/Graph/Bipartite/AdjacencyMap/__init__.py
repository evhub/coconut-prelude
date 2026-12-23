#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x87fc8fd2

# Compiled with Coconut version 3.4.0-post_dev36
# This file was compiled from ../../../../../prelude-source/Algebra/Graph/Bipartite/AdjacencyMap/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Algebra.Graph.Bipartite.AdjacencyMap (from the algebraic-graphs package):
undirected graphs with two kinds of vertices, left and right, whose edges are
all between a left one and a right one.

    likes = edges([("Ann", "tea"), ("Bob", "tea"), ("Bob", "milk")])
    leftAdjacencyList(likes) == [("Ann", ["tea"]), ("Bob", ["milk", "tea"])]
    rightAdjacencyList(likes) == [("milk", ["Bob"]), ("tea", ["Ann", "Bob"])]

The two kinds can have different types, or the same one, where 1 on the left
and 1 on the right are different vertices. Bipartite.AdjacencyMap.Algorithm
finds matchings of these.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev36', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__))))))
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
            _coconut_module_name = _coconut_os.path.splitext(_coconut_os.path.basename(_coconut_file_dir))[0]
            if _coconut_module_name and _coconut_module_name[0].isalpha() and all(c.isalpha() or c.isdigit() for c in _coconut_module_name) and _coconut_os.path.exists(_coconut_os.path.join(_coconut_file_dir, "__init__.py")):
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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



if TYPE_CHECKING:  #15 (line in Coconut source)
    import typing as T  #15 (line in Coconut source)
else:  #15 (line in Coconut source)
    try:  #15 (line in Coconut source)
        T = _coconut.typing  #15 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #15 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #15 (line in Coconut source)

from prelude.base.show import showParen  #17 (line in Coconut source)
from prelude.base.show import showsPrec  #17 (line in Coconut source)
from prelude.base.types import Either  #18 (line in Coconut source)
from prelude.base.types import Left  #18 (line in Coconut source)
from prelude.base.types import Right  #18 (line in Coconut source)
from prelude.Algebra.Graph.Internal import Algebraic  #19 (line in Coconut source)
from prelude.Algebra.Graph.Internal import ordered  #19 (line in Coconut source)
import prelude.Algebra.Graph.AdjacencyMap as _AM  #20 (line in Coconut source)


if TYPE_CHECKING:  #23 (line in Coconut source)
    _Sets = _coconut.TypeAliasType("_Sets", 'T.Mapping[T.Any, T.FrozenSet[T.Any]]')  # type: _coconut.typing.TypeAlias  #23 (line in Coconut source)
else:  #23 (line in Coconut source)
    _Sets = _coconut_type_alias('_Sets', 'T.Mapping[T.Any, T.FrozenSet[T.Any]]', _coconut.globals())  #23 (line in Coconut source)



_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #27 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #27 (line in Coconut source)
if TYPE_CHECKING:  #27 (line in Coconut source)
    class _coconut_data_fields_AdjacencyMap(_coconut.typing.Tuple['frozendict[_coconut_typevar_A_0, T.FrozenSet[_coconut_typevar_B_0]]', 'frozendict[_coconut_typevar_B_0, T.FrozenSet[_coconut_typevar_A_0]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0, _coconut_typevar_B_0]):  #27 (line in Coconut source)
        __match_args__ = ('leftAdjacencyMap', 'rightAdjacencyMap')  #27 (line in Coconut source)
        def __new__(cls,  #27 (line in Coconut source)
            leftAdjacencyMap: 'frozendict[_coconut_typevar_A_0, T.FrozenSet[_coconut_typevar_B_0]]', rightAdjacencyMap: 'frozendict[_coconut_typevar_B_0, T.FrozenSet[_coconut_typevar_A_0]]'):  #28 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #27 (line in Coconut source)
        @_coconut.property  #27 (line in Coconut source)
        def leftAdjacencyMap(self) -> 'frozendict[_coconut_typevar_A_0, T.FrozenSet[_coconut_typevar_B_0]]':  #27 (line in Coconut source)
            raise _coconut.NotImplementedError()  #27 (line in Coconut source)
        @_coconut.property  #27 (line in Coconut source)
        def rightAdjacencyMap(self) -> 'frozendict[_coconut_typevar_B_0, T.FrozenSet[_coconut_typevar_A_0]]':  #27 (line in Coconut source)
            raise _coconut.NotImplementedError()  #27 (line in Coconut source)
else:  #27 (line in Coconut source)
    class _coconut_data_fields_AdjacencyMap(_coconut.typing.NamedTuple("AdjacencyMap", [("leftAdjacencyMap", 'frozendict[_coconut_typevar_A_0, T.FrozenSet[_coconut_typevar_B_0]]'), ("rightAdjacencyMap", 'frozendict[_coconut_typevar_B_0, T.FrozenSet[_coconut_typevar_A_0]]')]), _coconut.typing.Generic[_coconut_typevar_A_0, _coconut_typevar_B_0]):  #27 (line in Coconut source)
        __slots__ = ()  #27 (line in Coconut source)
@ordered  #26 (line in Coconut source)
class AdjacencyMap(_coconut_data_fields_AdjacencyMap[_coconut_typevar_A_0, _coconut_typevar_B_0],  #27 (line in Coconut source)
    Algebraic, _coconut.typing.Generic[_coconut_typevar_A_0, _coconut_typevar_B_0]):  #29 (line in Coconut source)
    """
    data AdjacencyMap a b = BAM {leftAdjacencyMap :: Map a (Set b), rightAdjacencyMap :: Map b (Set a)}
    """  #32 (line in Coconut source)
    __slots__ = ()  #27 (line in Coconut source)
    _coconut_is_data = True  #27 (line in Coconut source)
    __match_args__ = ('leftAdjacencyMap', 'rightAdjacencyMap')  #27 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #27 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #27 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #27 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #27 (line in Coconut source)
    def __eq__(self, other):  #27 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #27 (line in Coconut source)
    def __hash__(self):  #27 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #27 (line in Coconut source)
    if not TYPE_CHECKING:  #27 (line in Coconut source)
        leftAdjacencyMap: frozendict[_coconut_typevar_A_0, T.FrozenSet[_coconut_typevar_B_0]]  #27 (line in Coconut source)
        rightAdjacencyMap: frozendict[_coconut_typevar_B_0, T.FrozenSet[_coconut_typevar_A_0]]  #27 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #27 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #27 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #27 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #27 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #27 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (leftAdjacencyMap, rightAdjacencyMap,) = _coconut.data_field_getters(2)  #27 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #27 (line in Coconut source)

    @_coconut_tco  #33 (line in Coconut source)
    def __overlay__(self, other: T.Any) -> T.Any:  #33 (line in Coconut source)
        return _coconut_tail_call_of(overlay)(self, other)  #33 (line in Coconut source)


    @_coconut_tco  #35 (line in Coconut source)
    def __connect__(self, other: T.Any) -> T.Any:  #35 (line in Coconut source)
        return _coconut_tail_call_of(connect)(self, other)  #35 (line in Coconut source)


    @staticmethod  #37 (line in Coconut source)
    @_coconut_tco  #38 (line in Coconut source)
    def __vertex__(x: Either[T.Any, T.Any]) -> T.Any:  #38 (line in Coconut source)
        return _coconut_tail_call_of(vertex)(x)  #38 (line in Coconut source)


    @staticmethod  #40 (line in Coconut source)
    def __mempty__() -> T.Any:  #41 (line in Coconut source)
        return empty  #41 (line in Coconut source)


    @classmethod  #43 (line in Coconut source)
    @_coconut_tco  #44 (line in Coconut source)
    def __literal__(cls, x: T.Any) -> T.Any:  #44 (line in Coconut source)
        """A number is a vertex on the right, so swap(1) * 2 is an edge from 1 to 2."""  #45 (line in Coconut source)
        return _coconut_tail_call_of(rightVertex)(x)  #46 (line in Coconut source)


    @_coconut_tco  #48 (line in Coconut source)
    def __toAdjacencyMap__(self) -> T.Any:  #48 (line in Coconut source)
        return _coconut_tail_call_of(fromBipartite)(self)  #48 (line in Coconut source)


    def __orderKey__(self) -> T.Any:  #50 (line in Coconut source)
        return (vertexCount(self), vertexList(self), edgeCount(self), edgeList(self))  #50 (line in Coconut source)


    @_coconut_tco  #52 (line in Coconut source)
    def __showsPrec__(self, d: int) -> (_coconut.typing.Callable[[str], str]):  #52 (line in Coconut source)
        xs, ys, es = leftVertexList(self), rightVertexList(self), edgeList(self)  #53 (line in Coconut source)
        if not xs and not ys:  #54 (line in Coconut source)
            return lambda s: "empty" + s  #55 (line in Coconut source)
        shown_edges = _shown("edge", es[0]) if len(es) == 1 else _shown("edges", (es,))  #56 (line in Coconut source)
        alone = ([x for x in xs if not self.leftAdjacencyMap[x]], [y for y in ys if not self.rightAdjacencyMap[y]])  #57 (line in Coconut source)
        if not es:  #58 (line in Coconut source)
            return _coconut_tail_call_of(showParen)(d > 10, lambda s: _shown_vertices(xs, ys) + s)  #59 (line in Coconut source)
        if not any(alone):  #60 (line in Coconut source)
            return _coconut_tail_call_of(showParen)(d > 10, lambda s: shown_edges + s)  #61 (line in Coconut source)
        return _coconut_tail_call_of(showParen)(d > 10, lambda s: f"overlay ({_shown_vertices(*alone)}) ({shown_edges})" + s)  #62 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('leftAdjacencyMap', 'rightAdjacencyMap'))  #62 (line in Coconut source)

def _shown(name: str, args: _coconut.typing.Sequence[T.Any]) -> str:  #65 (line in Coconut source)
    return name + "".join((" " + showsPrec(11, x)("") for x in args))  #65 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shown)  #65 (line in Coconut source)


if TYPE_CHECKING:  #68 (line in Coconut source)
    @_coconut_tco  #68 (line in Coconut source)
    def _shown_vertices(xs: _coconut.typing.Sequence[T.Any], ys: _coconut.typing.Sequence[T.Any]) -> str:  #68 (line in Coconut source)

        _coconut_case_item_0 = xs  #70 (line in Coconut source)
        _coconut_case_item_1 = ys  #70 (line in Coconut source)
        if _coconut.bool():  #70 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_0, (_coconut.str, _coconut.bytes))  #70 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_0) == 1  #70 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_1, (_coconut.str, _coconut.bytes))  #70 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_1) == 0  #70 (line in Coconut source)
            x = _coconut_case_item_0[0]  # pyright: ignore[reportGeneralTypeIssues]  #70 (line in Coconut source)
            return _shown("leftVertex", [x,])  #70 (line in Coconut source)
        _coconut_case_item_2 = xs  #71 (line in Coconut source)
        _coconut_case_item_3 = ys  #71 (line in Coconut source)
        if _coconut.bool():  #71 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_2, (_coconut.str, _coconut.bytes))  #71 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_2) == 0  #71 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_3, (_coconut.str, _coconut.bytes))  #71 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_3) == 1  #71 (line in Coconut source)
            y = _coconut_case_item_3[0]  # pyright: ignore[reportGeneralTypeIssues]  #71 (line in Coconut source)
            return _shown("rightVertex", [y,])  #71 (line in Coconut source)
        return _shown("vertices", [xs, ys])  #72 (line in Coconut source)


#: empty :: AdjacencyMap a b
else:  #68 (line in Coconut source)
    @_coconut_tco  #68 (line in Coconut source)
    @_coconut_match_params('0 xs, ys', {"xs": '_coconut.typing.Sequence[T.Any]', "ys": '_coconut.typing.Sequence[T.Any]', "return": 'str'})  #69 (line in Coconut source)
    def _shown_vertices(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #68 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #68 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #68 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #68 (line in Coconut source)
        if not _coconut_match_check_0:  #70 (line in Coconut source)
            if _coconut_match_args_len == 2:  #70 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #70 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1]  #70 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_0) == 1) and ((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_1) == 0):  #70 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_0[0]  #70 (line in Coconut source)
                    if not _coconut_match_kwargs:  #70 (line in Coconut source)
                        _coconut_match_check_0 = True  #70 (line in Coconut source)
            if _coconut_match_check_0:  #70 (line in Coconut source)
                x = _coconut_match_set_name_x  #70 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #70 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _shown_vertices:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #70 (line in Coconut source)

                return _coconut_tail_call_of(_shown)("leftVertex", [x,])  #70 (line in Coconut source)

        if not _coconut_match_check_0:  #71 (line in Coconut source)
            if _coconut_match_args_len == 2:  #71 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #71 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1]  #71 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_2) == 0) and ((_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list) or _coconut.isinstance(_coconut_match_temp_3, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_3) == 1):  #71 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_3[0]  #71 (line in Coconut source)
                    if not _coconut_match_kwargs:  #71 (line in Coconut source)
                        _coconut_match_check_0 = True  #71 (line in Coconut source)
            if _coconut_match_check_0:  #71 (line in Coconut source)
                y = _coconut_match_set_name_y  #71 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_3, _coconut.str_like_types)):  #71 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _shown_vertices:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #71 (line in Coconut source)

                return _coconut_tail_call_of(_shown)("rightVertex", [y,])  #71 (line in Coconut source)

        if not _coconut_match_check_0:  #72 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("xs" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("ys" in _coconut_match_kwargs)):  #72 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("xs")  #72 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("ys")  #72 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_4  #72 (line in Coconut source)
                _coconut_match_set_name_ys = _coconut_match_temp_5  #72 (line in Coconut source)
                if not _coconut_match_kwargs:  #72 (line in Coconut source)
                    _coconut_match_check_0 = True  #72 (line in Coconut source)
            if _coconut_match_check_0:  #72 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #72 (line in Coconut source)
                ys = _coconut_match_set_name_ys  #72 (line in Coconut source)

                return _coconut_tail_call_of(_shown)("vertices", [xs, ys])  #72 (line in Coconut source)




        if _coconut_match_check_0 is False:  #68 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _shown_vertices:', _coconut_match_args, _coconut_match_kwargs)  #68 (line in Coconut source)




empty: AdjacencyMap[T.Any, T.Any] = AdjacencyMap(_coconut_frozendict(), _coconut_frozendict())  #76 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #76 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #79 (line in Coconut source)

@_coconut_tco  #79 (line in Coconut source)
def leftVertex(x: _coconut_typevar_A_1) -> AdjacencyMap[_coconut_typevar_A_1, T.Any]:  #79 (line in Coconut source)
    """leftVertex :: a -> AdjacencyMap a b"""  #80 (line in Coconut source)
    return _coconut_tail_call_of(vertices)([x,], [])  #81 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(leftVertex)  #79 (line in Coconut source)


_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #84 (line in Coconut source)

@_coconut_tco  #84 (line in Coconut source)
def rightVertex(y: _coconut_typevar_B_1) -> AdjacencyMap[T.Any, _coconut_typevar_B_1]:  #84 (line in Coconut source)
    """rightVertex :: b -> AdjacencyMap a b"""  #85 (line in Coconut source)
    return _coconut_tail_call_of(vertices)([], [y,])  #86 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rightVertex)  #84 (line in Coconut source)


if TYPE_CHECKING:  #89 (line in Coconut source)
    @_coconut_tco  #89 (line in Coconut source)
    def vertex(x: Either[T.Any, T.Any]) -> AdjacencyMap[T.Any, T.Any]:  #89 (line in Coconut source)
        """vertex :: Either a b -> AdjacencyMap a b"""  #89 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #92 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #93 (line in Coconut source)
        if _coconut.isinstance(x, Left):  #92 (line in Coconut source)
            _coconut_case_x_0 = _coconut.fields_of(Left)(x)[0]  #92 (line in Coconut source)
            return leftVertex(_coconut_case_x_0)  #92 (line in Coconut source)
        if _coconut.isinstance(x, Right):  #93 (line in Coconut source)
            y = _coconut.fields_of(Right)(x)[0]  #93 (line in Coconut source)
            return rightVertex(y)  #93 (line in Coconut source)


        raise _coconut.NotImplementedError  #89 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_0(x: Either[T.Any, T.Any]) -> None:  #89 (line in Coconut source)
        if _coconut.isinstance(x, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(x, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #89 (line in Coconut source)
            pass  #89 (line in Coconut source)
        else:  #89 (line in Coconut source)
            _coconut.match_must_be_total(x)  #89 (line in Coconut source)

else:  #89 (line in Coconut source)
    @_coconut_tco  #89 (line in Coconut source)
    @_coconut_match_params('1 x', {"x": 'Either[T.Any, T.Any]', "return": 'AdjacencyMap[T.Any, T.Any]'})  #90 (line in Coconut source)
    def vertex(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #89 (line in Coconut source)
        """vertex :: Either a b -> AdjacencyMap a b"""  #89 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #89 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #89 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #89 (line in Coconut source)
        if not _coconut_match_check_1:  #92 (line in Coconut source)
            if _coconut_match_args_len == 1:  #92 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #92 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, Left):  #92 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, Left, 'Left', 1)  # type: _coconut_matched_fields  #92 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #92 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_7[0]  #92 (line in Coconut source)
                        if not _coconut_match_kwargs:  #92 (line in Coconut source)
                            _coconut_match_check_1 = True  #92 (line in Coconut source)
            if _coconut_match_check_1:  #92 (line in Coconut source)
                x = _coconut_match_set_name_x  #92 (line in Coconut source)

                return _coconut_tail_call_of(leftVertex)(x)  #92 (line in Coconut source)

        if not _coconut_match_check_1:  #93 (line in Coconut source)
            if _coconut_match_args_len == 1:  #93 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #93 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, Right):  #93 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, Right, 'Right', 1)  # type: _coconut_matched_fields  #93 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #93 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_9[0]  #93 (line in Coconut source)
                        if not _coconut_match_kwargs:  #93 (line in Coconut source)
                            _coconut_match_check_1 = True  #93 (line in Coconut source)
            if _coconut_match_check_1:  #93 (line in Coconut source)
                y = _coconut_match_set_name_y  #93 (line in Coconut source)

                return _coconut_tail_call_of(rightVertex)(y)  #93 (line in Coconut source)



        if _coconut_match_check_1 is False:  #89 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def vertex:', _coconut_match_args, _coconut_match_kwargs)  #89 (line in Coconut source)




_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #96 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #96 (line in Coconut source)

@_coconut_tco  #96 (line in Coconut source)
def edge(x: _coconut_typevar_A_2, y: _coconut_typevar_B_2) -> AdjacencyMap[_coconut_typevar_A_2, _coconut_typevar_B_2]:  #96 (line in Coconut source)
    """edge :: a -> b -> AdjacencyMap a b"""  #97 (line in Coconut source)
    return _coconut_tail_call_of(edges)([(x, y),])  #98 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(edge)  #96 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #101 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #101 (line in Coconut source)

@_coconut_tco  #101 (line in Coconut source)
def overlay(x: AdjacencyMap[_coconut_typevar_A_3, _coconut_typevar_B_3], y: AdjacencyMap[_coconut_typevar_A_3, _coconut_typevar_B_3]) -> AdjacencyMap[_coconut_typevar_A_3, _coconut_typevar_B_3]:  #101 (line in Coconut source)
    """overlay :: (Ord a, Ord b) => AdjacencyMap a b -> AdjacencyMap a b -> AdjacencyMap a b"""  #102 (line in Coconut source)
    return _coconut_tail_call_of(overlays)([x, y])  #103 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(overlay)  #101 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #106 (line in Coconut source)
_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #106 (line in Coconut source)

@_coconut_tco  #106 (line in Coconut source)
def connect(x: AdjacencyMap[_coconut_typevar_A_4, _coconut_typevar_B_4], y: AdjacencyMap[_coconut_typevar_A_4, _coconut_typevar_B_4]) -> AdjacencyMap[_coconut_typevar_A_4, _coconut_typevar_B_4]:  #106 (line in Coconut source)
    """
    connect :: (Ord a, Ord b) => AdjacencyMap a b -> AdjacencyMap a b -> AdjacencyMap a b
    -- the overlay of both, with an edge between every two vertices of
    --  different kinds, where one is in x and the other in y
    """  #111 (line in Coconut source)
    return _coconut_tail_call_of(overlays)(  #112 (line in Coconut source)
        [x, y, biclique(x.leftAdjacencyMap, y.rightAdjacencyMap), biclique(y.leftAdjacencyMap, x.rightAdjacencyMap)])  #113 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(connect)  #106 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #117 (line in Coconut source)
_coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #117 (line in Coconut source)

@_coconut_tco  #117 (line in Coconut source)
def vertices(xs: _coconut.typing.Iterable[_coconut_typevar_A_5], ys: _coconut.typing.Iterable[_coconut_typevar_B_5]) -> AdjacencyMap[_coconut_typevar_A_5, _coconut_typevar_B_5]:  #117 (line in Coconut source)
    """vertices :: (Ord a, Ord b) => [a] -> [b] -> AdjacencyMap a b"""  #118 (line in Coconut source)
    return _coconut_tail_call_of(AdjacencyMap)(frozendict.fromkeys(xs, _coconut.frozenset()), frozendict.fromkeys(ys, _coconut.frozenset()))  #119 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vertices)  #117 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #122 (line in Coconut source)
_coconut_typevar_B_6 = _coconut.typing.TypeVar("_coconut_typevar_B_6", infer_variance=True)  #122 (line in Coconut source)

@_coconut_tco  #122 (line in Coconut source)
def edges(pairs: _coconut.typing.Iterable[(_coconut.typing.Tuple[_coconut_typevar_A_6, _coconut_typevar_B_6])]) -> AdjacencyMap[_coconut_typevar_A_6, _coconut_typevar_B_6]:  #122 (line in Coconut source)
    """edges :: (Ord a, Ord b) => [(a, b)] -> AdjacencyMap a b"""  #123 (line in Coconut source)
    items = list(pairs)  #124 (line in Coconut source)
    return _coconut_tail_call_of(AdjacencyMap)(  #125 (line in Coconut source)
        frozendict(_AM._grouped(((x, _coconut.frozenset([y])) for x, y in items))), frozendict(_AM._grouped(((y, _coconut.frozenset([x])) for x, y in items))))  #126 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(edges)  #122 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #130 (line in Coconut source)
_coconut_typevar_B_7 = _coconut.typing.TypeVar("_coconut_typevar_B_7", infer_variance=True)  #130 (line in Coconut source)

@_coconut_tco  #130 (line in Coconut source)
def overlays(graphs: _coconut.typing.Iterable[AdjacencyMap[_coconut_typevar_A_7, _coconut_typevar_B_7]]) -> AdjacencyMap[_coconut_typevar_A_7, _coconut_typevar_B_7]:  #130 (line in Coconut source)
    """overlays :: (Ord a, Ord b) => [AdjacencyMap a b] -> AdjacencyMap a b"""  #131 (line in Coconut source)
    items = list(graphs)  #132 (line in Coconut source)
    return _coconut_tail_call_of(AdjacencyMap)(  #133 (line in Coconut source)
        frozendict(_AM._grouped(flatten((g.leftAdjacencyMap.items() for g in items)))),  #134 (line in Coconut source)
        frozendict(_AM._grouped(flatten((g.rightAdjacencyMap.items() for g in items)))))  #135 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(overlays)  #130 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #139 (line in Coconut source)
_coconut_typevar_B_8 = _coconut.typing.TypeVar("_coconut_typevar_B_8", infer_variance=True)  #139 (line in Coconut source)

def connects(graphs: _coconut.typing.Iterable[AdjacencyMap[_coconut_typevar_A_8, _coconut_typevar_B_8]]) -> AdjacencyMap[_coconut_typevar_A_8, _coconut_typevar_B_8]:  #139 (line in Coconut source)
    """connects :: (Ord a, Ord b) => [AdjacencyMap a b] -> AdjacencyMap a b"""  #140 (line in Coconut source)
    return reduce(connect, graphs, empty)  #141 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(connects)  #139 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #144 (line in Coconut source)
_coconut_typevar_B_9 = _coconut.typing.TypeVar("_coconut_typevar_B_9", infer_variance=True)  #144 (line in Coconut source)

@_coconut_tco  #144 (line in Coconut source)
def swap(g: AdjacencyMap[_coconut_typevar_A_9, _coconut_typevar_B_9]) -> AdjacencyMap[_coconut_typevar_B_9, _coconut_typevar_A_9]:  #144 (line in Coconut source)
    """swap :: AdjacencyMap a b -> AdjacencyMap b a"""  #145 (line in Coconut source)
    return _coconut_tail_call_of(AdjacencyMap)(g.rightAdjacencyMap, g.leftAdjacencyMap)  #146 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(swap)  #144 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #149 (line in Coconut source)
_coconut_typevar_B_10 = _coconut.typing.TypeVar("_coconut_typevar_B_10", infer_variance=True)  #149 (line in Coconut source)

@_coconut_tco  #149 (line in Coconut source)
def toBipartite(g: _AM.AdjacencyMap[Either[_coconut_typevar_A_10, _coconut_typevar_B_10]]) -> AdjacencyMap[_coconut_typevar_A_10, _coconut_typevar_B_10]:  #149 (line in Coconut source)
    """
    toBipartite :: (Ord a, Ord b) => AM.AdjacencyMap (Either a b) -> AdjacencyMap a b
    -- without the edges between two vertices of the same kind
    """  #153 (line in Coconut source)
    sets = _AM.symmetricClosure(g).adjacencyMap  #154 (line in Coconut source)

    @_coconut_tco  #156 (line in Coconut source)
    def side(this: T.Any, other: T.Any) -> frozendict[T.Any, T.FrozenSet[T.Any]]:  #156 (line in Coconut source)
        return _coconut_tail_call_of(frozendict)(  #156 (line in Coconut source)
            {x.x: _coconut.frozenset([*(y.x for y in ys if (isinstance)(y, other))]) for x, ys in sets.items() if (isinstance)(x, this)})  #157 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(side, None, lambda: {"T": lambda: T, "frozendict": lambda: frozendict})  #156 (line in Coconut source)


    return _coconut_tail_call_of(AdjacencyMap)(side(Left, Right), side(Right, Left))  #160 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toBipartite)  #149 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #163 (line in Coconut source)
_coconut_typevar_B_11 = _coconut.typing.TypeVar("_coconut_typevar_B_11", infer_variance=True)  #163 (line in Coconut source)
_coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", infer_variance=True)  #163 (line in Coconut source)

@_coconut_tco  #163 (line in Coconut source)
def toBipartiteWith(func: _coconut.typing.Callable[[_coconut_typevar_A_11], Either[_coconut_typevar_B_11, _coconut_typevar_C_0]], g: _AM.AdjacencyMap[_coconut_typevar_A_11]) -> AdjacencyMap[_coconut_typevar_B_11, _coconut_typevar_C_0]:  #163 (line in Coconut source)
    """toBipartiteWith :: (Ord a, Ord b, Ord c) => (a -> Either b c) -> AM.AdjacencyMap a -> AdjacencyMap b c"""  #164 (line in Coconut source)
    return _coconut_tail_call_of(toBipartite)(_AM.gmap(func, g))  #165 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toBipartiteWith)  #163 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #168 (line in Coconut source)
_coconut_typevar_B_12 = _coconut.typing.TypeVar("_coconut_typevar_B_12", infer_variance=True)  #168 (line in Coconut source)

@_coconut_tco  #168 (line in Coconut source)
def fromBipartite(g: AdjacencyMap[_coconut_typevar_A_12, _coconut_typevar_B_12]) -> _AM.AdjacencyMap[Either[_coconut_typevar_A_12, _coconut_typevar_B_12]]:  #168 (line in Coconut source)
    """fromBipartite :: (Ord a, Ord b) => AdjacencyMap a b -> AM.AdjacencyMap (Either a b)"""  #169 (line in Coconut source)
    return _coconut_tail_call_of(fromBipartiteWith)(Left, Right, g)  #170 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromBipartite)  #168 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #173 (line in Coconut source)
_coconut_typevar_B_13 = _coconut.typing.TypeVar("_coconut_typevar_B_13", infer_variance=True)  #173 (line in Coconut source)
_coconut_typevar_C_1 = _coconut.typing.TypeVar("_coconut_typevar_C_1", infer_variance=True)  #173 (line in Coconut source)

@_coconut_tco  #173 (line in Coconut source)
def fromBipartiteWith(f: _coconut.typing.Callable[[_coconut_typevar_A_13], _coconut_typevar_C_1], g: _coconut.typing.Callable[[_coconut_typevar_B_13], _coconut_typevar_C_1], graph: AdjacencyMap[_coconut_typevar_A_13, _coconut_typevar_B_13]) -> _AM.AdjacencyMap[_coconut_typevar_C_1]:  #173 (line in Coconut source)
    """fromBipartiteWith :: Ord c => (a -> c) -> (b -> c) -> AdjacencyMap a b -> AM.AdjacencyMap c"""  #174 (line in Coconut source)
    return _coconut_tail_call_of(_AM.fromAdjacencySets)(_coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in  #175 (line in Coconut source)
        (lambda: ((f(x), _coconut.frozenset([*map(g, ys)])) for x, ys in graph.leftAdjacencyMap.items()),  #176 (line in Coconut source)
        lambda: ((g(y), _coconut.frozenset([*map(f, xs)])) for y, xs in graph.rightAdjacencyMap.items())))))  #177 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromBipartiteWith)  #173 (line in Coconut source)


def isEmpty(g: AdjacencyMap[T.Any, T.Any]) -> bool:  #181 (line in Coconut source)
    """isEmpty :: AdjacencyMap a b -> Bool"""  #182 (line in Coconut source)
    return not g.leftAdjacencyMap and not g.rightAdjacencyMap  #183 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isEmpty)  #181 (line in Coconut source)


def hasLeftVertex(x: T.Any, g: AdjacencyMap[T.Any, T.Any]) -> bool:  #186 (line in Coconut source)
    """hasLeftVertex :: Ord a => a -> AdjacencyMap a b -> Bool"""  #187 (line in Coconut source)
    return x in g.leftAdjacencyMap  #188 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hasLeftVertex)  #186 (line in Coconut source)


def hasRightVertex(y: T.Any, g: AdjacencyMap[T.Any, T.Any]) -> bool:  #191 (line in Coconut source)
    """hasRightVertex :: Ord b => b -> AdjacencyMap a b -> Bool"""  #192 (line in Coconut source)
    return y in g.rightAdjacencyMap  #193 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hasRightVertex)  #191 (line in Coconut source)


if TYPE_CHECKING:  #196 (line in Coconut source)
    @_coconut_tco  #196 (line in Coconut source)
    def hasVertex(x: Either[T.Any, T.Any], g: AdjacencyMap[T.Any, T.Any]) -> bool:  #196 (line in Coconut source)
        """hasVertex :: (Ord a, Ord b) => Either a b -> AdjacencyMap a b -> Bool"""  #196 (line in Coconut source)

        _coconut_case_fields_2 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #199 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #200 (line in Coconut source)
        if _coconut.isinstance(x, Left):  #199 (line in Coconut source)
            _coconut_case_x_1 = _coconut.fields_of(Left)(x)[0]  #199 (line in Coconut source)
            return hasLeftVertex(_coconut_case_x_1, g)  #199 (line in Coconut source)
        if _coconut.isinstance(x, Right):  #200 (line in Coconut source)
            y = _coconut.fields_of(Right)(x)[0]  #200 (line in Coconut source)
            return hasRightVertex(y, g)  #200 (line in Coconut source)


        raise _coconut.NotImplementedError  #196 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_1(x: Either[T.Any, T.Any], g: AdjacencyMap[T.Any, T.Any]) -> None:  #196 (line in Coconut source)
        if _coconut.isinstance(x, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(x, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #196 (line in Coconut source)
            pass  #196 (line in Coconut source)
        else:  #196 (line in Coconut source)
            _coconut.match_must_be_total(x)  #196 (line in Coconut source)

else:  #196 (line in Coconut source)
    @_coconut_tco  #196 (line in Coconut source)
    @_coconut_match_params('1 x, g', {"x": 'Either[T.Any, T.Any]', "g": 'AdjacencyMap[T.Any, T.Any]', "return": 'bool'})  #197 (line in Coconut source)
    def hasVertex(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #196 (line in Coconut source)
        """hasVertex :: (Ord a, Ord b) => Either a b -> AdjacencyMap a b -> Bool"""  #196 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #196 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #196 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #196 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #196 (line in Coconut source)
        if not _coconut_match_check_2:  #199 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #199 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("g" in _coconut_match_kwargs)):  #199 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0]  #199 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("g")  #199 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, Left):  #199 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_fields(_coconut_match_temp_10, Left, 'Left', 1)  # type: _coconut_matched_fields  #199 (line in Coconut source)
                    _coconut_match_set_name_g = _coconut_match_temp_11  #199 (line in Coconut source)
                    if _coconut_match_temp_12 is not None:  #199 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_12[0]  #199 (line in Coconut source)
                        if not _coconut_match_kwargs:  #199 (line in Coconut source)
                            _coconut_match_check_2 = True  #199 (line in Coconut source)
            if _coconut_match_check_2:  #199 (line in Coconut source)
                x = _coconut_match_set_name_x  #199 (line in Coconut source)
                g = _coconut_match_set_name_g  #199 (line in Coconut source)

                return _coconut_tail_call_of(hasLeftVertex)(x, g)  #199 (line in Coconut source)

        if not _coconut_match_check_2:  #200 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #200 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("g" in _coconut_match_kwargs)):  #200 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[0]  #200 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("g")  #200 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_13, Right):  #200 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_fields(_coconut_match_temp_13, Right, 'Right', 1)  # type: _coconut_matched_fields  #200 (line in Coconut source)
                    _coconut_match_set_name_g = _coconut_match_temp_14  #200 (line in Coconut source)
                    if _coconut_match_temp_15 is not None:  #200 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_15[0]  #200 (line in Coconut source)
                        if not _coconut_match_kwargs:  #200 (line in Coconut source)
                            _coconut_match_check_2 = True  #200 (line in Coconut source)
            if _coconut_match_check_2:  #200 (line in Coconut source)
                y = _coconut_match_set_name_y  #200 (line in Coconut source)
                g = _coconut_match_set_name_g  #200 (line in Coconut source)

                return _coconut_tail_call_of(hasRightVertex)(y, g)  #200 (line in Coconut source)



        if _coconut_match_check_2 is False:  #196 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def hasVertex:', _coconut_match_args, _coconut_match_kwargs)  #196 (line in Coconut source)




def hasEdge(x: T.Any, y: T.Any, g: AdjacencyMap[T.Any, T.Any]) -> bool:  #203 (line in Coconut source)
    """hasEdge :: (Ord a, Ord b) => a -> b -> AdjacencyMap a b -> Bool"""  #204 (line in Coconut source)
    return y in g.leftAdjacencyMap.get(x, _coconut.frozenset())  #205 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hasEdge)  #203 (line in Coconut source)


def leftVertexCount(g: AdjacencyMap[T.Any, T.Any]) -> int:  #208 (line in Coconut source)
    """leftVertexCount :: AdjacencyMap a b -> Int"""  #209 (line in Coconut source)
    return len(g.leftAdjacencyMap)  #210 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(leftVertexCount)  #208 (line in Coconut source)


def rightVertexCount(g: AdjacencyMap[T.Any, T.Any]) -> int:  #213 (line in Coconut source)
    """rightVertexCount :: AdjacencyMap a b -> Int"""  #214 (line in Coconut source)
    return len(g.rightAdjacencyMap)  #215 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rightVertexCount)  #213 (line in Coconut source)


def vertexCount(g: AdjacencyMap[T.Any, T.Any]) -> int:  #218 (line in Coconut source)
    """vertexCount :: AdjacencyMap a b -> Int"""  #219 (line in Coconut source)
    return leftVertexCount(g) + rightVertexCount(g)  #220 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vertexCount)  #218 (line in Coconut source)


def edgeCount(g: AdjacencyMap[T.Any, T.Any]) -> int:  #223 (line in Coconut source)
    """edgeCount :: AdjacencyMap a b -> Int"""  #224 (line in Coconut source)
    return sum(map(len, g.leftAdjacencyMap.values()))  #225 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(edgeCount)  #223 (line in Coconut source)


_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #228 (line in Coconut source)

def leftVertexList(g: AdjacencyMap[_coconut_typevar_A_14, T.Any]) -> T.List[_coconut_typevar_A_14]:  #228 (line in Coconut source)
    """leftVertexList :: AdjacencyMap a b -> [a]"""  #229 (line in Coconut source)
    return sorted(g.leftAdjacencyMap)  # type: ignore  #230 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(leftVertexList)  #228 (line in Coconut source)


_coconut_typevar_B_14 = _coconut.typing.TypeVar("_coconut_typevar_B_14", infer_variance=True)  #233 (line in Coconut source)

def rightVertexList(g: AdjacencyMap[T.Any, _coconut_typevar_B_14]) -> T.List[_coconut_typevar_B_14]:  #233 (line in Coconut source)
    """rightVertexList :: AdjacencyMap a b -> [b]"""  #234 (line in Coconut source)
    return sorted(g.rightAdjacencyMap)  # type: ignore  #235 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rightVertexList)  #233 (line in Coconut source)


_coconut_typevar_A_15 = _coconut.typing.TypeVar("_coconut_typevar_A_15", infer_variance=True)  #238 (line in Coconut source)
_coconut_typevar_B_15 = _coconut.typing.TypeVar("_coconut_typevar_B_15", infer_variance=True)  #238 (line in Coconut source)

def vertexList(g: AdjacencyMap[_coconut_typevar_A_15, _coconut_typevar_B_15]) -> T.List[Either[_coconut_typevar_A_15, _coconut_typevar_B_15]]:  #238 (line in Coconut source)
    """vertexList :: AdjacencyMap a b -> [Either a b]"""  #239 (line in Coconut source)
    return [*map(Left, leftVertexList(g)), *map(Right, rightVertexList(g))]  #240 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vertexList)  #238 (line in Coconut source)


_coconut_typevar_A_16 = _coconut.typing.TypeVar("_coconut_typevar_A_16", infer_variance=True)  #243 (line in Coconut source)
_coconut_typevar_B_16 = _coconut.typing.TypeVar("_coconut_typevar_B_16", infer_variance=True)  #243 (line in Coconut source)

def edgeList(g: AdjacencyMap[_coconut_typevar_A_16, _coconut_typevar_B_16]) -> T.List[(_coconut.typing.Tuple[_coconut_typevar_A_16, _coconut_typevar_B_16])]:  #243 (line in Coconut source)
    """edgeList :: AdjacencyMap a b -> [(a, b)]"""  #244 (line in Coconut source)
    return [(x, y) for x, ys in leftAdjacencyList(g) for y in ys]  #245 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(edgeList)  #243 (line in Coconut source)


_coconut_typevar_A_17 = _coconut.typing.TypeVar("_coconut_typevar_A_17", infer_variance=True)  #248 (line in Coconut source)

def leftVertexSet(g: AdjacencyMap[_coconut_typevar_A_17, T.Any]) -> T.FrozenSet[_coconut_typevar_A_17]:  #248 (line in Coconut source)
    """leftVertexSet :: AdjacencyMap a b -> Set a"""  #249 (line in Coconut source)
    return frozenset(g.leftAdjacencyMap)  #250 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(leftVertexSet)  #248 (line in Coconut source)


_coconut_typevar_B_17 = _coconut.typing.TypeVar("_coconut_typevar_B_17", infer_variance=True)  #253 (line in Coconut source)

def rightVertexSet(g: AdjacencyMap[T.Any, _coconut_typevar_B_17]) -> T.FrozenSet[_coconut_typevar_B_17]:  #253 (line in Coconut source)
    """rightVertexSet :: AdjacencyMap a b -> Set b"""  #254 (line in Coconut source)
    return frozenset(g.rightAdjacencyMap)  #255 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rightVertexSet)  #253 (line in Coconut source)


_coconut_typevar_A_18 = _coconut.typing.TypeVar("_coconut_typevar_A_18", infer_variance=True)  #258 (line in Coconut source)
_coconut_typevar_B_18 = _coconut.typing.TypeVar("_coconut_typevar_B_18", infer_variance=True)  #258 (line in Coconut source)

def vertexSet(g: AdjacencyMap[_coconut_typevar_A_18, _coconut_typevar_B_18]) -> T.FrozenSet[Either[_coconut_typevar_A_18, _coconut_typevar_B_18]]:  #258 (line in Coconut source)
    """vertexSet :: (Ord a, Ord b) => AdjacencyMap a b -> Set (Either a b)"""  #259 (line in Coconut source)
    return frozenset(vertexList(g))  #260 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vertexSet)  #258 (line in Coconut source)


_coconut_typevar_A_19 = _coconut.typing.TypeVar("_coconut_typevar_A_19", infer_variance=True)  #263 (line in Coconut source)
_coconut_typevar_B_19 = _coconut.typing.TypeVar("_coconut_typevar_B_19", infer_variance=True)  #263 (line in Coconut source)

def edgeSet(g: AdjacencyMap[_coconut_typevar_A_19, _coconut_typevar_B_19]) -> T.FrozenSet[(_coconut.typing.Tuple[_coconut_typevar_A_19, _coconut_typevar_B_19])]:  #263 (line in Coconut source)
    """edgeSet :: (Ord a, Ord b) => AdjacencyMap a b -> Set (a, b)"""  #264 (line in Coconut source)
    return frozenset(edgeList(g))  #265 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(edgeSet)  #263 (line in Coconut source)


_coconut_typevar_A_20 = _coconut.typing.TypeVar("_coconut_typevar_A_20", infer_variance=True)  #268 (line in Coconut source)
_coconut_typevar_B_20 = _coconut.typing.TypeVar("_coconut_typevar_B_20", infer_variance=True)  #268 (line in Coconut source)

def leftAdjacencyList(g: AdjacencyMap[_coconut_typevar_A_20, _coconut_typevar_B_20]) -> T.List[(_coconut.typing.Tuple[_coconut_typevar_A_20, T.List[_coconut_typevar_B_20]])]:  #268 (line in Coconut source)
    """leftAdjacencyList :: AdjacencyMap a b -> [(a, [b])]"""  #269 (line in Coconut source)
    return [(x, sorted(g.leftAdjacencyMap[x])) for x in leftVertexList(g)]  # type: ignore  #270 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(leftAdjacencyList)  #268 (line in Coconut source)


_coconut_typevar_A_21 = _coconut.typing.TypeVar("_coconut_typevar_A_21", infer_variance=True)  #273 (line in Coconut source)
_coconut_typevar_B_21 = _coconut.typing.TypeVar("_coconut_typevar_B_21", infer_variance=True)  #273 (line in Coconut source)

@_coconut_tco  #273 (line in Coconut source)
def rightAdjacencyList(g: AdjacencyMap[_coconut_typevar_A_21, _coconut_typevar_B_21]) -> T.List[(_coconut.typing.Tuple[_coconut_typevar_B_21, T.List[_coconut_typevar_A_21]])]:  #273 (line in Coconut source)
    """rightAdjacencyList :: AdjacencyMap a b -> [(b, [a])]"""  #274 (line in Coconut source)
    return _coconut_tail_call_of(leftAdjacencyList)(swap(g))  #275 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rightAdjacencyList)  #273 (line in Coconut source)


_coconut_typevar_A_22 = _coconut.typing.TypeVar("_coconut_typevar_A_22", infer_variance=True)  #278 (line in Coconut source)
_coconut_typevar_B_22 = _coconut.typing.TypeVar("_coconut_typevar_B_22", infer_variance=True)  #278 (line in Coconut source)

def evenList(pairs: _coconut.typing.Iterable[(_coconut.typing.Tuple[_coconut_typevar_A_22, _coconut_typevar_B_22])]) -> T.List[_coconut.typing.Union[_coconut_typevar_A_22, _coconut_typevar_B_22]]:  #278 (line in Coconut source)
    """
    evenList :: [(a, b)] -> List a b
    -- a list of lefts and rights by turns, from pairs of them
    """  #282 (line in Coconut source)
    return list(flatten(pairs))  #283 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(evenList)  #278 (line in Coconut source)


_coconut_typevar_A_23 = _coconut.typing.TypeVar("_coconut_typevar_A_23", infer_variance=True)  #286 (line in Coconut source)
_coconut_typevar_B_23 = _coconut.typing.TypeVar("_coconut_typevar_B_23", infer_variance=True)  #286 (line in Coconut source)

def oddList(x: _coconut_typevar_A_23, pairs: _coconut.typing.Iterable[(_coconut.typing.Tuple[_coconut_typevar_B_23, _coconut_typevar_A_23])]) -> T.List[_coconut.typing.Union[_coconut_typevar_A_23, _coconut_typevar_B_23]]:  #286 (line in Coconut source)
    """oddList :: a -> [(b, a)] -> List a b -- one that starts and ends with a left"""  #287 (line in Coconut source)
    return [x, *evenList(pairs)]  #288 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(oddList)  #286 (line in Coconut source)


@_coconut_tco  #291 (line in Coconut source)
def path(xs: _coconut.typing.Iterable[T.Any]) -> AdjacencyMap[T.Any, T.Any]:  #291 (line in Coconut source)
    """path :: (Ord a, Ord b) => List a b -> AdjacencyMap a b -- through lefts and rights by turns"""  #292 (line in Coconut source)
    items = list(xs)  #293 (line in Coconut source)
    if len(items) == 1:  #294 (line in Coconut source)
        return _coconut_tail_call_of(leftVertex)(items[0])  #295 (line in Coconut source)
    return _coconut_tail_call_of(edges)(_coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (lambda: zip(items[::2], items[1::2]), lambda: zip(items[2::2], items[1::2])))))  #296 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(path)  #291 (line in Coconut source)


_coconut_typevar_A_24 = _coconut.typing.TypeVar("_coconut_typevar_A_24", infer_variance=True)  #299 (line in Coconut source)
_coconut_typevar_B_24 = _coconut.typing.TypeVar("_coconut_typevar_B_24", infer_variance=True)  #299 (line in Coconut source)

@_coconut_tco  #299 (line in Coconut source)
def circuit(pairs: _coconut.typing.Iterable[(_coconut.typing.Tuple[_coconut_typevar_A_24, _coconut_typevar_B_24])]) -> AdjacencyMap[_coconut_typevar_A_24, _coconut_typevar_B_24]:  #299 (line in Coconut source)
    """circuit :: (Ord a, Ord b) => [(a, b)] -> AdjacencyMap a b"""  #300 (line in Coconut source)
    items = list(pairs)  #301 (line in Coconut source)
    return _coconut_tail_call_of(path)(evenList(_coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (_coconut_eager_thunk(lambda: items), lambda: items[:1])))))  #302 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(circuit)  #299 (line in Coconut source)


_coconut_typevar_A_25 = _coconut.typing.TypeVar("_coconut_typevar_A_25", infer_variance=True)  #305 (line in Coconut source)
_coconut_typevar_B_25 = _coconut.typing.TypeVar("_coconut_typevar_B_25", infer_variance=True)  #305 (line in Coconut source)

@_coconut_tco  #305 (line in Coconut source)
def biclique(xs: _coconut.typing.Iterable[_coconut_typevar_A_25], ys: _coconut.typing.Iterable[_coconut_typevar_B_25]) -> AdjacencyMap[_coconut_typevar_A_25, _coconut_typevar_B_25]:  #305 (line in Coconut source)
    """biclique :: (Ord a, Ord b) => [a] -> [b] -> AdjacencyMap a b -- with an edge between each two"""  #306 (line in Coconut source)
    left, right = frozenset(xs), frozenset(ys)  #307 (line in Coconut source)
    return _coconut_tail_call_of(AdjacencyMap)(frozendict.fromkeys(left, right), frozendict.fromkeys(right, left))  #308 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(biclique)  #305 (line in Coconut source)


_coconut_typevar_A_26 = _coconut.typing.TypeVar("_coconut_typevar_A_26", infer_variance=True)  #311 (line in Coconut source)
_coconut_typevar_B_26 = _coconut.typing.TypeVar("_coconut_typevar_B_26", infer_variance=True)  #311 (line in Coconut source)

@_coconut_tco  #311 (line in Coconut source)
def star(x: _coconut_typevar_A_26, ys: _coconut.typing.Iterable[_coconut_typevar_B_26]) -> AdjacencyMap[_coconut_typevar_A_26, _coconut_typevar_B_26]:  #311 (line in Coconut source)
    """star :: (Ord a, Ord b) => a -> [b] -> AdjacencyMap a b"""  #312 (line in Coconut source)
    return _coconut_tail_call_of(biclique)([x,], ys)  #313 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(star)  #311 (line in Coconut source)


_coconut_typevar_A_27 = _coconut.typing.TypeVar("_coconut_typevar_A_27", infer_variance=True)  #316 (line in Coconut source)
_coconut_typevar_B_27 = _coconut.typing.TypeVar("_coconut_typevar_B_27", infer_variance=True)  #316 (line in Coconut source)

@_coconut_tco  #316 (line in Coconut source)
def stars(xs: _coconut.typing.Iterable[(_coconut.typing.Tuple[_coconut_typevar_A_27, _coconut.typing.Iterable[_coconut_typevar_B_27]])]) -> AdjacencyMap[_coconut_typevar_A_27, _coconut_typevar_B_27]:  #316 (line in Coconut source)
    """stars :: (Ord a, Ord b) => [(a, [b])] -> AdjacencyMap a b"""  #317 (line in Coconut source)
    return _coconut_tail_call_of(overlays)(starmap(star, xs))  #318 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stars)  #316 (line in Coconut source)


_coconut_typevar_A_28 = _coconut.typing.TypeVar("_coconut_typevar_A_28", infer_variance=True)  #321 (line in Coconut source)
_coconut_typevar_B_28 = _coconut.typing.TypeVar("_coconut_typevar_B_28", infer_variance=True)  #321 (line in Coconut source)

@_coconut_tco  #321 (line in Coconut source)
def mesh(xs: _coconut.typing.Iterable[_coconut_typevar_A_28], ys: _coconut.typing.Iterable[_coconut_typevar_B_28]) -> AdjacencyMap[(_coconut.typing.Tuple[_coconut_typevar_A_28, _coconut_typevar_B_28]), (_coconut.typing.Tuple[_coconut_typevar_A_28, _coconut_typevar_B_28])]:  #321 (line in Coconut source)
    """mesh :: (Ord a, Ord b) => [a] -> [b] -> AdjacencyMap (a, b) (a, b) -- a grid"""  #322 (line in Coconut source)
    return _coconut_tail_call_of(box)(path(xs), path(ys))  #323 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mesh)  #321 (line in Coconut source)


_coconut_typevar_A_29 = _coconut.typing.TypeVar("_coconut_typevar_A_29", infer_variance=True)  #326 (line in Coconut source)
_coconut_typevar_B_29 = _coconut.typing.TypeVar("_coconut_typevar_B_29", infer_variance=True)  #326 (line in Coconut source)

@_coconut_tco  #326 (line in Coconut source)
def removeLeftVertex(x: _coconut_typevar_A_29, g: AdjacencyMap[_coconut_typevar_A_29, _coconut_typevar_B_29]) -> AdjacencyMap[_coconut_typevar_A_29, _coconut_typevar_B_29]:  #326 (line in Coconut source)
    """removeLeftVertex :: Ord a => a -> AdjacencyMap a b -> AdjacencyMap a b"""  #327 (line in Coconut source)
    return _coconut_tail_call_of(AdjacencyMap)(  #328 (line in Coconut source)
        frozendict({v: ys for v, ys in g.leftAdjacencyMap.items() if v != x}),  #329 (line in Coconut source)
        frozendict({y: xs - _coconut.frozenset([x]) for y, xs in g.rightAdjacencyMap.items()}))  #330 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(removeLeftVertex)  #326 (line in Coconut source)


_coconut_typevar_A_30 = _coconut.typing.TypeVar("_coconut_typevar_A_30", infer_variance=True)  #334 (line in Coconut source)
_coconut_typevar_B_30 = _coconut.typing.TypeVar("_coconut_typevar_B_30", infer_variance=True)  #334 (line in Coconut source)

@_coconut_tco  #334 (line in Coconut source)
def removeRightVertex(y: _coconut_typevar_B_30, g: AdjacencyMap[_coconut_typevar_A_30, _coconut_typevar_B_30]) -> AdjacencyMap[_coconut_typevar_A_30, _coconut_typevar_B_30]:  #334 (line in Coconut source)
    """removeRightVertex :: Ord b => b -> AdjacencyMap a b -> AdjacencyMap a b"""  #335 (line in Coconut source)
    return _coconut_tail_call_of(swap)(removeLeftVertex(y, swap(g)))  #336 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(removeRightVertex)  #334 (line in Coconut source)


_coconut_typevar_A_31 = _coconut.typing.TypeVar("_coconut_typevar_A_31", infer_variance=True)  #339 (line in Coconut source)
_coconut_typevar_B_31 = _coconut.typing.TypeVar("_coconut_typevar_B_31", infer_variance=True)  #339 (line in Coconut source)

@_coconut_tco  #339 (line in Coconut source)
def removeEdge(x: _coconut_typevar_A_31, y: _coconut_typevar_B_31, g: AdjacencyMap[_coconut_typevar_A_31, _coconut_typevar_B_31]) -> AdjacencyMap[_coconut_typevar_A_31, _coconut_typevar_B_31]:  #339 (line in Coconut source)
    """removeEdge :: (Ord a, Ord b) => a -> b -> AdjacencyMap a b -> AdjacencyMap a b"""  #340 (line in Coconut source)
    if hasEdge(x, y, g):  #344 (line in Coconut source)
        return _coconut_tail_call_of(AdjacencyMap)(  #341 (line in Coconut source)
            g.leftAdjacencyMap | {x: g.leftAdjacencyMap[x] - _coconut.frozenset([y])},  #342 (line in Coconut source)
            g.rightAdjacencyMap | {y: g.rightAdjacencyMap[y] - _coconut.frozenset([x])})  #343 (line in Coconut source)
    return g  #344 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(removeEdge)  #339 (line in Coconut source)


_coconut_typevar_A_32 = _coconut.typing.TypeVar("_coconut_typevar_A_32", infer_variance=True)  #347 (line in Coconut source)
_coconut_typevar_B_32 = _coconut.typing.TypeVar("_coconut_typevar_B_32", infer_variance=True)  #347 (line in Coconut source)
_coconut_typevar_C_2 = _coconut.typing.TypeVar("_coconut_typevar_C_2", infer_variance=True)  #347 (line in Coconut source)
_coconut_typevar_D_0 = _coconut.typing.TypeVar("_coconut_typevar_D_0", infer_variance=True)  #347 (line in Coconut source)

@_coconut_tco  #347 (line in Coconut source)
def bimap(f: _coconut.typing.Callable[[_coconut_typevar_A_32], _coconut_typevar_C_2], g: _coconut.typing.Callable[[_coconut_typevar_B_32], _coconut_typevar_D_0], graph: AdjacencyMap[_coconut_typevar_A_32, _coconut_typevar_B_32]) -> AdjacencyMap[_coconut_typevar_C_2, _coconut_typevar_D_0]:  #347 (line in Coconut source)
    """bimap :: (Ord a, Ord b, Ord c, Ord d) => (a -> c) -> (b -> d) -> AdjacencyMap a b -> AdjacencyMap c d"""  #348 (line in Coconut source)
    return _coconut_tail_call_of(AdjacencyMap)(  #349 (line in Coconut source)
        frozendict(_AM._grouped(((f(x), _coconut.frozenset([*map(g, ys)])) for x, ys in graph.leftAdjacencyMap.items()))),  #350 (line in Coconut source)
        frozendict(_AM._grouped(((g(y), _coconut.frozenset([*map(f, xs)])) for y, xs in graph.rightAdjacencyMap.items()))))  #351 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bimap)  #347 (line in Coconut source)


_coconut_typevar_A_33 = _coconut.typing.TypeVar("_coconut_typevar_A_33", infer_variance=True)  #355 (line in Coconut source)
_coconut_typevar_B_33 = _coconut.typing.TypeVar("_coconut_typevar_B_33", infer_variance=True)  #355 (line in Coconut source)

@_coconut_tco  #355 (line in Coconut source)
def box(x: AdjacencyMap[_coconut_typevar_A_33, _coconut_typevar_A_33], y: AdjacencyMap[_coconut_typevar_B_33, _coconut_typevar_B_33]) -> AdjacencyMap[(_coconut.typing.Tuple[_coconut_typevar_A_33, _coconut_typevar_B_33]), (_coconut.typing.Tuple[_coconut_typevar_A_33, _coconut_typevar_B_33])]:  #355 (line in Coconut source)
    """
    box :: (Ord a, Ord b) => AdjacencyMap a a -> AdjacencyMap b b -> AdjacencyMap (a, b) (a, b)
    -- their Cartesian product, where a pair of two of the same kind is on the left
    """  #359 (line in Coconut source)
    return _coconut_tail_call_of(boxWith)((_coconut_comma_op), (_coconut_comma_op), (_coconut_comma_op), (_coconut_comma_op), x, y)  #360 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(box)  #355 (line in Coconut source)


_coconut_typevar_A_34 = _coconut.typing.TypeVar("_coconut_typevar_A_34", infer_variance=True)  #363 (line in Coconut source)
_coconut_typevar_B_34 = _coconut.typing.TypeVar("_coconut_typevar_B_34", infer_variance=True)  #363 (line in Coconut source)
_coconut_typevar_C_3 = _coconut.typing.TypeVar("_coconut_typevar_C_3", infer_variance=True)  #363 (line in Coconut source)
_coconut_typevar_D_1 = _coconut.typing.TypeVar("_coconut_typevar_D_1", infer_variance=True)  #363 (line in Coconut source)
_coconut_typevar_E_0 = _coconut.typing.TypeVar("_coconut_typevar_E_0", infer_variance=True)  #363 (line in Coconut source)
_coconut_typevar_F_0 = _coconut.typing.TypeVar("_coconut_typevar_F_0", infer_variance=True)  #363 (line in Coconut source)

@_coconut_tco  #363 (line in Coconut source)
def boxWith(  #363 (line in Coconut source)
    ac: _coconut.typing.Callable[[_coconut_typevar_A_34, _coconut_typevar_C_3], _coconut_typevar_E_0], bd: _coconut.typing.Callable[[_coconut_typevar_B_34, _coconut_typevar_D_1], _coconut_typevar_E_0], ad: _coconut.typing.Callable[[_coconut_typevar_A_34, _coconut_typevar_D_1], _coconut_typevar_F_0], bc: _coconut.typing.Callable[[_coconut_typevar_B_34, _coconut_typevar_C_3], _coconut_typevar_F_0], x: AdjacencyMap[_coconut_typevar_A_34, _coconut_typevar_B_34], y: AdjacencyMap[_coconut_typevar_C_3, _coconut_typevar_D_1]  #364 (line in Coconut source)
    ) -> AdjacencyMap[_coconut_typevar_E_0, _coconut_typevar_F_0]:  #365 (line in Coconut source)
    """
    boxWith :: (a -> c -> e) -> (b -> d -> e) -> (a -> d -> f) -> (b -> c -> f)
            -> AdjacencyMap a b -> AdjacencyMap c d -> AdjacencyMap e f
    """  #369 (line in Coconut source)

    @_coconut_tco  #371 (line in Coconut source)
    def combine(pair: (_coconut.typing.Tuple[T.Any, T.Any])) -> Either[_coconut_typevar_E_0, _coconut_typevar_F_0]:  #371 (line in Coconut source)
        _coconut_case_match_to_0 = pair  #371 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #372 (line in Coconut source)
        if TYPE_CHECKING:  #372 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #372 (line in Coconut source)
            _coconut_match_set_name_a = _coconut_sentinel  #372 (line in Coconut source)
            _coconut_match_set_name_c = _coconut_sentinel  #372 (line in Coconut source)
            a = _coconut_sentinel  #372 (line in Coconut source)
            c = _coconut_sentinel  #372 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 2):  #372 (line in Coconut source)
            _coconut_match_temp_16 = _coconut_case_match_to_0[0]  #372 (line in Coconut source)
            _coconut_match_temp_17 = _coconut_case_match_to_0[1]  #372 (line in Coconut source)
            if (_coconut.isinstance(_coconut_match_temp_16, Left)) and (_coconut.isinstance(_coconut_match_temp_17, Left)):  #372 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_fields(_coconut_match_temp_16, Left, 'Left', 1)  # type: _coconut_matched_fields  #372 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_fields(_coconut_match_temp_17, Left, 'Left', 1)  # type: _coconut_matched_fields  #372 (line in Coconut source)
                if (_coconut_match_temp_18 is not None) and (_coconut_match_temp_19 is not None):  #372 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_match_temp_18[0]  #372 (line in Coconut source)
                    _coconut_match_set_name_c = _coconut_match_temp_19[0]  #372 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #372 (line in Coconut source)
        if _coconut_case_match_check_0:  #372 (line in Coconut source)
            a = _coconut_match_set_name_a  #372 (line in Coconut source)
            c = _coconut_match_set_name_c  #372 (line in Coconut source)
        if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #372 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (Left(a), Left(c)) = Left(ac(a, c))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #372 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #372 (line in Coconut source)
            return _coconut_tail_call_of(Left)(ac(a, c))  #372 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #373 (line in Coconut source)
            if not TYPE_CHECKING:  #373 (line in Coconut source)
                _coconut_case_fact_0 = _coconut.len(_coconut_case_match_to_0) if (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence)) else -1  #373 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #373 (line in Coconut source)
                if TYPE_CHECKING:  #373 (line in Coconut source)
                    _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #373 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_sentinel  #373 (line in Coconut source)
                    _coconut_match_set_name_d = _coconut_sentinel  #373 (line in Coconut source)
                    a = _coconut_sentinel  #373 (line in Coconut source)
                    d = _coconut_sentinel  #373 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 2):  #373 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_case_match_to_0[0]  #373 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_case_match_to_0[1]  #373 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_temp_20, Left)) and (_coconut.isinstance(_coconut_match_temp_21, Right)):  #373 (line in Coconut source)
                        _coconut_match_temp_22 = _coconut_match_fields(_coconut_match_temp_20, Left, 'Left', 1)  # type: _coconut_matched_fields  #373 (line in Coconut source)
                        _coconut_match_temp_23 = _coconut_match_fields(_coconut_match_temp_21, Right, 'Right', 1)  # type: _coconut_matched_fields  #373 (line in Coconut source)
                        if (_coconut_match_temp_22 is not None) and (_coconut_match_temp_23 is not None):  #373 (line in Coconut source)
                            _coconut_match_set_name_a = _coconut_match_temp_22[0]  #373 (line in Coconut source)
                            _coconut_match_set_name_d = _coconut_match_temp_23[0]  #373 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #373 (line in Coconut source)
                if _coconut_case_match_check_0:  #373 (line in Coconut source)
                    a = _coconut_match_set_name_a  #373 (line in Coconut source)
                    d = _coconut_match_set_name_d  #373 (line in Coconut source)
                if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #373 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (Left(a), Right(d)) = Right(ad(a, d))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #373 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #373 (line in Coconut source)
                return _coconut_tail_call_of(Right)(ad(a, d))  #373 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #374 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #374 (line in Coconut source)
                if TYPE_CHECKING:  #374 (line in Coconut source)
                    _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #374 (line in Coconut source)
                    _coconut_match_set_name_b = _coconut_sentinel  #374 (line in Coconut source)
                    _coconut_match_set_name_c = _coconut_sentinel  #374 (line in Coconut source)
                    b = _coconut_sentinel  #374 (line in Coconut source)
                    c = _coconut_sentinel  #374 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 2):  #374 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_case_match_to_0[0]  #374 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_case_match_to_0[1]  #374 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_temp_24, Right)) and (_coconut.isinstance(_coconut_match_temp_25, Left)):  #374 (line in Coconut source)
                        _coconut_match_temp_26 = _coconut_match_fields(_coconut_match_temp_24, Right, 'Right', 1)  # type: _coconut_matched_fields  #374 (line in Coconut source)
                        _coconut_match_temp_27 = _coconut_match_fields(_coconut_match_temp_25, Left, 'Left', 1)  # type: _coconut_matched_fields  #374 (line in Coconut source)
                        if (_coconut_match_temp_26 is not None) and (_coconut_match_temp_27 is not None):  #374 (line in Coconut source)
                            _coconut_match_set_name_b = _coconut_match_temp_26[0]  #374 (line in Coconut source)
                            _coconut_match_set_name_c = _coconut_match_temp_27[0]  #374 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #374 (line in Coconut source)
                if _coconut_case_match_check_0:  #374 (line in Coconut source)
                    b = _coconut_match_set_name_b  #374 (line in Coconut source)
                    c = _coconut_match_set_name_c  #374 (line in Coconut source)
                if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #374 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (Right(b), Left(c)) = Right(bc(b, c))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #374 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #374 (line in Coconut source)
                return _coconut_tail_call_of(Right)(bc(b, c))  #374 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #375 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #375 (line in Coconut source)
                if TYPE_CHECKING:  #375 (line in Coconut source)
                    _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #375 (line in Coconut source)
                    _coconut_match_set_name_b = _coconut_sentinel  #375 (line in Coconut source)
                    _coconut_match_set_name_d = _coconut_sentinel  #375 (line in Coconut source)
                    b = _coconut_sentinel  #375 (line in Coconut source)
                    d = _coconut_sentinel  #375 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 2):  #375 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_case_match_to_0[0]  #375 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_case_match_to_0[1]  #375 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_temp_28, Right)) and (_coconut.isinstance(_coconut_match_temp_29, Right)):  #375 (line in Coconut source)
                        _coconut_match_temp_30 = _coconut_match_fields(_coconut_match_temp_28, Right, 'Right', 1)  # type: _coconut_matched_fields  #375 (line in Coconut source)
                        _coconut_match_temp_31 = _coconut_match_fields(_coconut_match_temp_29, Right, 'Right', 1)  # type: _coconut_matched_fields  #375 (line in Coconut source)
                        if (_coconut_match_temp_30 is not None) and (_coconut_match_temp_31 is not None):  #375 (line in Coconut source)
                            _coconut_match_set_name_b = _coconut_match_temp_30[0]  #375 (line in Coconut source)
                            _coconut_match_set_name_d = _coconut_match_temp_31[0]  #375 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #375 (line in Coconut source)
                if _coconut_case_match_check_0:  #375 (line in Coconut source)
                    b = _coconut_match_set_name_b  #375 (line in Coconut source)
                    d = _coconut_match_set_name_d  #375 (line in Coconut source)
                if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #375 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (Right(b), Right(d)) = Left(bd(b, d))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #375 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #375 (line in Coconut source)
                return _coconut_tail_call_of(Left)(bd(b, d))  #375 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #371 (line in Coconut source)
            if TYPE_CHECKING:  #371 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #371 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) and _coconut.len(_coconut_case_match_to_0) == 2:  #371 (line in Coconut source)
                    _coconut_exhaustiveness_field_0 = _coconut_case_match_to_0[0]  #371 (line in Coconut source)
                    _coconut_exhaustiveness_field_1 = _coconut_case_match_to_0[1]  #371 (line in Coconut source)
                    if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(Left, 1)[0] or Left) and _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #371 (line in Coconut source)
                        _coconut.match_already_handled()  #371 (line in Coconut source)
                    elif _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #371 (line in Coconut source)
                        _coconut.match_unhandled(_coconut_exhaustiveness_field_0)  #371 (line in Coconut source)
                        if _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #371 (line in Coconut source)
                            _coconut.match_already_handled()  #371 (line in Coconut source)
                        else:  #371 (line in Coconut source)
                            _coconut.match_must_be_total(_coconut_exhaustiveness_field_1)  #371 (line in Coconut source)
                            _coconut.match_unhandled(_coconut_exhaustiveness_field_1)  #371 (line in Coconut source)
                    elif _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #371 (line in Coconut source)
                        _coconut.match_unhandled(_coconut_exhaustiveness_field_0)  #371 (line in Coconut source)
                        if _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #371 (line in Coconut source)
                            _coconut.match_already_handled()  #371 (line in Coconut source)
                        else:  #371 (line in Coconut source)
                            _coconut.match_must_be_total(_coconut_exhaustiveness_field_1)  #371 (line in Coconut source)
                            _coconut.match_unhandled(_coconut_exhaustiveness_field_1)  #371 (line in Coconut source)
                    else:  #371 (line in Coconut source)
                        _coconut.match_must_be_total(_coconut_exhaustiveness_field_0)  #371 (line in Coconut source)
                        _coconut.match_unhandled(_coconut_exhaustiveness_field_0)  #371 (line in Coconut source)
                else:  #371 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut.tuple_leftover(_coconut_case_match_to_0, _coconut_case_match_to_0 if not _coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #371 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_0)  #371 (line in Coconut source)

        raise _coconut_MatchError('def combine(pair: (T.Any; T.Any)) -> Either[E, F] = match pair:', _coconut_case_match_to_0)  #371 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(combine, None, lambda: {"_coconut": lambda: _coconut, "T": lambda: T, "Either": lambda: Either, "_coconut_typevar_E_0": lambda: _coconut_typevar_E_0, "_coconut_typevar_F_0": lambda: _coconut_typevar_F_0})  #371 (line in Coconut source)


    return _coconut_tail_call_of(toBipartiteWith)(combine, _AM.box(fromBipartite(x), fromBipartite(y)))  #377 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(boxWith)  #363 (line in Coconut source)


def consistent(g: AdjacencyMap[T.Any, T.Any]) -> bool:  #380 (line in Coconut source)
    """consistent :: (Ord a, Ord b) => AdjacencyMap a b -> Bool -- whether both maps have the same edges"""  #381 (line in Coconut source)
    return edgeSet(g) == _coconut.frozenset([*((x, y) for y, x in edgeList(swap(g)))])  #382 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(consistent)  #380 (line in Coconut source)


__all__ = [  #385 (line in Coconut source)
    "AdjacencyMap",  #386 (line in Coconut source)
    "empty",  #387 (line in Coconut source)
    "leftVertex",  #388 (line in Coconut source)
    "rightVertex",  #389 (line in Coconut source)
    "vertex",  #390 (line in Coconut source)
    "edge",  #391 (line in Coconut source)
    "overlay",  #392 (line in Coconut source)
    "connect",  #393 (line in Coconut source)
    "vertices",  #394 (line in Coconut source)
    "edges",  #395 (line in Coconut source)
    "overlays",  #396 (line in Coconut source)
    "connects",  #397 (line in Coconut source)
    "swap",  #398 (line in Coconut source)
    "toBipartite",  #399 (line in Coconut source)
    "toBipartiteWith",  #400 (line in Coconut source)
    "fromBipartite",  #401 (line in Coconut source)
    "fromBipartiteWith",  #402 (line in Coconut source)
    "isEmpty",  #403 (line in Coconut source)
    "hasLeftVertex",  #404 (line in Coconut source)
    "hasRightVertex",  #405 (line in Coconut source)
    "hasVertex",  #406 (line in Coconut source)
    "hasEdge",  #407 (line in Coconut source)
    "leftVertexCount",  #408 (line in Coconut source)
    "rightVertexCount",  #409 (line in Coconut source)
    "vertexCount",  #410 (line in Coconut source)
    "edgeCount",  #411 (line in Coconut source)
    "leftVertexList",  #412 (line in Coconut source)
    "rightVertexList",  #413 (line in Coconut source)
    "vertexList",  #414 (line in Coconut source)
    "edgeList",  #415 (line in Coconut source)
    "leftVertexSet",  #416 (line in Coconut source)
    "rightVertexSet",  #417 (line in Coconut source)
    "vertexSet",  #418 (line in Coconut source)
    "edgeSet",  #419 (line in Coconut source)
    "leftAdjacencyList",  #420 (line in Coconut source)
    "rightAdjacencyList",  #421 (line in Coconut source)
    "evenList",  #422 (line in Coconut source)
    "oddList",  #423 (line in Coconut source)
    "path",  #424 (line in Coconut source)
    "circuit",  #425 (line in Coconut source)
    "biclique",  #426 (line in Coconut source)
    "star",  #427 (line in Coconut source)
    "stars",  #428 (line in Coconut source)
    "mesh",  #429 (line in Coconut source)
    "removeLeftVertex",  #430 (line in Coconut source)
    "removeRightVertex",  #431 (line in Coconut source)
    "removeEdge",  #432 (line in Coconut source)
    "bimap",  #433 (line in Coconut source)
    "box",  #434 (line in Coconut source)
    "boxWith",  #435 (line in Coconut source)
    "consistent"]  #436 (line in Coconut source)
