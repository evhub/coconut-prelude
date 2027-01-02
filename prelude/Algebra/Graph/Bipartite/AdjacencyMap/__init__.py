#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x4060254b

# Compiled with Coconut version 3.4.0-post_dev144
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
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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
            # (pickling what the header defines needs the name that other processes can import it by)
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-4])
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



if TYPE_CHECKING:  #15 (line in Coconut source)
    import typing as T  #15 (line in Coconut source)
else:  #15 (line in Coconut source)
    try:  #15 (line in Coconut source)
        T = _coconut.typing  #15 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #15 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #15 (line in Coconut source)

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
            leftAdjacencyMap: 'frozendict[_coconut_typevar_A_0, T.FrozenSet[_coconut_typevar_B_0]]',  #28 (line in Coconut source)
            rightAdjacencyMap: 'frozendict[_coconut_typevar_B_0, T.FrozenSet[_coconut_typevar_A_0]]'):  #29 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #27 (line in Coconut source)
        @_coconut.property  #27 (line in Coconut source)
        def leftAdjacencyMap(self) -> 'frozendict[_coconut_typevar_A_0, T.FrozenSet[_coconut_typevar_B_0]]':  #27 (line in Coconut source)
            raise _coconut.NotImplementedError()  #27 (line in Coconut source)
        @_coconut.property  #27 (line in Coconut source)
        def rightAdjacencyMap(self) -> 'frozendict[_coconut_typevar_B_0, T.FrozenSet[_coconut_typevar_A_0]]':  #27 (line in Coconut source)
            raise _coconut.NotImplementedError()  #27 (line in Coconut source)
else:  #27 (line in Coconut source)
    class _coconut_data_fields_AdjacencyMap(_coconut.NamedTuple("AdjacencyMap", [("leftAdjacencyMap", 'frozendict[_coconut_typevar_A_0, T.FrozenSet[_coconut_typevar_B_0]]'), ("rightAdjacencyMap", 'frozendict[_coconut_typevar_B_0, T.FrozenSet[_coconut_typevar_A_0]]')]), _coconut.typing.Generic[_coconut_typevar_A_0, _coconut_typevar_B_0]):  #27 (line in Coconut source)
        __slots__ = ()  #27 (line in Coconut source)
@ordered  #26 (line in Coconut source)
class AdjacencyMap(_coconut_data_fields_AdjacencyMap[_coconut_typevar_A_0, _coconut_typevar_B_0],  #27 (line in Coconut source)
    Algebraic, _coconut.typing.Generic[_coconut_typevar_A_0, _coconut_typevar_B_0]):  #30 (line in Coconut source)
    """
    data AdjacencyMap a b = BAM {leftAdjacencyMap :: Map a (Set b), rightAdjacencyMap :: Map b (Set a)}
    """  #33 (line in Coconut source)
    __slots__ = ()  #27 (line in Coconut source)
    _coconut_is_data = True  #27 (line in Coconut source)
    __match_args__ = ('leftAdjacencyMap', 'rightAdjacencyMap')  #27 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #27 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #27 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #27 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #27 (line in Coconut source)
    def __eq__(self, other):  #27 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #27 (line in Coconut source)
    def __hash__(self):  #27 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #27 (line in Coconut source)
    if not TYPE_CHECKING:  #27 (line in Coconut source)
        leftAdjacencyMap: frozendict[_coconut_typevar_A_0, T.FrozenSet[_coconut_typevar_B_0]]  #27 (line in Coconut source)
        rightAdjacencyMap: frozendict[_coconut_typevar_B_0, T.FrozenSet[_coconut_typevar_A_0]]  #27 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #27 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #27 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #27 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #27 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #27 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #27 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (leftAdjacencyMap, rightAdjacencyMap,) = _coconut.data_field_getters(2)  #27 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #27 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #27 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #27 (line in Coconut source)
        __iter_getitem__ = None  #27 (line in Coconut source)

    @_coconut_tco  #34 (line in Coconut source)
    def __overlay__(self, other: T.Any) -> T.Any:  #34 (line in Coconut source)
        return _coconut_tail_call_of(overlay)(self, other)  #34 (line in Coconut source)


    @_coconut_tco  #36 (line in Coconut source)
    def __connect__(self, other: T.Any) -> T.Any:  #36 (line in Coconut source)
        return _coconut_tail_call_of(connect)(self, other)  #36 (line in Coconut source)


    @staticmethod  #38 (line in Coconut source)
    @_coconut_tco  #39 (line in Coconut source)
    def __vertex__(x: Either[T.Any, T.Any]) -> T.Any:  #39 (line in Coconut source)
        return _coconut_tail_call_of(vertex)(x)  #39 (line in Coconut source)


    @staticmethod  #41 (line in Coconut source)
    def __mempty__() -> T.Any:  #42 (line in Coconut source)
        return empty  #42 (line in Coconut source)


    @classmethod  #44 (line in Coconut source)
    @_coconut_tco  #45 (line in Coconut source)
    def __literal__(cls, x: T.Any) -> T.Any:  #45 (line in Coconut source)
        """A number is a vertex on the right, so swap(1) * 2 is an edge from 1 to 2."""  #46 (line in Coconut source)
        return _coconut_tail_call_of(rightVertex)(x)  #47 (line in Coconut source)


    @_coconut_tco  #49 (line in Coconut source)
    def __toAdjacencyMap__(self) -> T.Any:  #49 (line in Coconut source)
        return _coconut_tail_call_of(fromBipartite)(self)  #49 (line in Coconut source)


    def __orderKey__(self) -> T.Any:  #51 (line in Coconut source)
        return (vertexCount(self), vertexList(self), edgeCount(self), edgeList(self))  #52 (line in Coconut source)


    @_coconut_tco  #55 (line in Coconut source)
    def __showsPrec__(self, d: int) -> (_coconut.typing.Callable[[str], str]):  #55 (line in Coconut source)
        xs, ys, es = leftVertexList(self), rightVertexList(self), edgeList(self)  #56 (line in Coconut source)
        if not xs and not ys:  #57 (line in Coconut source)
            return lambda s: "empty" + s  #58 (line in Coconut source)
        shown_edges = _shown("edge", es[0]) if len(es) == 1 else _shown("edges", (es,))  #59 (line in Coconut source)
        alone = (  #60 (line in Coconut source)
            [x for x in xs if not self.leftAdjacencyMap[x]],  #61 (line in Coconut source)
            [y for y in ys if not self.rightAdjacencyMap[y]])  #62 (line in Coconut source)
        if not es:  #64 (line in Coconut source)
            return _coconut_tail_call_of(showParen)(d > 10, lambda s: _shown_vertices(xs, ys) + s)  #65 (line in Coconut source)
        if not any(alone):  #66 (line in Coconut source)
            return _coconut_tail_call_of(showParen)(d > 10, lambda s: shown_edges + s)  #67 (line in Coconut source)
        return _coconut_tail_call_of(showParen)(  #68 (line in Coconut source)
            d > 10, lambda s: f"overlay ({_shown_vertices(*alone)}) ({shown_edges})" + s)  #69 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('leftAdjacencyMap', 'rightAdjacencyMap'))  #68 (line in Coconut source)

def _shown(name: str, args: _coconut.typing.Sequence[T.Any]) -> str:  #73 (line in Coconut source)
    return name + "".join(  #73 (line in Coconut source)
        [" " + showsPrec(11, x)("") for x in args])  #74 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shown)  #73 (line in Coconut source)


if TYPE_CHECKING:  #78 (line in Coconut source)
    @_coconut_tco  #78 (line in Coconut source)
    def _shown_vertices(xs: _coconut.typing.Sequence[T.Any], ys: _coconut.typing.Sequence[T.Any]) -> str:  #78 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((xs,)))  #80 (line in Coconut source)
        _coconut_case_item_0 = xs  #80 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((ys,)))  #80 (line in Coconut source)
        _coconut_case_item_1 = ys  #80 (line in Coconut source)
        if _coconut.bool():  #80 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_0, (_coconut.str, _coconut.bytes))  #80 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_0) == 1  #80 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_1, (_coconut.str, _coconut.bytes))  #80 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_1) == 0  #80 (line in Coconut source)
            x = _coconut_case_item_0[0]  # pyright: ignore[reportGeneralTypeIssues]  #80 (line in Coconut source)
            return _shown("leftVertex", [x,])  #80 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((xs,)))  #81 (line in Coconut source)
        _coconut_case_item_2 = xs  #81 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((ys,)))  #81 (line in Coconut source)
        _coconut_case_item_3 = ys  #81 (line in Coconut source)
        if _coconut.bool():  #81 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_2, (_coconut.str, _coconut.bytes))  #81 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_2) == 0  #81 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_3, (_coconut.str, _coconut.bytes))  #81 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_3) == 1  #81 (line in Coconut source)
            y = _coconut_case_item_3[0]  # pyright: ignore[reportGeneralTypeIssues]  #81 (line in Coconut source)
            return _shown("rightVertex", [y,])  #81 (line in Coconut source)
        return _shown("vertices", [xs, ys])  #82 (line in Coconut source)


#: empty :: AdjacencyMap a b
else:  #78 (line in Coconut source)
    @_coconut_tco  #78 (line in Coconut source)
    @_coconut_match_params('0 xs, ys', {"xs": '_coconut.typing.Sequence[T.Any]', "ys": '_coconut.typing.Sequence[T.Any]', "return": 'str'})  #78 (line in Coconut source)
    def _shown_vertices(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #78 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #78 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #78 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #78 (line in Coconut source)
        if not _coconut_match_check_0:  #80 (line in Coconut source)
            if not TYPE_CHECKING:  #80 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.len(_coconut_match_args[0]) if (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list) or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[0], "ndim", 1) != 0)) else -1) if _coconut_match_args_len == 2 else -1  #80 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 1:  #80 (line in Coconut source)
                if _coconut_match_args_len == 2:  #80 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #80 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[1]  #80 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 1) and ((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_1) == 0):  #80 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_0[0]  #80 (line in Coconut source)
                        if not _coconut_match_kwargs:  #80 (line in Coconut source)
                            _coconut_match_check_0 = True  #80 (line in Coconut source)
                if _coconut_match_check_0:  #80 (line in Coconut source)
                    x = _coconut_match_set_name_x  #80 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #80 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([x], [])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #80 (line in Coconut source)

                    return _coconut_tail_call_of(_shown)("leftVertex", [x,])  #80 (line in Coconut source)

        if not _coconut_match_check_0:  #81 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 0:  #81 (line in Coconut source)
                if _coconut_match_args_len == 2:  #81 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0]  #81 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[1]  #81 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_2, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_2) == 0) and ((_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list) or _coconut.isinstance(_coconut_match_temp_3, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_3, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_3) == 1):  #81 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_3[0]  #81 (line in Coconut source)
                        if not _coconut_match_kwargs:  #81 (line in Coconut source)
                            _coconut_match_check_0 = True  #81 (line in Coconut source)
                if _coconut_match_check_0:  #81 (line in Coconut source)
                    y = _coconut_match_set_name_y  #81 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_3, _coconut.str_like_types)):  #81 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([], [y])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #81 (line in Coconut source)

                    return _coconut_tail_call_of(_shown)("rightVertex", [y,])  #81 (line in Coconut source)

        if not _coconut_match_check_0:  #82 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("xs" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("ys" in _coconut_match_kwargs)):  #82 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("xs")  #82 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("ys")  #82 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_4  #82 (line in Coconut source)
                _coconut_match_set_name_ys = _coconut_match_temp_5  #82 (line in Coconut source)
                if not _coconut_match_kwargs:  #82 (line in Coconut source)
                    _coconut_match_check_0 = True  #82 (line in Coconut source)
            if _coconut_match_check_0:  #82 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #82 (line in Coconut source)
                ys = _coconut_match_set_name_ys  #82 (line in Coconut source)

                return _coconut_tail_call_of(_shown)("vertices", [xs, ys])  #82 (line in Coconut source)




        if _coconut_match_check_0 is False:  #78 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _shown_vertices', _coconut_match_args, _coconut_match_kwargs)  #78 (line in Coconut source)




empty: AdjacencyMap[T.Any, T.Any] = AdjacencyMap(_coconut_frozendict(), _coconut_frozendict())  #86 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #86 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #89 (line in Coconut source)

@_coconut_tco  #90 (line in Coconut source)
def leftVertex(x: _coconut_typevar_A_1) -> AdjacencyMap[_coconut_typevar_A_1, T.Any]:  #89 (line in Coconut source)
    """leftVertex :: a -> AdjacencyMap a b"""  #90 (line in Coconut source)
    return _coconut_tail_call_of(vertices)([x,], [])  #91 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(leftVertex)  #89 (line in Coconut source)


_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #94 (line in Coconut source)

@_coconut_tco  #95 (line in Coconut source)
def rightVertex(y: _coconut_typevar_B_1) -> AdjacencyMap[T.Any, _coconut_typevar_B_1]:  #94 (line in Coconut source)
    """rightVertex :: b -> AdjacencyMap a b"""  #95 (line in Coconut source)
    return _coconut_tail_call_of(vertices)([], [y,])  #96 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rightVertex)  #94 (line in Coconut source)


if TYPE_CHECKING:  #99 (line in Coconut source)
    @_coconut_tco  #99 (line in Coconut source)
    def vertex(x: Either[T.Any, T.Any]) -> AdjacencyMap[T.Any, T.Any]:  #99 (line in Coconut source)
        """vertex :: Either a b -> AdjacencyMap a b"""  #99 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #99 (line in Coconut source)
            if _coconut.isinstance(x, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(x, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #99 (line in Coconut source)
                pass  #99 (line in Coconut source)
            else:  #99 (line in Coconut source)
                _coconut.match_must_be_total(x)  #99 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #102 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #103 (line in Coconut source)
        if _coconut.isinstance(x, Left):  #102 (line in Coconut source)
            _coconut_case_x_0 = _coconut.data_fields_tuple(_coconut.fields_of(Left)(x))[0]  #102 (line in Coconut source)
            return leftVertex(_coconut_case_x_0)  #102 (line in Coconut source)
        if _coconut.isinstance(x, Right):  #103 (line in Coconut source)
            y = _coconut.data_fields_tuple(_coconut.fields_of(Right)(x))[0]  #103 (line in Coconut source)
            return rightVertex(y)  #103 (line in Coconut source)


        raise _coconut.NotImplementedError  #99 (line in Coconut source)
else:  #99 (line in Coconut source)
    @_coconut_tco  #99 (line in Coconut source)
    @_coconut_match_params('1 x', {"x": 'Either[T.Any, T.Any]', "return": 'AdjacencyMap[T.Any, T.Any]'})  #99 (line in Coconut source)
    def vertex(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #99 (line in Coconut source)
        """vertex :: Either a b -> AdjacencyMap a b"""  #99 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #99 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #99 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #99 (line in Coconut source)
        if not _coconut_match_check_1:  #102 (line in Coconut source)
            if _coconut_match_args_len == 1:  #102 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #102 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #102 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, Left, 'Left', 1)  # type: _coconut_matched_fields  #102 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #102 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_7[0]  #102 (line in Coconut source)
                        if not _coconut_match_kwargs:  #102 (line in Coconut source)
                            _coconut_match_check_1 = True  #102 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_7 is None:  #102 (line in Coconut source)
                        _coconut_match_check_1 = None  #102 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_6, Left, 'Left', 1, ())  #102 (line in Coconut source)
            if _coconut_match_check_1:  #102 (line in Coconut source)
                x = _coconut_match_set_name_x  #102 (line in Coconut source)

                return _coconut_tail_call_of(leftVertex)(x)  #102 (line in Coconut source)

        if not _coconut_match_check_1:  #103 (line in Coconut source)
            if _coconut_match_args_len == 1:  #103 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #103 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #103 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, Right, 'Right', 1)  # type: _coconut_matched_fields  #103 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #103 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_9[0]  #103 (line in Coconut source)
                        if not _coconut_match_kwargs:  #103 (line in Coconut source)
                            _coconut_match_check_1 = True  #103 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_9 is None:  #103 (line in Coconut source)
                        _coconut_match_check_1 = None  #103 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_8, Right, 'Right', 1, ())  #103 (line in Coconut source)
            if _coconut_match_check_1:  #103 (line in Coconut source)
                y = _coconut_match_set_name_y  #103 (line in Coconut source)

                return _coconut_tail_call_of(rightVertex)(y)  #103 (line in Coconut source)



        if not _coconut_match_check_1:  #99 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def vertex', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_0)  #99 (line in Coconut source)




_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #106 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #106 (line in Coconut source)

@_coconut_tco  #107 (line in Coconut source)
def edge(x: _coconut_typevar_A_2, y: _coconut_typevar_B_2) -> AdjacencyMap[_coconut_typevar_A_2, _coconut_typevar_B_2]:  #106 (line in Coconut source)
    """edge :: a -> b -> AdjacencyMap a b"""  #107 (line in Coconut source)
    return _coconut_tail_call_of(edges)([(x, y),])  #108 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(edge)  #106 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #111 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #111 (line in Coconut source)

@_coconut_tco  #112 (line in Coconut source)
def overlay(x: AdjacencyMap[_coconut_typevar_A_3, _coconut_typevar_B_3], y: AdjacencyMap[_coconut_typevar_A_3, _coconut_typevar_B_3]) -> AdjacencyMap[_coconut_typevar_A_3, _coconut_typevar_B_3]:  #111 (line in Coconut source)
    """overlay :: (Ord a, Ord b) => AdjacencyMap a b -> AdjacencyMap a b -> AdjacencyMap a b"""  #112 (line in Coconut source)
    return _coconut_tail_call_of(overlays)([x, y])  #113 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(overlay)  #111 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #116 (line in Coconut source)
_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #116 (line in Coconut source)

@_coconut_tco  #121 (line in Coconut source)
def connect(x: AdjacencyMap[_coconut_typevar_A_4, _coconut_typevar_B_4], y: AdjacencyMap[_coconut_typevar_A_4, _coconut_typevar_B_4]) -> AdjacencyMap[_coconut_typevar_A_4, _coconut_typevar_B_4]:  #116 (line in Coconut source)
    """
    connect :: (Ord a, Ord b) => AdjacencyMap a b -> AdjacencyMap a b -> AdjacencyMap a b
    -- the overlay of both, with an edge between every two vertices of
    --  different kinds, where one is in x and the other in y
    """  #121 (line in Coconut source)
    return _coconut_tail_call_of(overlays)([  #122 (line in Coconut source)
        x,  #123 (line in Coconut source)
        y,  #124 (line in Coconut source)
        biclique(x.leftAdjacencyMap, y.rightAdjacencyMap),  #125 (line in Coconut source)
        biclique(y.leftAdjacencyMap, x.rightAdjacencyMap)])  #126 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(connect)  #116 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #130 (line in Coconut source)
_coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #130 (line in Coconut source)

@_coconut_tco  #131 (line in Coconut source)
def vertices(xs: _coconut.typing.Iterable[_coconut_typevar_A_5], ys: _coconut.typing.Iterable[_coconut_typevar_B_5]) -> AdjacencyMap[_coconut_typevar_A_5, _coconut_typevar_B_5]:  #130 (line in Coconut source)
    """vertices :: (Ord a, Ord b) => [a] -> [b] -> AdjacencyMap a b"""  #131 (line in Coconut source)
    return _coconut_tail_call_of(AdjacencyMap)(frozendict.fromkeys(xs, _coconut.frozenset()), frozendict.fromkeys(ys, _coconut.frozenset()))  #132 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vertices)  #130 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #135 (line in Coconut source)
_coconut_typevar_B_6 = _coconut.typing.TypeVar("_coconut_typevar_B_6", infer_variance=True)  #135 (line in Coconut source)

@_coconut_tco  #136 (line in Coconut source)
def edges(pairs: _coconut.typing.Iterable[(_coconut.typing.Tuple[_coconut_typevar_A_6, _coconut_typevar_B_6])]) -> AdjacencyMap[_coconut_typevar_A_6, _coconut_typevar_B_6]:  #135 (line in Coconut source)
    """edges :: (Ord a, Ord b) => [(a, b)] -> AdjacencyMap a b"""  #136 (line in Coconut source)
    items = list(pairs)  #137 (line in Coconut source)
    return _coconut_tail_call_of(AdjacencyMap)(  #138 (line in Coconut source)
        frozendict(_AM._grouped(((x, _coconut.frozenset([y])) for x, y in items))),  #139 (line in Coconut source)
        frozendict(_AM._grouped(((y, _coconut.frozenset([x])) for x, y in items))))  #140 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(edges)  #135 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #144 (line in Coconut source)
_coconut_typevar_B_7 = _coconut.typing.TypeVar("_coconut_typevar_B_7", infer_variance=True)  #144 (line in Coconut source)

@_coconut_tco  #145 (line in Coconut source)
def overlays(graphs: _coconut.typing.Iterable[AdjacencyMap[_coconut_typevar_A_7, _coconut_typevar_B_7]]) -> AdjacencyMap[_coconut_typevar_A_7, _coconut_typevar_B_7]:  #144 (line in Coconut source)
    """overlays :: (Ord a, Ord b) => [AdjacencyMap a b] -> AdjacencyMap a b"""  #145 (line in Coconut source)
    items = list(graphs)  #146 (line in Coconut source)
    return _coconut_tail_call_of(AdjacencyMap)(  #147 (line in Coconut source)
        frozendict(_AM._grouped(flatten((g.leftAdjacencyMap.items() for g in items)))),  #148 (line in Coconut source)
        frozendict(_AM._grouped(flatten((g.rightAdjacencyMap.items() for g in items)))))  #149 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(overlays)  #144 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #153 (line in Coconut source)
_coconut_typevar_B_8 = _coconut.typing.TypeVar("_coconut_typevar_B_8", infer_variance=True)  #153 (line in Coconut source)

def connects(graphs: _coconut.typing.Iterable[AdjacencyMap[_coconut_typevar_A_8, _coconut_typevar_B_8]]) -> AdjacencyMap[_coconut_typevar_A_8, _coconut_typevar_B_8]:  #153 (line in Coconut source)
    """connects :: (Ord a, Ord b) => [AdjacencyMap a b] -> AdjacencyMap a b"""  #154 (line in Coconut source)
    return reduce(connect, graphs, empty)  #155 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(connects)  #153 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #158 (line in Coconut source)
_coconut_typevar_B_9 = _coconut.typing.TypeVar("_coconut_typevar_B_9", infer_variance=True)  #158 (line in Coconut source)

@_coconut_tco  #159 (line in Coconut source)
def swap(g: AdjacencyMap[_coconut_typevar_A_9, _coconut_typevar_B_9]) -> AdjacencyMap[_coconut_typevar_B_9, _coconut_typevar_A_9]:  #158 (line in Coconut source)
    """swap :: AdjacencyMap a b -> AdjacencyMap b a"""  #159 (line in Coconut source)
    return _coconut_tail_call_of(AdjacencyMap)(g.rightAdjacencyMap, g.leftAdjacencyMap)  #160 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(swap)  #158 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #163 (line in Coconut source)
_coconut_typevar_B_10 = _coconut.typing.TypeVar("_coconut_typevar_B_10", infer_variance=True)  #163 (line in Coconut source)

@_coconut_tco  #167 (line in Coconut source)
def toBipartite(g: _AM.AdjacencyMap[Either[_coconut_typevar_A_10, _coconut_typevar_B_10]]) -> AdjacencyMap[_coconut_typevar_A_10, _coconut_typevar_B_10]:  #163 (line in Coconut source)
    """
    toBipartite :: (Ord a, Ord b) => AM.AdjacencyMap (Either a b) -> AdjacencyMap a b
    -- without the edges between two vertices of the same kind
    """  #167 (line in Coconut source)
    sets = _AM.symmetricClosure(g).adjacencyMap  #168 (line in Coconut source)

    @_coconut_tco  #170 (line in Coconut source)
    def side(  #170 (line in Coconut source)
        this: T.Any,  #171 (line in Coconut source)
        other: T.Any  #172 (line in Coconut source)
        ) -> frozendict[T.Any, T.FrozenSet[T.Any]]:  #173 (line in Coconut source)
        return _coconut_tail_call_of(frozendict)(  #173 (line in Coconut source)
            {x.x: _coconut.frozenset([*(y.x for y in ys if (isinstance)(y, other))])  #174 (line in Coconut source)
            for x, ys in sets.items()  #175 (line in Coconut source)
            if (isinstance)(x, this)})  #176 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(side, None, lambda: {"T": lambda: T,  #170 (line in Coconut source)
        "frozendict": lambda: frozendict})  #173 (line in Coconut source)


    return _coconut_tail_call_of(AdjacencyMap)(side(Left, Right), side(Right, Left))  #179 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toBipartite)  #163 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #182 (line in Coconut source)
_coconut_typevar_B_11 = _coconut.typing.TypeVar("_coconut_typevar_B_11", infer_variance=True)  #182 (line in Coconut source)
_coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", infer_variance=True)  #182 (line in Coconut source)

@_coconut_tco  #186 (line in Coconut source)
def toBipartiteWith(  #182 (line in Coconut source)
    func: _coconut.typing.Callable[[_coconut_typevar_A_11], Either[_coconut_typevar_B_11, _coconut_typevar_C_0]],  #183 (line in Coconut source)
    g: _AM.AdjacencyMap[_coconut_typevar_A_11]  #184 (line in Coconut source)
    ) -> AdjacencyMap[_coconut_typevar_B_11, _coconut_typevar_C_0]:  #185 (line in Coconut source)
    """toBipartiteWith :: (Ord a, Ord b, Ord c) => (a -> Either b c) -> AM.AdjacencyMap a -> AdjacencyMap b c"""  #186 (line in Coconut source)
    return _coconut_tail_call_of(toBipartite)(_AM.gmap(func, g))  #187 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toBipartiteWith)  #182 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #190 (line in Coconut source)
_coconut_typevar_B_12 = _coconut.typing.TypeVar("_coconut_typevar_B_12", infer_variance=True)  #190 (line in Coconut source)

@_coconut_tco  #191 (line in Coconut source)
def fromBipartite(g: AdjacencyMap[_coconut_typevar_A_12, _coconut_typevar_B_12]) -> _AM.AdjacencyMap[Either[_coconut_typevar_A_12, _coconut_typevar_B_12]]:  #190 (line in Coconut source)
    """fromBipartite :: (Ord a, Ord b) => AdjacencyMap a b -> AM.AdjacencyMap (Either a b)"""  #191 (line in Coconut source)
    return _coconut_tail_call_of(fromBipartiteWith)(Left, Right, g)  #192 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromBipartite)  #190 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #195 (line in Coconut source)
_coconut_typevar_B_13 = _coconut.typing.TypeVar("_coconut_typevar_B_13", infer_variance=True)  #195 (line in Coconut source)
_coconut_typevar_C_1 = _coconut.typing.TypeVar("_coconut_typevar_C_1", infer_variance=True)  #195 (line in Coconut source)

@_coconut_tco  #200 (line in Coconut source)
def fromBipartiteWith(  #195 (line in Coconut source)
    f: _coconut.typing.Callable[[_coconut_typevar_A_13], _coconut_typevar_C_1],  #196 (line in Coconut source)
    g: _coconut.typing.Callable[[_coconut_typevar_B_13], _coconut_typevar_C_1],  #197 (line in Coconut source)
    graph: AdjacencyMap[_coconut_typevar_A_13, _coconut_typevar_B_13]  #198 (line in Coconut source)
    ) -> _AM.AdjacencyMap[_coconut_typevar_C_1]:  #199 (line in Coconut source)
    """fromBipartiteWith :: Ord c => (a -> c) -> (b -> c) -> AdjacencyMap a b -> AM.AdjacencyMap c"""  #200 (line in Coconut source)
    return _coconut_tail_call_of(_AM.fromAdjacencySets)(_coconut_chain(_coconut_lazy_list(_coconut_func() for _coconut_func in  #201 (line in Coconut source)
        (lambda: ((f(x), _coconut.frozenset([*map(g, ys)])) for x, ys in graph.leftAdjacencyMap.items()),  #202 (line in Coconut source)
        lambda: ((g(y), _coconut.frozenset([*map(f, xs)])) for y, xs in graph.rightAdjacencyMap.items())))))  #203 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromBipartiteWith)  #195 (line in Coconut source)


def isEmpty(g: AdjacencyMap[T.Any, T.Any]) -> bool:  #207 (line in Coconut source)
    """isEmpty :: AdjacencyMap a b -> Bool"""  #208 (line in Coconut source)
    return not g.leftAdjacencyMap and not g.rightAdjacencyMap  #209 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isEmpty)  #207 (line in Coconut source)


def hasLeftVertex(x: T.Any, g: AdjacencyMap[T.Any, T.Any]) -> bool:  #212 (line in Coconut source)
    """hasLeftVertex :: Ord a => a -> AdjacencyMap a b -> Bool"""  #213 (line in Coconut source)
    return x in g.leftAdjacencyMap  #214 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hasLeftVertex)  #212 (line in Coconut source)


def hasRightVertex(y: T.Any, g: AdjacencyMap[T.Any, T.Any]) -> bool:  #217 (line in Coconut source)
    """hasRightVertex :: Ord b => b -> AdjacencyMap a b -> Bool"""  #218 (line in Coconut source)
    return y in g.rightAdjacencyMap  #219 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hasRightVertex)  #217 (line in Coconut source)


if TYPE_CHECKING:  #222 (line in Coconut source)
    @_coconut_tco  #222 (line in Coconut source)
    def hasVertex(x: Either[T.Any, T.Any], g: AdjacencyMap[T.Any, T.Any]) -> bool:  #222 (line in Coconut source)
        """hasVertex :: (Ord a, Ord b) => Either a b -> AdjacencyMap a b -> Bool"""  #222 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #222 (line in Coconut source)
            if _coconut.isinstance(x, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(x, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #222 (line in Coconut source)
                pass  #222 (line in Coconut source)
            else:  #222 (line in Coconut source)
                _coconut.match_must_be_total(x)  #222 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #225 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #226 (line in Coconut source)
        if _coconut.isinstance(x, Left):  #225 (line in Coconut source)
            _coconut_case_x_1 = _coconut.data_fields_tuple(_coconut.fields_of(Left)(x))[0]  #225 (line in Coconut source)
            return hasLeftVertex(_coconut_case_x_1, g)  #225 (line in Coconut source)
        if _coconut.isinstance(x, Right):  #226 (line in Coconut source)
            y = _coconut.data_fields_tuple(_coconut.fields_of(Right)(x))[0]  #226 (line in Coconut source)
            return hasRightVertex(y, g)  #226 (line in Coconut source)


        raise _coconut.NotImplementedError  #222 (line in Coconut source)
else:  #222 (line in Coconut source)
    @_coconut_tco  #222 (line in Coconut source)
    @_coconut_match_params('1 x, g', {"x": 'Either[T.Any, T.Any]', "g": 'AdjacencyMap[T.Any, T.Any]', "return": 'bool'})  #222 (line in Coconut source)
    def hasVertex(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #222 (line in Coconut source)
        """hasVertex :: (Ord a, Ord b) => Either a b -> AdjacencyMap a b -> Bool"""  #222 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #222 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #222 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #222 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #222 (line in Coconut source)
        if not _coconut_match_check_2:  #225 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #225 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("g" in _coconut_match_kwargs)):  #225 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0]  #225 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("g")  #225 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #225 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_fields(_coconut_match_temp_10, Left, 'Left', 1)  # type: _coconut_matched_fields  #225 (line in Coconut source)
                    _coconut_match_set_name_g = _coconut_match_temp_11  #225 (line in Coconut source)
                    if _coconut_match_temp_12 is not None:  #225 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_12[0]  #225 (line in Coconut source)
                        if not _coconut_match_kwargs:  #225 (line in Coconut source)
                            _coconut_match_check_2 = True  #225 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_12 is None:  #225 (line in Coconut source)
                        _coconut_match_check_2 = None  #225 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_10, Left, 'Left', 1, ())  #225 (line in Coconut source)
            if _coconut_match_check_2:  #225 (line in Coconut source)
                x = _coconut_match_set_name_x  #225 (line in Coconut source)
                g = _coconut_match_set_name_g  #225 (line in Coconut source)

                return _coconut_tail_call_of(hasLeftVertex)(x, g)  #225 (line in Coconut source)

        if not _coconut_match_check_2:  #226 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #226 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("g" in _coconut_match_kwargs)):  #226 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[0]  #226 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("g")  #226 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_13, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #226 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_fields(_coconut_match_temp_13, Right, 'Right', 1)  # type: _coconut_matched_fields  #226 (line in Coconut source)
                    _coconut_match_set_name_g = _coconut_match_temp_14  #226 (line in Coconut source)
                    if _coconut_match_temp_15 is not None:  #226 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_15[0]  #226 (line in Coconut source)
                        if not _coconut_match_kwargs:  #226 (line in Coconut source)
                            _coconut_match_check_2 = True  #226 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_15 is None:  #226 (line in Coconut source)
                        _coconut_match_check_2 = None  #226 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_13, Right, 'Right', 1, ())  #226 (line in Coconut source)
            if _coconut_match_check_2:  #226 (line in Coconut source)
                y = _coconut_match_set_name_y  #226 (line in Coconut source)
                g = _coconut_match_set_name_g  #226 (line in Coconut source)

                return _coconut_tail_call_of(hasRightVertex)(y, g)  #226 (line in Coconut source)



        if not _coconut_match_check_2:  #222 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def hasVertex', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_1)  #222 (line in Coconut source)




def hasEdge(x: T.Any, y: T.Any, g: AdjacencyMap[T.Any, T.Any]) -> bool:  #229 (line in Coconut source)
    """hasEdge :: (Ord a, Ord b) => a -> b -> AdjacencyMap a b -> Bool"""  #230 (line in Coconut source)
    return y in g.leftAdjacencyMap.get(x, _coconut.frozenset())  #231 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hasEdge)  #229 (line in Coconut source)


def leftVertexCount(g: AdjacencyMap[T.Any, T.Any]) -> int:  #234 (line in Coconut source)
    """leftVertexCount :: AdjacencyMap a b -> Int"""  #235 (line in Coconut source)
    return len(g.leftAdjacencyMap)  #236 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(leftVertexCount)  #234 (line in Coconut source)


def rightVertexCount(g: AdjacencyMap[T.Any, T.Any]) -> int:  #239 (line in Coconut source)
    """rightVertexCount :: AdjacencyMap a b -> Int"""  #240 (line in Coconut source)
    return len(g.rightAdjacencyMap)  #241 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rightVertexCount)  #239 (line in Coconut source)


def vertexCount(g: AdjacencyMap[T.Any, T.Any]) -> int:  #244 (line in Coconut source)
    """vertexCount :: AdjacencyMap a b -> Int"""  #245 (line in Coconut source)
    return leftVertexCount(g) + rightVertexCount(g)  #246 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vertexCount)  #244 (line in Coconut source)


def edgeCount(g: AdjacencyMap[T.Any, T.Any]) -> int:  #249 (line in Coconut source)
    """edgeCount :: AdjacencyMap a b -> Int"""  #250 (line in Coconut source)
    return sum(_coconut.map(len, g.leftAdjacencyMap.values()))  #251 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(edgeCount)  #249 (line in Coconut source)


_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #254 (line in Coconut source)

def leftVertexList(g: AdjacencyMap[_coconut_typevar_A_14, T.Any]) -> T.List[_coconut_typevar_A_14]:  #254 (line in Coconut source)
    """leftVertexList :: AdjacencyMap a b -> [a]"""  #255 (line in Coconut source)
    return sorted(g.leftAdjacencyMap)  # type: ignore  #256 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(leftVertexList)  #254 (line in Coconut source)


_coconut_typevar_B_14 = _coconut.typing.TypeVar("_coconut_typevar_B_14", infer_variance=True)  #259 (line in Coconut source)

def rightVertexList(g: AdjacencyMap[T.Any, _coconut_typevar_B_14]) -> T.List[_coconut_typevar_B_14]:  #259 (line in Coconut source)
    """rightVertexList :: AdjacencyMap a b -> [b]"""  #260 (line in Coconut source)
    return sorted(g.rightAdjacencyMap)  # type: ignore  #261 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rightVertexList)  #259 (line in Coconut source)


_coconut_typevar_A_15 = _coconut.typing.TypeVar("_coconut_typevar_A_15", infer_variance=True)  #264 (line in Coconut source)
_coconut_typevar_B_15 = _coconut.typing.TypeVar("_coconut_typevar_B_15", infer_variance=True)  #264 (line in Coconut source)

def vertexList(g: AdjacencyMap[_coconut_typevar_A_15, _coconut_typevar_B_15]) -> T.List[Either[_coconut_typevar_A_15, _coconut_typevar_B_15]]:  #264 (line in Coconut source)
    """vertexList :: AdjacencyMap a b -> [Either a b]"""  #265 (line in Coconut source)
    return [*map(Left, leftVertexList(g)), *map(Right, rightVertexList(g))]  #266 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vertexList)  #264 (line in Coconut source)


_coconut_typevar_A_16 = _coconut.typing.TypeVar("_coconut_typevar_A_16", infer_variance=True)  #269 (line in Coconut source)
_coconut_typevar_B_16 = _coconut.typing.TypeVar("_coconut_typevar_B_16", infer_variance=True)  #269 (line in Coconut source)

def edgeList(g: AdjacencyMap[_coconut_typevar_A_16, _coconut_typevar_B_16]) -> T.List[(_coconut.typing.Tuple[_coconut_typevar_A_16, _coconut_typevar_B_16])]:  #269 (line in Coconut source)
    """edgeList :: AdjacencyMap a b -> [(a, b)]"""  #270 (line in Coconut source)
    return [(x, y) for x, ys in leftAdjacencyList(g) for y in ys]  #271 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(edgeList)  #269 (line in Coconut source)


_coconut_typevar_A_17 = _coconut.typing.TypeVar("_coconut_typevar_A_17", infer_variance=True)  #274 (line in Coconut source)

def leftVertexSet(g: AdjacencyMap[_coconut_typevar_A_17, T.Any]) -> T.FrozenSet[_coconut_typevar_A_17]:  #274 (line in Coconut source)
    """leftVertexSet :: AdjacencyMap a b -> Set a"""  #275 (line in Coconut source)
    return frozenset(g.leftAdjacencyMap)  #276 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(leftVertexSet)  #274 (line in Coconut source)


_coconut_typevar_B_17 = _coconut.typing.TypeVar("_coconut_typevar_B_17", infer_variance=True)  #279 (line in Coconut source)

def rightVertexSet(g: AdjacencyMap[T.Any, _coconut_typevar_B_17]) -> T.FrozenSet[_coconut_typevar_B_17]:  #279 (line in Coconut source)
    """rightVertexSet :: AdjacencyMap a b -> Set b"""  #280 (line in Coconut source)
    return frozenset(g.rightAdjacencyMap)  #281 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rightVertexSet)  #279 (line in Coconut source)


_coconut_typevar_A_18 = _coconut.typing.TypeVar("_coconut_typevar_A_18", infer_variance=True)  #284 (line in Coconut source)
_coconut_typevar_B_18 = _coconut.typing.TypeVar("_coconut_typevar_B_18", infer_variance=True)  #284 (line in Coconut source)

def vertexSet(g: AdjacencyMap[_coconut_typevar_A_18, _coconut_typevar_B_18]) -> T.FrozenSet[Either[_coconut_typevar_A_18, _coconut_typevar_B_18]]:  #284 (line in Coconut source)
    """vertexSet :: (Ord a, Ord b) => AdjacencyMap a b -> Set (Either a b)"""  #285 (line in Coconut source)
    return frozenset(vertexList(g))  #286 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vertexSet)  #284 (line in Coconut source)


_coconut_typevar_A_19 = _coconut.typing.TypeVar("_coconut_typevar_A_19", infer_variance=True)  #289 (line in Coconut source)
_coconut_typevar_B_19 = _coconut.typing.TypeVar("_coconut_typevar_B_19", infer_variance=True)  #289 (line in Coconut source)

def edgeSet(g: AdjacencyMap[_coconut_typevar_A_19, _coconut_typevar_B_19]) -> T.FrozenSet[(_coconut.typing.Tuple[_coconut_typevar_A_19, _coconut_typevar_B_19])]:  #289 (line in Coconut source)
    """edgeSet :: (Ord a, Ord b) => AdjacencyMap a b -> Set (a, b)"""  #290 (line in Coconut source)
    return frozenset(edgeList(g))  #291 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(edgeSet)  #289 (line in Coconut source)


_coconut_typevar_A_20 = _coconut.typing.TypeVar("_coconut_typevar_A_20", infer_variance=True)  #294 (line in Coconut source)
_coconut_typevar_B_20 = _coconut.typing.TypeVar("_coconut_typevar_B_20", infer_variance=True)  #294 (line in Coconut source)

def leftAdjacencyList(g: AdjacencyMap[_coconut_typevar_A_20, _coconut_typevar_B_20]) -> T.List[(_coconut.typing.Tuple[_coconut_typevar_A_20, T.List[_coconut_typevar_B_20]])]:  #294 (line in Coconut source)
    """leftAdjacencyList :: AdjacencyMap a b -> [(a, [b])]"""  #295 (line in Coconut source)
    return [(x, sorted(g.leftAdjacencyMap[x])) for x in leftVertexList(g)]  # type: ignore  #296 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(leftAdjacencyList)  #294 (line in Coconut source)


_coconut_typevar_A_21 = _coconut.typing.TypeVar("_coconut_typevar_A_21", infer_variance=True)  #299 (line in Coconut source)
_coconut_typevar_B_21 = _coconut.typing.TypeVar("_coconut_typevar_B_21", infer_variance=True)  #299 (line in Coconut source)

@_coconut_tco  #300 (line in Coconut source)
def rightAdjacencyList(g: AdjacencyMap[_coconut_typevar_A_21, _coconut_typevar_B_21]) -> T.List[(_coconut.typing.Tuple[_coconut_typevar_B_21, T.List[_coconut_typevar_A_21]])]:  #299 (line in Coconut source)
    """rightAdjacencyList :: AdjacencyMap a b -> [(b, [a])]"""  #300 (line in Coconut source)
    return _coconut_tail_call_of(leftAdjacencyList)(swap(g))  #301 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rightAdjacencyList)  #299 (line in Coconut source)


_coconut_typevar_A_22 = _coconut.typing.TypeVar("_coconut_typevar_A_22", infer_variance=True)  #304 (line in Coconut source)
_coconut_typevar_B_22 = _coconut.typing.TypeVar("_coconut_typevar_B_22", infer_variance=True)  #304 (line in Coconut source)

def evenList(pairs: _coconut.typing.Iterable[(_coconut.typing.Tuple[_coconut_typevar_A_22, _coconut_typevar_B_22])]) -> T.List[_coconut.Union[_coconut_typevar_A_22, _coconut_typevar_B_22]]:  #304 (line in Coconut source)
    """
    evenList :: [(a, b)] -> List a b
    -- a list of lefts and rights by turns, from pairs of them
    """  #308 (line in Coconut source)
    return list(flatten(pairs))  #309 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(evenList)  #304 (line in Coconut source)


_coconut_typevar_A_23 = _coconut.typing.TypeVar("_coconut_typevar_A_23", infer_variance=True)  #312 (line in Coconut source)
_coconut_typevar_B_23 = _coconut.typing.TypeVar("_coconut_typevar_B_23", infer_variance=True)  #312 (line in Coconut source)

def oddList(x: _coconut_typevar_A_23, pairs: _coconut.typing.Iterable[(_coconut.typing.Tuple[_coconut_typevar_B_23, _coconut_typevar_A_23])]) -> T.List[_coconut.Union[_coconut_typevar_A_23, _coconut_typevar_B_23]]:  #312 (line in Coconut source)
    """oddList :: a -> [(b, a)] -> List a b -- one that starts and ends with a left"""  #313 (line in Coconut source)
    return [x, *evenList(pairs)]  #314 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(oddList)  #312 (line in Coconut source)


@_coconut_tco  #317 (line in Coconut source)
def path(xs: _coconut.typing.Iterable[T.Any]) -> AdjacencyMap[T.Any, T.Any]:  #317 (line in Coconut source)
    """path :: (Ord a, Ord b) => List a b -> AdjacencyMap a b -- through lefts and rights by turns"""  #318 (line in Coconut source)
    items = list(xs)  #319 (line in Coconut source)
    if len(items) == 1:  #320 (line in Coconut source)
        return _coconut_tail_call_of(leftVertex)(items[0])  #321 (line in Coconut source)
    return _coconut_tail_call_of(edges)(_coconut_chain(_coconut_lazy_list(_coconut_func() for _coconut_func in (lambda: zip(items[::2], items[1::2]), lambda: zip(items[2::2], items[1::2])))))  #322 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(path)  #317 (line in Coconut source)


_coconut_typevar_A_24 = _coconut.typing.TypeVar("_coconut_typevar_A_24", infer_variance=True)  #325 (line in Coconut source)
_coconut_typevar_B_24 = _coconut.typing.TypeVar("_coconut_typevar_B_24", infer_variance=True)  #325 (line in Coconut source)

@_coconut_tco  #326 (line in Coconut source)
def circuit(pairs: _coconut.typing.Iterable[(_coconut.typing.Tuple[_coconut_typevar_A_24, _coconut_typevar_B_24])]) -> AdjacencyMap[_coconut_typevar_A_24, _coconut_typevar_B_24]:  #325 (line in Coconut source)
    """circuit :: (Ord a, Ord b) => [(a, b)] -> AdjacencyMap a b"""  #326 (line in Coconut source)
    items = list(pairs)  #327 (line in Coconut source)
    return _coconut_tail_call_of(path)(evenList(_coconut_chain(_coconut_lazy_list(_coconut_func() for _coconut_func in (_coconut_eager_thunk(lambda: items), lambda: items[:1])))))  #328 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(circuit)  #325 (line in Coconut source)


_coconut_typevar_A_25 = _coconut.typing.TypeVar("_coconut_typevar_A_25", infer_variance=True)  #331 (line in Coconut source)
_coconut_typevar_B_25 = _coconut.typing.TypeVar("_coconut_typevar_B_25", infer_variance=True)  #331 (line in Coconut source)

@_coconut_tco  #332 (line in Coconut source)
def biclique(xs: _coconut.typing.Iterable[_coconut_typevar_A_25], ys: _coconut.typing.Iterable[_coconut_typevar_B_25]) -> AdjacencyMap[_coconut_typevar_A_25, _coconut_typevar_B_25]:  #331 (line in Coconut source)
    """biclique :: (Ord a, Ord b) => [a] -> [b] -> AdjacencyMap a b -- with an edge between each two"""  #332 (line in Coconut source)
    left, right = frozenset(xs), frozenset(ys)  #333 (line in Coconut source)
    return _coconut_tail_call_of(AdjacencyMap)(  #334 (line in Coconut source)
        frozendict.fromkeys(left, right), frozendict.fromkeys(right, left))  #335 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(biclique)  #331 (line in Coconut source)


_coconut_typevar_A_26 = _coconut.typing.TypeVar("_coconut_typevar_A_26", infer_variance=True)  #339 (line in Coconut source)
_coconut_typevar_B_26 = _coconut.typing.TypeVar("_coconut_typevar_B_26", infer_variance=True)  #339 (line in Coconut source)

@_coconut_tco  #340 (line in Coconut source)
def star(x: _coconut_typevar_A_26, ys: _coconut.typing.Iterable[_coconut_typevar_B_26]) -> AdjacencyMap[_coconut_typevar_A_26, _coconut_typevar_B_26]:  #339 (line in Coconut source)
    """star :: (Ord a, Ord b) => a -> [b] -> AdjacencyMap a b"""  #340 (line in Coconut source)
    return _coconut_tail_call_of(biclique)([x,], ys)  #341 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(star)  #339 (line in Coconut source)


_coconut_typevar_A_27 = _coconut.typing.TypeVar("_coconut_typevar_A_27", infer_variance=True)  #344 (line in Coconut source)
_coconut_typevar_B_27 = _coconut.typing.TypeVar("_coconut_typevar_B_27", infer_variance=True)  #344 (line in Coconut source)

@_coconut_tco  #345 (line in Coconut source)
def stars(xs: _coconut.typing.Iterable[(_coconut.typing.Tuple[_coconut_typevar_A_27, _coconut.typing.Iterable[_coconut_typevar_B_27]])]) -> AdjacencyMap[_coconut_typevar_A_27, _coconut_typevar_B_27]:  #344 (line in Coconut source)
    """stars :: (Ord a, Ord b) => [(a, [b])] -> AdjacencyMap a b"""  #345 (line in Coconut source)
    return _coconut_tail_call_of(overlays)(starmap(star, xs))  #346 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stars)  #344 (line in Coconut source)


_coconut_typevar_A_28 = _coconut.typing.TypeVar("_coconut_typevar_A_28", infer_variance=True)  #349 (line in Coconut source)
_coconut_typevar_B_28 = _coconut.typing.TypeVar("_coconut_typevar_B_28", infer_variance=True)  #349 (line in Coconut source)

@_coconut_tco  #350 (line in Coconut source)
def mesh(xs: _coconut.typing.Iterable[_coconut_typevar_A_28], ys: _coconut.typing.Iterable[_coconut_typevar_B_28]) -> AdjacencyMap[(_coconut.typing.Tuple[_coconut_typevar_A_28, _coconut_typevar_B_28]), (_coconut.typing.Tuple[_coconut_typevar_A_28, _coconut_typevar_B_28])]:  #349 (line in Coconut source)
    """mesh :: (Ord a, Ord b) => [a] -> [b] -> AdjacencyMap (a, b) (a, b) -- a grid"""  #350 (line in Coconut source)
    return _coconut_tail_call_of(box)(path(xs), path(ys))  #351 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mesh)  #349 (line in Coconut source)


_coconut_typevar_A_29 = _coconut.typing.TypeVar("_coconut_typevar_A_29", infer_variance=True)  #354 (line in Coconut source)
_coconut_typevar_B_29 = _coconut.typing.TypeVar("_coconut_typevar_B_29", infer_variance=True)  #354 (line in Coconut source)

@_coconut_tco  #355 (line in Coconut source)
def removeLeftVertex(x: _coconut_typevar_A_29, g: AdjacencyMap[_coconut_typevar_A_29, _coconut_typevar_B_29]) -> AdjacencyMap[_coconut_typevar_A_29, _coconut_typevar_B_29]:  #354 (line in Coconut source)
    """removeLeftVertex :: Ord a => a -> AdjacencyMap a b -> AdjacencyMap a b"""  #355 (line in Coconut source)
    return _coconut_tail_call_of(AdjacencyMap)(  #356 (line in Coconut source)
        frozendict({v: ys for v, ys in g.leftAdjacencyMap.items() if v != x}),  #357 (line in Coconut source)
        frozendict({y: xs - _coconut.frozenset([x]) for y, xs in g.rightAdjacencyMap.items()}))  #358 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(removeLeftVertex)  #354 (line in Coconut source)


_coconut_typevar_A_30 = _coconut.typing.TypeVar("_coconut_typevar_A_30", infer_variance=True)  #362 (line in Coconut source)
_coconut_typevar_B_30 = _coconut.typing.TypeVar("_coconut_typevar_B_30", infer_variance=True)  #362 (line in Coconut source)

@_coconut_tco  #363 (line in Coconut source)
def removeRightVertex(y: _coconut_typevar_B_30, g: AdjacencyMap[_coconut_typevar_A_30, _coconut_typevar_B_30]) -> AdjacencyMap[_coconut_typevar_A_30, _coconut_typevar_B_30]:  #362 (line in Coconut source)
    """removeRightVertex :: Ord b => b -> AdjacencyMap a b -> AdjacencyMap a b"""  #363 (line in Coconut source)
    return _coconut_tail_call_of(swap)(removeLeftVertex(y, swap(g)))  #364 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(removeRightVertex)  #362 (line in Coconut source)


_coconut_typevar_A_31 = _coconut.typing.TypeVar("_coconut_typevar_A_31", infer_variance=True)  #367 (line in Coconut source)
_coconut_typevar_B_31 = _coconut.typing.TypeVar("_coconut_typevar_B_31", infer_variance=True)  #367 (line in Coconut source)

@_coconut_tco  #368 (line in Coconut source)
def removeEdge(x: _coconut_typevar_A_31, y: _coconut_typevar_B_31, g: AdjacencyMap[_coconut_typevar_A_31, _coconut_typevar_B_31]) -> AdjacencyMap[_coconut_typevar_A_31, _coconut_typevar_B_31]:  #367 (line in Coconut source)
    """removeEdge :: (Ord a, Ord b) => a -> b -> AdjacencyMap a b -> AdjacencyMap a b"""  #368 (line in Coconut source)
    if hasEdge(x, y, g):  #372 (line in Coconut source)
        return _coconut_tail_call_of(AdjacencyMap)(  #369 (line in Coconut source)
            g.leftAdjacencyMap | {x: g.leftAdjacencyMap[x] - _coconut.frozenset([y])},  #370 (line in Coconut source)
            g.rightAdjacencyMap | {y: g.rightAdjacencyMap[y] - _coconut.frozenset([x])})  #371 (line in Coconut source)
    return g  #372 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(removeEdge)  #367 (line in Coconut source)


_coconut_typevar_A_32 = _coconut.typing.TypeVar("_coconut_typevar_A_32", infer_variance=True)  #375 (line in Coconut source)
_coconut_typevar_B_32 = _coconut.typing.TypeVar("_coconut_typevar_B_32", infer_variance=True)  #375 (line in Coconut source)
_coconut_typevar_C_2 = _coconut.typing.TypeVar("_coconut_typevar_C_2", infer_variance=True)  #375 (line in Coconut source)
_coconut_typevar_D_0 = _coconut.typing.TypeVar("_coconut_typevar_D_0", infer_variance=True)  #375 (line in Coconut source)

@_coconut_tco  #380 (line in Coconut source)
def bimap(  #375 (line in Coconut source)
    f: _coconut.typing.Callable[[_coconut_typevar_A_32], _coconut_typevar_C_2],  #376 (line in Coconut source)
    g: _coconut.typing.Callable[[_coconut_typevar_B_32], _coconut_typevar_D_0],  #377 (line in Coconut source)
    graph: AdjacencyMap[_coconut_typevar_A_32, _coconut_typevar_B_32]  #378 (line in Coconut source)
    ) -> AdjacencyMap[_coconut_typevar_C_2, _coconut_typevar_D_0]:  #379 (line in Coconut source)
    """bimap :: (Ord a, Ord b, Ord c, Ord d) => (a -> c) -> (b -> d) -> AdjacencyMap a b -> AdjacencyMap c d"""  #380 (line in Coconut source)
    return _coconut_tail_call_of(AdjacencyMap)(  #381 (line in Coconut source)
        frozendict(  #382 (line in Coconut source)
            _AM._grouped(  #383 (line in Coconut source)
                ((f(x), _coconut.frozenset([*map(g, ys)])) for x, ys in graph.leftAdjacencyMap.items()))),  #384 (line in Coconut source)
        frozendict(  #387 (line in Coconut source)
            _AM._grouped(  #388 (line in Coconut source)
                ((g(y), _coconut.frozenset([*map(f, xs)])) for y, xs in graph.rightAdjacencyMap.items()))))  #389 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bimap)  #375 (line in Coconut source)


_coconut_typevar_A_33 = _coconut.typing.TypeVar("_coconut_typevar_A_33", infer_variance=True)  #395 (line in Coconut source)
_coconut_typevar_B_33 = _coconut.typing.TypeVar("_coconut_typevar_B_33", infer_variance=True)  #395 (line in Coconut source)

@_coconut_tco  #402 (line in Coconut source)
def box(  #395 (line in Coconut source)
    x: AdjacencyMap[_coconut_typevar_A_33, _coconut_typevar_A_33],  #396 (line in Coconut source)
    y: AdjacencyMap[_coconut_typevar_B_33, _coconut_typevar_B_33]  #397 (line in Coconut source)
    ) -> AdjacencyMap[(_coconut.typing.Tuple[_coconut_typevar_A_33, _coconut_typevar_B_33]), (_coconut.typing.Tuple[_coconut_typevar_A_33, _coconut_typevar_B_33])]:  #398 (line in Coconut source)
    """
    box :: (Ord a, Ord b) => AdjacencyMap a a -> AdjacencyMap b b -> AdjacencyMap (a, b) (a, b)
    -- their Cartesian product, where a pair of two of the same kind is on the left
    """  #402 (line in Coconut source)
    return _coconut_tail_call_of(boxWith)((_coconut_comma_op), (_coconut_comma_op), (_coconut_comma_op), (_coconut_comma_op), x, y)  #403 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(box)  #395 (line in Coconut source)


_coconut_typevar_A_34 = _coconut.typing.TypeVar("_coconut_typevar_A_34", infer_variance=True)  #406 (line in Coconut source)
_coconut_typevar_B_34 = _coconut.typing.TypeVar("_coconut_typevar_B_34", infer_variance=True)  #406 (line in Coconut source)
_coconut_typevar_C_3 = _coconut.typing.TypeVar("_coconut_typevar_C_3", infer_variance=True)  #406 (line in Coconut source)
_coconut_typevar_D_1 = _coconut.typing.TypeVar("_coconut_typevar_D_1", infer_variance=True)  #406 (line in Coconut source)
_coconut_typevar_E_0 = _coconut.typing.TypeVar("_coconut_typevar_E_0", infer_variance=True)  #406 (line in Coconut source)
_coconut_typevar_F_0 = _coconut.typing.TypeVar("_coconut_typevar_F_0", infer_variance=True)  #406 (line in Coconut source)

@_coconut_tco  #417 (line in Coconut source)
def boxWith(  #406 (line in Coconut source)
    ac: _coconut.typing.Callable[[_coconut_typevar_A_34, _coconut_typevar_C_3], _coconut_typevar_E_0],  #407 (line in Coconut source)
    bd: _coconut.typing.Callable[[_coconut_typevar_B_34, _coconut_typevar_D_1], _coconut_typevar_E_0],  #408 (line in Coconut source)
    ad: _coconut.typing.Callable[[_coconut_typevar_A_34, _coconut_typevar_D_1], _coconut_typevar_F_0],  #409 (line in Coconut source)
    bc: _coconut.typing.Callable[[_coconut_typevar_B_34, _coconut_typevar_C_3], _coconut_typevar_F_0],  #410 (line in Coconut source)
    x: AdjacencyMap[_coconut_typevar_A_34, _coconut_typevar_B_34],  #411 (line in Coconut source)
    y: AdjacencyMap[_coconut_typevar_C_3, _coconut_typevar_D_1]  #412 (line in Coconut source)
    ) -> AdjacencyMap[_coconut_typevar_E_0, _coconut_typevar_F_0]:  #413 (line in Coconut source)
    """
    boxWith :: (a -> c -> e) -> (b -> d -> e) -> (a -> d -> f) -> (b -> c -> f)
            -> AdjacencyMap a b -> AdjacencyMap c d -> AdjacencyMap e f
    """  #417 (line in Coconut source)

    @_coconut_tco  #419 (line in Coconut source)
    def combine(pair: (_coconut.typing.Tuple[T.Any, T.Any])) -> Either[_coconut_typevar_E_0, _coconut_typevar_F_0]:  #419 (line in Coconut source)
        _coconut_case_match_to_0 = pair  #419 (line in Coconut source)
        if not TYPE_CHECKING:  #420 (line in Coconut source)
            _coconut_match_temp_16 = _coconut_match_temp_17 = _coconut_match_temp_18 = _coconut_match_temp_19 = _coconut_sentinel  #420 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #420 (line in Coconut source)
        if not TYPE_CHECKING:  #420 (line in Coconut source)
            _coconut_case_fact_1 = _coconut.len(_coconut_case_match_to_0) if (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0)) else -1  #420 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_1 == 2:  #420 (line in Coconut source)
            if TYPE_CHECKING:  #420 (line in Coconut source)
                _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #420 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #420 (line in Coconut source)
                _coconut_match_set_name_a = _coconut.unmatched  #420 (line in Coconut source)
                _coconut_match_set_name_c = _coconut.unmatched  #420 (line in Coconut source)
                a = _coconut.unmatched  #420 (line in Coconut source)
                c = _coconut.unmatched  #420 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 2):  #420 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_case_match_to_0[0]  #420 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_case_match_to_0[1]  #420 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_20, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left))) and (_coconut.isinstance(_coconut_match_temp_21, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left))):  #420 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_fields(_coconut_match_temp_20, Left, 'Left', 1)  # type: _coconut_matched_fields  #420 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_fields(_coconut_match_temp_21, Left, 'Left', 1)  # type: _coconut_matched_fields  #420 (line in Coconut source)
                    if (_coconut_match_temp_16 is not None) and (_coconut_match_temp_17 is not None):  #420 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut_match_temp_16[0]  #420 (line in Coconut source)
                        _coconut_match_set_name_c = _coconut_match_temp_17[0]  #420 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #420 (line in Coconut source)
            if _coconut_case_match_check_0:  #420 (line in Coconut source)
                a = _coconut_match_set_name_a  #420 (line in Coconut source)
                c = _coconut_match_set_name_c  #420 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #420 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (Left(a), Left(c))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #420 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #420 (line in Coconut source)
            return _coconut_tail_call_of(Left)(ac(a, c))  #420 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #421 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1 == 2:  #421 (line in Coconut source)
                if TYPE_CHECKING:  #421 (line in Coconut source)
                    _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #421 (line in Coconut source)
                    _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #421 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut.unmatched  #421 (line in Coconut source)
                    _coconut_match_set_name_d = _coconut.unmatched  #421 (line in Coconut source)
                    a = _coconut.unmatched  #421 (line in Coconut source)
                    d = _coconut.unmatched  #421 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 2):  #421 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_case_match_to_0[0]  #421 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_case_match_to_0[1]  #421 (line in Coconut source)
                    if ((not TYPE_CHECKING and _coconut_match_temp_16 is _coconut_match_temp_22 or _coconut.isinstance(_coconut_match_temp_22, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)))) and (_coconut.isinstance(_coconut_match_temp_23, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right))):  #421 (line in Coconut source)
                        _coconut_match_temp_24 = _coconut_match_fields(_coconut_match_temp_22, Left, 'Left', 1) if TYPE_CHECKING or _coconut_match_temp_16 is not _coconut_match_temp_22 else _coconut_match_temp_22  # type: _coconut_matched_fields  #421 (line in Coconut source)
                        _coconut_match_temp_19 = _coconut_match_fields(_coconut_match_temp_23, Right, 'Right', 1)  # type: _coconut_matched_fields  #421 (line in Coconut source)
                        if (_coconut_match_temp_24 is not None) and (_coconut_match_temp_19 is not None):  #421 (line in Coconut source)
                            _coconut_match_set_name_a = _coconut_match_temp_24[0]  #421 (line in Coconut source)
                            _coconut_match_set_name_d = _coconut_match_temp_19[0]  #421 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #421 (line in Coconut source)
                if _coconut_case_match_check_0:  #421 (line in Coconut source)
                    a = _coconut_match_set_name_a  #421 (line in Coconut source)
                    d = _coconut_match_set_name_d  #421 (line in Coconut source)
                if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #421 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (Left(a), Right(d))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #421 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #421 (line in Coconut source)
                return _coconut_tail_call_of(Right)(ad(a, d))  #421 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #422 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1 == 2:  #422 (line in Coconut source)
                if TYPE_CHECKING:  #422 (line in Coconut source)
                    _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #422 (line in Coconut source)
                    _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #422 (line in Coconut source)
                    _coconut_match_set_name_b = _coconut.unmatched  #422 (line in Coconut source)
                    _coconut_match_set_name_c = _coconut.unmatched  #422 (line in Coconut source)
                    b = _coconut.unmatched  #422 (line in Coconut source)
                    c = _coconut.unmatched  #422 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 2):  #422 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_case_match_to_0[0]  #422 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_case_match_to_0[1]  #422 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_temp_25, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right))) and ((not TYPE_CHECKING and _coconut_match_temp_17 is _coconut_match_temp_26 or _coconut.isinstance(_coconut_match_temp_26, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)))):  #422 (line in Coconut source)
                        _coconut_match_temp_18 = _coconut_match_fields(_coconut_match_temp_25, Right, 'Right', 1)  # type: _coconut_matched_fields  #422 (line in Coconut source)
                        _coconut_match_temp_27 = _coconut_match_fields(_coconut_match_temp_26, Left, 'Left', 1) if TYPE_CHECKING or _coconut_match_temp_17 is not _coconut_match_temp_26 else _coconut_match_temp_26  # type: _coconut_matched_fields  #422 (line in Coconut source)
                        if (_coconut_match_temp_18 is not None) and (_coconut_match_temp_27 is not None):  #422 (line in Coconut source)
                            _coconut_match_set_name_b = _coconut_match_temp_18[0]  #422 (line in Coconut source)
                            _coconut_match_set_name_c = _coconut_match_temp_27[0]  #422 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #422 (line in Coconut source)
                if _coconut_case_match_check_0:  #422 (line in Coconut source)
                    b = _coconut_match_set_name_b  #422 (line in Coconut source)
                    c = _coconut_match_set_name_c  #422 (line in Coconut source)
                if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #422 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (Right(b), Left(c))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #422 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #422 (line in Coconut source)
                return _coconut_tail_call_of(Right)(bc(b, c))  #422 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #423 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1 == 2:  #423 (line in Coconut source)
                if TYPE_CHECKING:  #423 (line in Coconut source)
                    _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #423 (line in Coconut source)
                    _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #423 (line in Coconut source)
                    _coconut_match_set_name_b = _coconut.unmatched  #423 (line in Coconut source)
                    _coconut_match_set_name_d = _coconut.unmatched  #423 (line in Coconut source)
                    b = _coconut.unmatched  #423 (line in Coconut source)
                    d = _coconut.unmatched  #423 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 2):  #423 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_case_match_to_0[0]  #423 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_case_match_to_0[1]  #423 (line in Coconut source)
                    if ((not TYPE_CHECKING and _coconut_match_temp_18 is _coconut_match_temp_28 or _coconut.isinstance(_coconut_match_temp_28, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)))) and ((not TYPE_CHECKING and _coconut_match_temp_19 is _coconut_match_temp_29 or _coconut.isinstance(_coconut_match_temp_29, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)))):  #423 (line in Coconut source)
                        _coconut_match_temp_30 = _coconut_match_fields(_coconut_match_temp_28, Right, 'Right', 1) if TYPE_CHECKING or _coconut_match_temp_18 is not _coconut_match_temp_28 else _coconut_match_temp_28  # type: _coconut_matched_fields  #423 (line in Coconut source)
                        _coconut_match_temp_31 = _coconut_match_fields(_coconut_match_temp_29, Right, 'Right', 1) if TYPE_CHECKING or _coconut_match_temp_19 is not _coconut_match_temp_29 else _coconut_match_temp_29  # type: _coconut_matched_fields  #423 (line in Coconut source)
                        if (_coconut_match_temp_30 is not None) and (_coconut_match_temp_31 is not None):  #423 (line in Coconut source)
                            _coconut_match_set_name_b = _coconut_match_temp_30[0]  #423 (line in Coconut source)
                            _coconut_match_set_name_d = _coconut_match_temp_31[0]  #423 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #423 (line in Coconut source)
                if _coconut_case_match_check_0:  #423 (line in Coconut source)
                    b = _coconut_match_set_name_b  #423 (line in Coconut source)
                    d = _coconut_match_set_name_d  #423 (line in Coconut source)
                if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #423 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (Right(b), Right(d))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #423 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #423 (line in Coconut source)
                return _coconut_tail_call_of(Left)(bd(b, d))  #423 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #419 (line in Coconut source)
            if TYPE_CHECKING:  #419 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #419 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) and _coconut.len(_coconut_case_match_to_0) == 2:  #419 (line in Coconut source)
                    _coconut_exhaustiveness_field_0 = _coconut_case_match_to_0[0]  #419 (line in Coconut source)
                    _coconut_exhaustiveness_field_1 = _coconut_case_match_to_0[1]  #419 (line in Coconut source)
                    if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(Left, 1)[0] or Left) and _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #419 (line in Coconut source)
                        _coconut.match_already_handled()  #419 (line in Coconut source)
                    elif _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #419 (line in Coconut source)
                        _coconut.match_unhandled(_coconut_exhaustiveness_field_0)  #419 (line in Coconut source)
                        if _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #419 (line in Coconut source)
                            _coconut.match_already_handled()  #419 (line in Coconut source)
                        else:  #419 (line in Coconut source)
                            _coconut.match_must_be_total(_coconut_exhaustiveness_field_1)  #419 (line in Coconut source)
                            _coconut.match_unhandled(_coconut_exhaustiveness_field_1)  #419 (line in Coconut source)
                    elif _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #419 (line in Coconut source)
                        _coconut.match_unhandled(_coconut_exhaustiveness_field_0)  #419 (line in Coconut source)
                        if _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #419 (line in Coconut source)
                            _coconut.match_already_handled()  #419 (line in Coconut source)
                        else:  #419 (line in Coconut source)
                            _coconut.match_must_be_total(_coconut_exhaustiveness_field_1)  #419 (line in Coconut source)
                            _coconut.match_unhandled(_coconut_exhaustiveness_field_1)  #419 (line in Coconut source)
                    else:  #419 (line in Coconut source)
                        _coconut.match_must_be_total(_coconut_exhaustiveness_field_0)  #419 (line in Coconut source)
                        _coconut.match_unhandled(_coconut_exhaustiveness_field_0)  #419 (line in Coconut source)
                else:  #419 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut.tuple_leftover(_coconut_case_match_to_0, _coconut_case_match_to_0 if not _coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #419 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_0)  #419 (line in Coconut source)

        raise _coconut_MatchError('def combine(pair: (T.Any; T.Any)) -> Either[E, F] = match pair:', _coconut_case_match_to_0)  #419 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(combine, None, lambda: {"_coconut": lambda: _coconut, "T": lambda: T, "Either": lambda: Either, "_coconut_typevar_E_0": lambda: _coconut_typevar_E_0, "_coconut_typevar_F_0": lambda: _coconut_typevar_F_0})  #419 (line in Coconut source)


    return _coconut_tail_call_of(toBipartiteWith)(combine, _AM.box(fromBipartite(x), fromBipartite(y)))  #425 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(boxWith)  #406 (line in Coconut source)


def consistent(g: AdjacencyMap[T.Any, T.Any]) -> bool:  #428 (line in Coconut source)
    """consistent :: (Ord a, Ord b) => AdjacencyMap a b -> Bool -- whether both maps have the same edges"""  #429 (line in Coconut source)
    return edgeSet(g) == _coconut.frozenset([*((x, y) for y, x in edgeList(swap(g)))])  #430 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(consistent)  #428 (line in Coconut source)


__all__ = [  #433 (line in Coconut source)
    "AdjacencyMap",  #434 (line in Coconut source)
    "empty",  #435 (line in Coconut source)
    "leftVertex",  #436 (line in Coconut source)
    "rightVertex",  #437 (line in Coconut source)
    "vertex",  #438 (line in Coconut source)
    "edge",  #439 (line in Coconut source)
    "overlay",  #440 (line in Coconut source)
    "connect",  #441 (line in Coconut source)
    "vertices",  #442 (line in Coconut source)
    "edges",  #443 (line in Coconut source)
    "overlays",  #444 (line in Coconut source)
    "connects",  #445 (line in Coconut source)
    "swap",  #446 (line in Coconut source)
    "toBipartite",  #447 (line in Coconut source)
    "toBipartiteWith",  #448 (line in Coconut source)
    "fromBipartite",  #449 (line in Coconut source)
    "fromBipartiteWith",  #450 (line in Coconut source)
    "isEmpty",  #451 (line in Coconut source)
    "hasLeftVertex",  #452 (line in Coconut source)
    "hasRightVertex",  #453 (line in Coconut source)
    "hasVertex",  #454 (line in Coconut source)
    "hasEdge",  #455 (line in Coconut source)
    "leftVertexCount",  #456 (line in Coconut source)
    "rightVertexCount",  #457 (line in Coconut source)
    "vertexCount",  #458 (line in Coconut source)
    "edgeCount",  #459 (line in Coconut source)
    "leftVertexList",  #460 (line in Coconut source)
    "rightVertexList",  #461 (line in Coconut source)
    "vertexList",  #462 (line in Coconut source)
    "edgeList",  #463 (line in Coconut source)
    "leftVertexSet",  #464 (line in Coconut source)
    "rightVertexSet",  #465 (line in Coconut source)
    "vertexSet",  #466 (line in Coconut source)
    "edgeSet",  #467 (line in Coconut source)
    "leftAdjacencyList",  #468 (line in Coconut source)
    "rightAdjacencyList",  #469 (line in Coconut source)
    "evenList",  #470 (line in Coconut source)
    "oddList",  #471 (line in Coconut source)
    "path",  #472 (line in Coconut source)
    "circuit",  #473 (line in Coconut source)
    "biclique",  #474 (line in Coconut source)
    "star",  #475 (line in Coconut source)
    "stars",  #476 (line in Coconut source)
    "mesh",  #477 (line in Coconut source)
    "removeLeftVertex",  #478 (line in Coconut source)
    "removeRightVertex",  #479 (line in Coconut source)
    "removeEdge",  #480 (line in Coconut source)
    "bimap",  #481 (line in Coconut source)
    "box",  #482 (line in Coconut source)
    "boxWith",  #483 (line in Coconut source)
    "consistent"]  #484 (line in Coconut source)
