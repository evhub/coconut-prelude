#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x78633a4f

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../prelude-source/Algebra/Graph/Labelled/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Algebra.Graph.Labelled (from the algebraic-graphs package): graphs as
expressions, whose edges have labels.

    trip = overlays(["London" -< distance(1) >- "Paris", "Paris" -< distance(2) >- "Rome"])
    edgeLabel("London", "Rome", closure(trip)) == distance(3)

There's only one operation, connect, which puts two graphs together and adds
edges with some label from everything in the first to everything in the
second. Labels are values of a Monoid, whose mempty means that there's no
edge, so connect with it is overlay. See Algebra.Graph.Label for some.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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



if TYPE_CHECKING:  #14 (line in Coconut source)
    import typing as T  #14 (line in Coconut source)
else:  #14 (line in Coconut source)
    try:  #14 (line in Coconut source)
        T = _coconut.typing  #14 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #14 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #14 (line in Coconut source)

from prelude.base.classes import asTypeOf  #16 (line in Coconut source)
from prelude.base.classes import mappend  #16 (line in Coconut source)
from prelude.base.classes import mempty  #16 (line in Coconut source)
from prelude.base.types import Just  #17 (line in Coconut source)
from prelude.base.types import Maybe  #17 (line in Coconut source)
from prelude.base.types import nothing  #17 (line in Coconut source)
from prelude.Algebra.Graph.Internal import Algebraic  #18 (line in Coconut source)
from prelude.Algebra.Graph.Internal import foldNodes  #18 (line in Coconut source)
from prelude.Algebra.Graph.Internal import ordered  #18 (line in Coconut source)
from prelude.Algebra.Graph.Label import Any  #19 (line in Coconut source)
from prelude.Algebra.Graph.Label import Distance  #19 (line in Coconut source)
from prelude.Algebra.Graph.Label import Label  #19 (line in Coconut source)
from prelude.Algebra.Graph.Label import one  #19 (line in Coconut source)
from prelude.Algebra.Graph.Labelled.AdjacencyMap import _From  #20 (line in Coconut source)
from prelude.Algebra.Graph.Labelled.AdjacencyMap import _is_zero  #20 (line in Coconut source)
from prelude.Algebra.Graph.Labelled.AdjacencyMap import _coconut_op_U2d_U3c  #20 (line in Coconut source)
import prelude.Algebra.Graph.Labelled.AdjacencyMap as _AM  #21 (line in Coconut source)


_coconut_typevar_E_0 = _coconut.typing.TypeVar("_coconut_typevar_E_0", infer_variance=True)  #24 (line in Coconut source)
_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #24 (line in Coconut source)
if TYPE_CHECKING:  #24 (line in Coconut source)
    class _coconut_type_first_Graph(_coconut.type_first['Graph']): pass  # pyright: ignore[reportMissingTypeArgument]  #24 (line in Coconut source)
class _coconut_union_Graph(_coconut.union_base, Algebraic, _coconut.typing.Generic[_coconut_typevar_E_0, _coconut_typevar_A_0]):  #24 (line in Coconut source)
    """
    data Graph e a = Empty | Vertex a | Connect e (Graph e a) (Graph e a)
    """  #27 (line in Coconut source)
    __slots__ = ()  #24 (line in Coconut source)
    if TYPE_CHECKING:  #24 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_Graph[_coconut.typing.Any, _coconut.typing.Any]], ...]]'  #24 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Graph[_coconut.typing.Any, _coconut.typing.Any]]]'  #24 (line in Coconut source)
    else:  #24 (line in Coconut source)
        _coconut_union_variants = ('Empty', 'Vertex', 'Connect')  #24 (line in Coconut source)

    def __overlay__(self: _coconut.typing.Union[Empty[_coconut_typevar_E_0, _coconut_typevar_A_0], Vertex[_coconut_typevar_E_0, _coconut_typevar_A_0], Connect[_coconut_typevar_E_0, _coconut_typevar_A_0]], other: T.Any) -> T.Any:  # pyright: ignore[reportGeneralTypeIssues]  #33 (line in Coconut source)
        return Connect(mempty, self, other)  #33 (line in Coconut source)


    def __connect__(self: _coconut.typing.Union[Empty[_coconut_typevar_E_0, _coconut_typevar_A_0], Vertex[_coconut_typevar_E_0, _coconut_typevar_A_0], Connect[_coconut_typevar_E_0, _coconut_typevar_A_0]], other: T.Any) -> T.Any:  # pyright: ignore[reportGeneralTypeIssues]  #35 (line in Coconut source)
        return Connect(one, self, other)  #35 (line in Coconut source)


    @staticmethod  #37 (line in Coconut source)
    def __vertex__(x: T.Any) -> T.Any:  #38 (line in Coconut source)
        return Vertex(x)  #38 (line in Coconut source)


    @staticmethod  #40 (line in Coconut source)
    def __mempty__() -> T.Any:  #41 (line in Coconut source)
        return Empty()  #41 (line in Coconut source)


    @_coconut_tco  #43 (line in Coconut source)
    def __toAdjacencyMap__(self: _coconut.typing.Union[Empty[_coconut_typevar_E_0, _coconut_typevar_A_0], Vertex[_coconut_typevar_E_0, _coconut_typevar_A_0], Connect[_coconut_typevar_E_0, _coconut_typevar_A_0]]) -> T.Any:  # pyright: ignore[reportGeneralTypeIssues]  #43 (line in Coconut source)
        return _coconut_tail_call_of(_AM.skeleton)(toAdjacencyMap(self))  #43 (line in Coconut source)


    def __eq__(self: _coconut.typing.Union[Empty[_coconut_typevar_E_0, _coconut_typevar_A_0], Vertex[_coconut_typevar_E_0, _coconut_typevar_A_0], Connect[_coconut_typevar_E_0, _coconut_typevar_A_0]], other: object) -> bool:  # pyright: ignore[reportGeneralTypeIssues]  #45 (line in Coconut source)
        return (_coconut.isinstance)(other, Graph) and toAdjacencyMap(self) == toAdjacencyMap(other)  # type: ignore  #46 (line in Coconut source)


    def __ne__(self: _coconut.typing.Union[Empty[_coconut_typevar_E_0, _coconut_typevar_A_0], Vertex[_coconut_typevar_E_0, _coconut_typevar_A_0], Connect[_coconut_typevar_E_0, _coconut_typevar_A_0]], other: object) -> bool:  # pyright: ignore[reportGeneralTypeIssues]  #48 (line in Coconut source)
        return not self == other  #48 (line in Coconut source)


    def __hash__(self: _coconut.typing.Union[Empty[_coconut_typevar_E_0, _coconut_typevar_A_0], Vertex[_coconut_typevar_E_0, _coconut_typevar_A_0], Connect[_coconut_typevar_E_0, _coconut_typevar_A_0]]) -> int:  # pyright: ignore[reportGeneralTypeIssues]  #50 (line in Coconut source)
        return hash(toAdjacencyMap(self))  #50 (line in Coconut source)


    @_coconut_tco  #52 (line in Coconut source)
    def __orderKey__(self: _coconut.typing.Union[Empty[_coconut_typevar_E_0, _coconut_typevar_A_0], Vertex[_coconut_typevar_E_0, _coconut_typevar_A_0], Connect[_coconut_typevar_E_0, _coconut_typevar_A_0]]) -> T.Any:  # pyright: ignore[reportGeneralTypeIssues]  #52 (line in Coconut source)
        return _coconut_tail_call_of(toAdjacencyMap(self).__orderKey__)()  #52 (line in Coconut source)


    @_coconut_tco  #54 (line in Coconut source)
    def __fmap__(self: _coconut.typing.Union[Empty[_coconut_typevar_E_0, _coconut_typevar_A_0], Vertex[_coconut_typevar_E_0, _coconut_typevar_A_0], Connect[_coconut_typevar_E_0, _coconut_typevar_A_0]], func: T.Any) -> T.Any:  # pyright: ignore[reportGeneralTypeIssues]  #54 (line in Coconut source)
        return _coconut_tail_call_of(foldg)(  #54 (line in Coconut source)
            Empty(), _coconut_base_compose(func, (Vertex, 0, False)), Connect, self)  #55 (line in Coconut source)


    @_coconut_tco  #58 (line in Coconut source)
    def __bimap__(self: _coconut.typing.Union[Empty[_coconut_typevar_E_0, _coconut_typevar_A_0], Vertex[_coconut_typevar_E_0, _coconut_typevar_A_0], Connect[_coconut_typevar_E_0, _coconut_typevar_A_0]], func: T.Any, g: T.Any) -> T.Any:  # pyright: ignore[reportGeneralTypeIssues]  #58 (line in Coconut source)
        return _coconut_tail_call_of(foldg)(empty, _coconut_base_compose(g, (Vertex, 0, False)), lambda e, x, y: Connect(func(e), x, y), self)  #59 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #24 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Graph = _coconut.class_named(_coconut_py_str('Graph'))(_coconut_union_Graph)  #24 (line in Coconut source)
class Empty(_coconut_union_Graph[_coconut_typevar_E_0, _coconut_typevar_A_0], _coconut.collections.namedtuple("Empty", ()), _coconut.union_variant, Algebraic):  #28 (line in Coconut source)
    __slots__ = ()  #28 (line in Coconut source)
    _coconut_is_data = True  #28 (line in Coconut source)
    __match_args__ = ()  #28 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #28 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #28 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #28 (line in Coconut source)
    if not TYPE_CHECKING:  #28 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #28 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #28 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #28 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #28 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #28 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #28 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #28 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #28 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #28 (line in Coconut source)
        __iter_getitem__ = None  #28 (line in Coconut source)

if TYPE_CHECKING:  #29 (line in Coconut source)
    class _coconut_data_tuple_Vertex(_coconut.typing.Tuple['_coconut_typevar_A_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_E_0, _coconut_typevar_A_0]):  #29 (line in Coconut source)
        pass  #29 (line in Coconut source)
    class _coconut_data_fields_Vertex(_coconut_type_first_Graph, _coconut_data_tuple_Vertex[_coconut_typevar_E_0, _coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_E_0, _coconut_typevar_A_0]):  #29 (line in Coconut source)
        __match_args__ = ('x',)  #29 (line in Coconut source)
        def __new__(cls, x: '_coconut_typevar_A_0') -> 'Vertex[_coconut.typing.Any, _coconut_typevar_A_0]':  #29 (line in Coconut source)
            raise _coconut.NotImplementedError()  #29 (line in Coconut source)
        @_coconut.property  #29 (line in Coconut source)
        def x(self) -> '_coconut_typevar_A_0':  #29 (line in Coconut source)
            raise _coconut.NotImplementedError()  #29 (line in Coconut source)
else:  #29 (line in Coconut source)
    class _coconut_data_fields_Vertex(_coconut.NamedTuple("Vertex", [("x", '_coconut_typevar_A_0')]), _coconut.typing.Generic[_coconut_typevar_E_0, _coconut_typevar_A_0]):  #29 (line in Coconut source)
        __slots__ = ()  #29 (line in Coconut source)
class Vertex(_coconut_union_Graph[_coconut_typevar_E_0, _coconut_typevar_A_0], _coconut_data_fields_Vertex[_coconut_typevar_E_0, _coconut_typevar_A_0], _coconut.union_variant, Algebraic):  #29 (line in Coconut source)
    __slots__ = ()  #29 (line in Coconut source)
    _coconut_is_data = True  #29 (line in Coconut source)
    __match_args__ = ('x',)  #29 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #29 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #29 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #29 (line in Coconut source)
    if not TYPE_CHECKING:  #29 (line in Coconut source)
        x: _coconut_typevar_A_0  #29 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #29 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #29 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #29 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #29 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #29 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #29 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #29 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #29 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #29 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #29 (line in Coconut source)
        __iter_getitem__ = None  #29 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #29 (line in Coconut source)
if TYPE_CHECKING:  #30 (line in Coconut source)
    class _coconut_data_tuple_Connect(_coconut.typing.Tuple['_coconut_typevar_E_0', 'Graph[_coconut_typevar_E_0, _coconut_typevar_A_0]', 'Graph[_coconut_typevar_E_0, _coconut_typevar_A_0]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_E_0, _coconut_typevar_A_0]):  #30 (line in Coconut source)
        pass  #30 (line in Coconut source)
    class _coconut_data_fields_Connect(_coconut_type_first_Graph, _coconut_data_tuple_Connect[_coconut_typevar_E_0, _coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_E_0, _coconut_typevar_A_0]):  #30 (line in Coconut source)
        __match_args__ = ('label', 'first', 'second')  #30 (line in Coconut source)
        def __new__(cls, label: '_coconut_typevar_E_0', first: 'Graph[_coconut_typevar_E_0, _coconut_typevar_A_0]', second: 'Graph[_coconut_typevar_E_0, _coconut_typevar_A_0]'):  #30 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #30 (line in Coconut source)
        @_coconut.property  #30 (line in Coconut source)
        def label(self) -> '_coconut_typevar_E_0':  #30 (line in Coconut source)
            raise _coconut.NotImplementedError()  #30 (line in Coconut source)
        @_coconut.property  #30 (line in Coconut source)
        def first(self) -> 'Graph[_coconut_typevar_E_0, _coconut_typevar_A_0]':  #30 (line in Coconut source)
            raise _coconut.NotImplementedError()  #30 (line in Coconut source)
        @_coconut.property  #30 (line in Coconut source)
        def second(self) -> 'Graph[_coconut_typevar_E_0, _coconut_typevar_A_0]':  #30 (line in Coconut source)
            raise _coconut.NotImplementedError()  #30 (line in Coconut source)
else:  #30 (line in Coconut source)
    class _coconut_data_fields_Connect(_coconut.NamedTuple("Connect", [("label", '_coconut_typevar_E_0'), ("first", 'Graph[_coconut_typevar_E_0, _coconut_typevar_A_0]'), ("second", 'Graph[_coconut_typevar_E_0, _coconut_typevar_A_0]')]), _coconut.typing.Generic[_coconut_typevar_E_0, _coconut_typevar_A_0]):  #30 (line in Coconut source)
        __slots__ = ()  #30 (line in Coconut source)
class Connect(_coconut_union_Graph[_coconut_typevar_E_0, _coconut_typevar_A_0], _coconut_data_fields_Connect[_coconut_typevar_E_0, _coconut_typevar_A_0], _coconut.union_variant, Algebraic):  #30 (line in Coconut source)
    __slots__ = ()  #30 (line in Coconut source)
    _coconut_is_data = True  #30 (line in Coconut source)
    __match_args__ = ('label', 'first', 'second')  #30 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #30 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #30 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #30 (line in Coconut source)
    if not TYPE_CHECKING:  #30 (line in Coconut source)
        label: _coconut_typevar_E_0  #30 (line in Coconut source)
        first: Graph[_coconut_typevar_E_0, _coconut_typevar_A_0]  #30 (line in Coconut source)
        second: Graph[_coconut_typevar_E_0, _coconut_typevar_A_0]  #30 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #30 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #30 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #30 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #30 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #30 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #30 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (label, first, second,) = _coconut.data_field_getters(3)  #30 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #30 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #30 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #30 (line in Coconut source)
        __iter_getitem__ = None  #30 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('label', 'first', 'second'))  #30 (line in Coconut source)

if TYPE_CHECKING:  #24 (line in Coconut source)
    _coconut_never_type_Graph: _coconut.typing.TypeAlias = _coconut.Annotated[_coconut.typing.NoReturn, _coconut.type_first['_coconut.typing.Tuple[_coconut_data_tuple_Vertex[_coconut.typing.Any, _coconut.typing.Any], _coconut_data_tuple_Connect[_coconut.typing.Any, _coconut.typing.Any]]']]  # pyright: ignore[reportMissingTypeArgument]  #24 (line in Coconut source)
    Graph: _coconut.typing.TypeAlias = _coconut.typing.Union[_coconut_never_type_Graph, Empty[_coconut_typevar_E_0, _coconut_typevar_A_0], Vertex[_coconut_typevar_E_0, _coconut_typevar_A_0], Connect[_coconut_typevar_E_0, _coconut_typevar_A_0]]  #24 (line in Coconut source)
else:  #24 (line in Coconut source)
    _coconut_union_Graph.__union_variants__ = (Empty, Vertex, Connect)  #24 (line in Coconut source)
    _coconut_union_Graph.__union__ = _coconut_union_Graph  #24 (line in Coconut source)
    Graph = _coconut_union_Graph  #24 (line in Coconut source)

consume(map(ordered, (Empty, Vertex, Connect)))  #62 (line in Coconut source)


#: type UnlabelledGraph a = Graph Any a
_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #66 (line in Coconut source)
if TYPE_CHECKING:  #66 (line in Coconut source)
    UnlabelledGraph = _coconut.TypeAliasType("UnlabelledGraph", 'Graph[Any, _coconut_typevar_A_1]', type_params=(_coconut_typevar_A_1,))  # type: _coconut.typing.TypeAlias  #66 (line in Coconut source)
else:  #66 (line in Coconut source)
    UnlabelledGraph = _coconut_type_alias('UnlabelledGraph', 'Graph[Any, _coconut_typevar_A_1]', _coconut.globals(), None, None, (_coconut_typevar_A_1,))  #66 (line in Coconut source)


#: type Automaton a s = Graph (RegularExpression a) s -- with states s, and letters a
_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #69 (line in Coconut source)
_coconut_typevar_S_0 = _coconut.typing.TypeVar("_coconut_typevar_S_0", infer_variance=True)  #69 (line in Coconut source)
if TYPE_CHECKING:  #69 (line in Coconut source)
    Automaton = _coconut.TypeAliasType("Automaton", 'Graph[Label[_coconut_typevar_A_2], _coconut_typevar_S_0]', type_params=(_coconut_typevar_A_2, _coconut_typevar_S_0,))  # type: _coconut.typing.TypeAlias  #69 (line in Coconut source)
else:  #69 (line in Coconut source)
    Automaton = _coconut_type_alias('Automaton', 'Graph[Label[_coconut_typevar_A_2], _coconut_typevar_S_0]', _coconut.globals(), None, None, (_coconut_typevar_A_2, _coconut_typevar_S_0,))  #69 (line in Coconut source)


#: type Network e a = Graph (Distance e) a
_coconut_typevar_E_1 = _coconut.typing.TypeVar("_coconut_typevar_E_1", infer_variance=True)  #72 (line in Coconut source)
_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #72 (line in Coconut source)
if TYPE_CHECKING:  #72 (line in Coconut source)
    Network = _coconut.TypeAliasType("Network", 'Graph[Distance[_coconut_typevar_E_1], _coconut_typevar_A_3]', type_params=(_coconut_typevar_E_1, _coconut_typevar_A_3,))  # type: _coconut.typing.TypeAlias  #72 (line in Coconut source)
else:  #72 (line in Coconut source)
    Network = _coconut_type_alias('Network', 'Graph[Distance[_coconut_typevar_E_1], _coconut_typevar_A_3]', _coconut.globals(), None, None, (_coconut_typevar_E_1, _coconut_typevar_A_3,))  #72 (line in Coconut source)



_coconut_typevar_E_2 = _coconut.typing.TypeVar("_coconut_typevar_E_2", infer_variance=True)  #75 (line in Coconut source)
_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #75 (line in Coconut source)
_coconut_typevar_R_0 = _coconut.typing.TypeVar("_coconut_typevar_R_0", infer_variance=True)  #75 (line in Coconut source)

@_coconut_tco  #79 (line in Coconut source)
def foldg(e: _coconut_typevar_R_0, v: _coconut.typing.Callable[[_coconut_typevar_A_4], _coconut_typevar_R_0], c: _coconut.typing.Callable[[_coconut_typevar_E_2, _coconut_typevar_R_0, _coconut_typevar_R_0], _coconut_typevar_R_0], g: Graph[_coconut_typevar_E_2, _coconut_typevar_A_4]) -> _coconut_typevar_R_0:  #75 (line in Coconut source)
    """
    foldg :: b -> (a -> b) -> (e -> b -> b -> b) -> Graph e a -> b
    -- replaces Empty, Vertex, and Connect by these, without using the stack
    """  #79 (line in Coconut source)

    @_coconut_tco  #81 (line in Coconut source)
    def combine(node: Graph[_coconut_typevar_E_2, _coconut_typevar_A_4], results: _coconut.typing.Sequence[_coconut_typevar_R_0]) -> _coconut_typevar_R_0:  #81 (line in Coconut source)
        _coconut_case_match_to_0 = node  #81 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #82 (line in Coconut source)
        if TYPE_CHECKING:  #82 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #82 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Empty):  #82 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_data_fields(_coconut_case_match_to_0, Empty, 'Empty', 0)  #82 (line in Coconut source)
            if _coconut_match_temp_0 is not None:  #82 (line in Coconut source)
                _coconut_case_match_check_0 = True  #82 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #82 (line in Coconut source)
            return e  #82 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #83 (line in Coconut source)
            if TYPE_CHECKING:  #83 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #83 (line in Coconut source)
                _coconut_match_set_name_x = _coconut.unmatched  #83 (line in Coconut source)
                x = _coconut.unmatched  #83 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Vertex):  #83 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_data_fields(_coconut_case_match_to_0, Vertex, 'Vertex', 1)  #83 (line in Coconut source)
                if _coconut_match_temp_1 is not None:  #83 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_1[0]  #83 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #83 (line in Coconut source)
            if _coconut_case_match_check_0:  #83 (line in Coconut source)
                x = _coconut_match_set_name_x  #83 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #83 (line in Coconut source)
                return _coconut_tail_call_of(v)(x)  #83 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #84 (line in Coconut source)
            if TYPE_CHECKING:  #84 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #84 (line in Coconut source)
                _coconut_match_set_name_label = _coconut.unmatched  #84 (line in Coconut source)
                label = _coconut.unmatched  #84 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Connect):  #84 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_data_fields(_coconut_case_match_to_0, Connect, 'Connect', 3)  #84 (line in Coconut source)
                if _coconut_match_temp_2 is not None:  #84 (line in Coconut source)
                    _coconut_match_set_name_label = _coconut_match_temp_2[0]  #84 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #84 (line in Coconut source)
            if _coconut_case_match_check_0:  #84 (line in Coconut source)
                label = _coconut_match_set_name_label  #84 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #84 (line in Coconut source)
                return _coconut_tail_call_of(c)(label, *results)  #84 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #81 (line in Coconut source)
            if TYPE_CHECKING:  #81 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #81 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_0, Empty) or _coconut.isinstance(_coconut_case_match_to_0, Vertex) or _coconut.isinstance(_coconut_case_match_to_0, Connect):  #81 (line in Coconut source)
                    _coconut.match_already_handled()  #81 (line in Coconut source)
                else:  #81 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_0)  #81 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_0)  #81 (line in Coconut source)

        raise _coconut_MatchError('def combine(node: Graph[E, A], results: R[]) -> R = match node:', _coconut_case_match_to_0)  #81 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(combine, None, lambda: {"Graph": lambda: Graph, "_coconut_typevar_E_2": lambda: _coconut_typevar_E_2, "_coconut_typevar_A_4": lambda: _coconut_typevar_A_4, "_coconut": lambda: _coconut, "_coconut_typevar_R_0": lambda: _coconut_typevar_R_0})  #81 (line in Coconut source)


    return _coconut_tail_call_of(foldNodes)(  #86 (line in Coconut source)
        lambda node: (node.first, node.second) if (_coconut.isinstance)(node, Connect) else (),  #87 (line in Coconut source)
        combine,  #88 (line in Coconut source)
        g)  #89 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldg)  #75 (line in Coconut source)


@_coconut_tco  #93 (line in Coconut source)
def buildg(  #93 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any, _coconut.typing.Callable[[T.Any], T.Any], _coconut.typing.Callable[[T.Any, T.Any, T.Any], T.Any]], T.Any]  #94 (line in Coconut source)
    ) -> Graph[T.Any, T.Any]:  #95 (line in Coconut source)
    """buildg :: (forall r. r -> (a -> r) -> (e -> r -> r -> r) -> r) -> Graph e a"""  #96 (line in Coconut source)
    return _coconut_tail_call_of(func)(Empty(), Vertex, Connect)  #97 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(buildg)  #93 (line in Coconut source)


_coconut_typevar_E_3 = _coconut.typing.TypeVar("_coconut_typevar_E_3", infer_variance=True)  #100 (line in Coconut source)
_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #100 (line in Coconut source)

@_coconut_tco  #101 (line in Coconut source)
def toAdjacencyMap(g: Graph[_coconut_typevar_E_3, _coconut_typevar_A_5]) -> _AM.AdjacencyMap[_coconut_typevar_E_3, _coconut_typevar_A_5]:  #100 (line in Coconut source)
    """toAdjacencyMap :: (Eq e, Monoid e, Ord a) => Graph e a -> AM.AdjacencyMap e a"""  #101 (line in Coconut source)
    return _coconut_tail_call_of(foldg)(_AM.empty, _AM.vertex, _AM.connect, g)  #102 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toAdjacencyMap)  #100 (line in Coconut source)


_coconut_typevar_E_4 = _coconut.typing.TypeVar("_coconut_typevar_E_4", infer_variance=True)  #105 (line in Coconut source)
_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #105 (line in Coconut source)

@_coconut_tco  #106 (line in Coconut source)
def fromAdjacencyMap(g: _AM.AdjacencyMap[_coconut_typevar_E_4, _coconut_typevar_A_6]) -> Graph[_coconut_typevar_E_4, _coconut_typevar_A_6]:  #105 (line in Coconut source)
    """fromAdjacencyMap :: Monoid e => AM.AdjacencyMap e a -> Graph e a"""  #106 (line in Coconut source)
    return _coconut_tail_call_of(overlays)(  #107 (line in Coconut source)
        (overlay(vertex(x), edges(((e, x, y) for y, e in ys.items())))  #108 (line in Coconut source)
        for x, ys in g.adjacencyMap.items()))  #109 (line in Coconut source)


#: empty :: Graph e a
if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromAdjacencyMap)  #105 (line in Coconut source)


empty: Graph[T.Any, T.Any] = Empty()  #114 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #114 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #117 (line in Coconut source)

def vertex(x: _coconut_typevar_A_7) -> Graph[T.Any, _coconut_typevar_A_7]:  #117 (line in Coconut source)
    """vertex :: a -> Graph e a"""  #118 (line in Coconut source)
    return Vertex(x)  #119 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vertex)  #117 (line in Coconut source)


_coconut_typevar_E_5 = _coconut.typing.TypeVar("_coconut_typevar_E_5", infer_variance=True)  #122 (line in Coconut source)
_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #122 (line in Coconut source)

def edge(e: _coconut_typevar_E_5, x: _coconut_typevar_A_8, y: _coconut_typevar_A_8) -> Graph[_coconut_typevar_E_5, _coconut_typevar_A_8]:  #122 (line in Coconut source)
    """edge :: e -> a -> a -> Graph e a"""  #123 (line in Coconut source)
    return Connect(e, Vertex(x), Vertex(y))  #124 (line in Coconut source)




if not TYPE_CHECKING: _coconut_lazy_annotate_def(edge)  #122 (line in Coconut source)


_coconut_typevar_E_6 = _coconut.typing.TypeVar("_coconut_typevar_E_6", infer_variance=True)  #130 (line in Coconut source)
_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #130 (line in Coconut source)

@_coconut_tco  #131 (line in Coconut source)
def _coconut_op_U3e_U2d(start: _From[_coconut_typevar_E_6, _coconut_typevar_A_9], y: _coconut_typevar_A_9) -> Graph[_coconut_typevar_E_6, _coconut_typevar_A_9]:  #130 (line in Coconut source)
    """(>-) :: (a, e) -> a -> Graph e a -- as in x -< e >- y, the edge of label e from x to y"""  #131 (line in Coconut source)
    return _coconut_tail_call_of(edge)(start.e, start.x, y)  #132 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3e_U2d)  #130 (line in Coconut source)


_coconut_typevar_E_7 = _coconut.typing.TypeVar("_coconut_typevar_E_7", infer_variance=True)  #135 (line in Coconut source)
_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #135 (line in Coconut source)

def overlay(x: Graph[_coconut_typevar_E_7, _coconut_typevar_A_10], y: Graph[_coconut_typevar_E_7, _coconut_typevar_A_10]) -> Graph[_coconut_typevar_E_7, _coconut_typevar_A_10]:  #135 (line in Coconut source)
    """overlay :: Monoid e => Graph e a -> Graph e a -> Graph e a"""  #136 (line in Coconut source)
    return Connect(mempty, x, y)  #137 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(overlay)  #135 (line in Coconut source)


_coconut_typevar_E_8 = _coconut.typing.TypeVar("_coconut_typevar_E_8", infer_variance=True)  #140 (line in Coconut source)
_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #140 (line in Coconut source)

def connect(e: _coconut_typevar_E_8, x: Graph[_coconut_typevar_E_8, _coconut_typevar_A_11], y: Graph[_coconut_typevar_E_8, _coconut_typevar_A_11]) -> Graph[_coconut_typevar_E_8, _coconut_typevar_A_11]:  #140 (line in Coconut source)
    """connect :: e -> Graph e a -> Graph e a -> Graph e a"""  #141 (line in Coconut source)
    return Connect(e, x, y)  #142 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(connect)  #140 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #145 (line in Coconut source)

@_coconut_tco  #146 (line in Coconut source)
def vertices(xs: _coconut.typing.Iterable[_coconut_typevar_A_12]) -> Graph[T.Any, _coconut_typevar_A_12]:  #145 (line in Coconut source)
    """vertices :: Monoid e => [a] -> Graph e a"""  #146 (line in Coconut source)
    return _coconut_tail_call_of(overlays)(map(Vertex, xs))  #147 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vertices)  #145 (line in Coconut source)


_coconut_typevar_E_9 = _coconut.typing.TypeVar("_coconut_typevar_E_9", infer_variance=True)  #150 (line in Coconut source)
_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #150 (line in Coconut source)

@_coconut_tco  #151 (line in Coconut source)
def edges(xs: _coconut.typing.Iterable[(_coconut.typing.Tuple[_coconut_typevar_E_9, _coconut_typevar_A_13, _coconut_typevar_A_13])]) -> Graph[_coconut_typevar_E_9, _coconut_typevar_A_13]:  #150 (line in Coconut source)
    """edges :: Monoid e => [(e, a, a)] -> Graph e a"""  #151 (line in Coconut source)
    return _coconut_tail_call_of(overlays)(starmap(edge, xs))  #152 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(edges)  #150 (line in Coconut source)


_coconut_typevar_E_10 = _coconut.typing.TypeVar("_coconut_typevar_E_10", infer_variance=True)  #155 (line in Coconut source)
_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #155 (line in Coconut source)

def overlays(graphs: _coconut.typing.Iterable[Graph[_coconut_typevar_E_10, _coconut_typevar_A_14]]) -> Graph[_coconut_typevar_E_10, _coconut_typevar_A_14]:  #155 (line in Coconut source)
    """overlays :: Monoid e => [Graph e a] -> Graph e a"""  #156 (line in Coconut source)
    return reduce(lambda below, g: overlay(g, below), reversed(list(graphs)), Empty())  #157 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(overlays)  #155 (line in Coconut source)


_coconut_typevar_E_11 = _coconut.typing.TypeVar("_coconut_typevar_E_11", infer_variance=True)  #160 (line in Coconut source)
_coconut_typevar_A_15 = _coconut.typing.TypeVar("_coconut_typevar_A_15", infer_variance=True)  #160 (line in Coconut source)

def isSubgraphOf(x: Graph[_coconut_typevar_E_11, _coconut_typevar_A_15], y: Graph[_coconut_typevar_E_11, _coconut_typevar_A_15]) -> bool:  #160 (line in Coconut source)
    """isSubgraphOf :: (Eq e, Monoid e, Ord a) => Graph e a -> Graph e a -> Bool"""  #161 (line in Coconut source)
    return overlay(x, y) == y  #162 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isSubgraphOf)  #160 (line in Coconut source)


@_coconut_tco  #165 (line in Coconut source)
def isEmpty(g: Graph[T.Any, T.Any]) -> bool:  #165 (line in Coconut source)
    """isEmpty :: Graph e a -> Bool"""  #166 (line in Coconut source)
    return _coconut_tail_call_of(foldg)(True, const(False), lambda _, x, y: x and y, g)  #167 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isEmpty)  #165 (line in Coconut source)


@_coconut_tco  #170 (line in Coconut source)
def size(g: Graph[T.Any, T.Any]) -> int:  #170 (line in Coconut source)
    """size :: Graph e a -> Int"""  #171 (line in Coconut source)
    return _coconut_tail_call_of(foldg)(1, const(1), lambda _, x, y: x + y, g)  #172 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(size)  #170 (line in Coconut source)


@_coconut_tco  #175 (line in Coconut source)
def hasVertex(x: T.Any, g: Graph[T.Any, T.Any]) -> bool:  #175 (line in Coconut source)
    """hasVertex :: Eq a => a -> Graph e a -> Bool"""  #176 (line in Coconut source)
    return _coconut_tail_call_of(foldg)(False, (_coconut_complex_partial(_coconut.operator.eq, {1: x}, 2, ())), lambda _, x, y: x or y, g)  #177 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hasVertex)  #175 (line in Coconut source)


def hasEdge(x: T.Any, y: T.Any, g: Graph[T.Any, T.Any]) -> bool:  #180 (line in Coconut source)
    """hasEdge :: (Eq e, Monoid e, Ord a) => a -> a -> Graph e a -> Bool"""  #181 (line in Coconut source)
    return not _is_zero(edgeLabel(x, y, g))  #182 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hasEdge)  #180 (line in Coconut source)


_coconut_typevar_E_12 = _coconut.typing.TypeVar("_coconut_typevar_E_12", infer_variance=True)  #185 (line in Coconut source)
_coconut_typevar_A_16 = _coconut.typing.TypeVar("_coconut_typevar_A_16", infer_variance=True)  #185 (line in Coconut source)

def edgeLabel(x: _coconut_typevar_A_16, y: _coconut_typevar_A_16, g: Graph[_coconut_typevar_E_12, _coconut_typevar_A_16]) -> _coconut_typevar_E_12:  #185 (line in Coconut source)
    """edgeLabel :: (Eq a, Monoid e) => a -> a -> Graph e a -> e -- mempty if there's no edge"""  #186 (line in Coconut source)

    def connected(e: T.Any, first: T.Any, second: T.Any) -> T.Any:  #188 (line in Coconut source)
        return (mappend(  #189 (line in Coconut source)
                mappend(first[0], e if first[1] and second[2] else (asTypeOf)(mempty, e)),  #190 (line in Coconut source)
                second[0]),  #191 (line in Coconut source)
            first[1] or second[1],  #193 (line in Coconut source)
            first[2] or second[2])  #194 (line in Coconut source)

    # (the label, and whether there are x and y)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(connected, None, lambda: {"T": lambda: T})  #188 (line in Coconut source)


    return foldg((mempty, False, False), lambda v: (mempty, v == x, v == y), connected, g)[0]  #198 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(edgeLabel)  #185 (line in Coconut source)


_coconut_typevar_A_17 = _coconut.typing.TypeVar("_coconut_typevar_A_17", infer_variance=True)  #201 (line in Coconut source)

def vertexList(g: Graph[T.Any, _coconut_typevar_A_17]) -> T.List[_coconut_typevar_A_17]:  #201 (line in Coconut source)
    """vertexList :: Ord a => Graph e a -> [a]"""  #202 (line in Coconut source)
    return sorted(vertexSet(g))  # type: ignore  #203 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vertexList)  #201 (line in Coconut source)


_coconut_typevar_E_13 = _coconut.typing.TypeVar("_coconut_typevar_E_13", infer_variance=True)  #206 (line in Coconut source)
_coconut_typevar_A_18 = _coconut.typing.TypeVar("_coconut_typevar_A_18", infer_variance=True)  #206 (line in Coconut source)

@_coconut_tco  #207 (line in Coconut source)
def edgeList(g: Graph[_coconut_typevar_E_13, _coconut_typevar_A_18]) -> T.List[(_coconut.typing.Tuple[_coconut_typevar_E_13, _coconut_typevar_A_18, _coconut_typevar_A_18])]:  #206 (line in Coconut source)
    """edgeList :: (Eq e, Monoid e, Ord a) => Graph e a -> [(e, a, a)]"""  #207 (line in Coconut source)
    return _coconut_tail_call_of(_AM.edgeList)(toAdjacencyMap(g))  #208 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(edgeList)  #206 (line in Coconut source)


_coconut_typevar_A_19 = _coconut.typing.TypeVar("_coconut_typevar_A_19", infer_variance=True)  #211 (line in Coconut source)

@_coconut_tco  #212 (line in Coconut source)
def vertexSet(g: Graph[T.Any, _coconut_typevar_A_19]) -> T.FrozenSet[_coconut_typevar_A_19]:  #211 (line in Coconut source)
    """vertexSet :: Ord a => Graph e a -> Set a"""  #212 (line in Coconut source)
    return _coconut_tail_call_of(_AM.vertexSet)(toAdjacencyMap(g))  #213 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vertexSet)  #211 (line in Coconut source)


_coconut_typevar_E_14 = _coconut.typing.TypeVar("_coconut_typevar_E_14", infer_variance=True)  #216 (line in Coconut source)
_coconut_typevar_A_20 = _coconut.typing.TypeVar("_coconut_typevar_A_20", infer_variance=True)  #216 (line in Coconut source)

@_coconut_tco  #217 (line in Coconut source)
def edgeSet(g: Graph[_coconut_typevar_E_14, _coconut_typevar_A_20]) -> T.FrozenSet[(_coconut.typing.Tuple[_coconut_typevar_E_14, _coconut_typevar_A_20, _coconut_typevar_A_20])]:  #216 (line in Coconut source)
    """edgeSet :: (Eq e, Monoid e, Ord a) => Graph e a -> Set (e, a, a)"""  #217 (line in Coconut source)
    return _coconut_tail_call_of(_AM.edgeSet)(toAdjacencyMap(g))  #218 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(edgeSet)  #216 (line in Coconut source)


_coconut_typevar_E_15 = _coconut.typing.TypeVar("_coconut_typevar_E_15", infer_variance=True)  #221 (line in Coconut source)
_coconut_typevar_A_21 = _coconut.typing.TypeVar("_coconut_typevar_A_21", infer_variance=True)  #221 (line in Coconut source)

@_coconut_tco  #222 (line in Coconut source)
def removeVertex(x: _coconut_typevar_A_21, g: Graph[_coconut_typevar_E_15, _coconut_typevar_A_21]) -> Graph[_coconut_typevar_E_15, _coconut_typevar_A_21]:  #221 (line in Coconut source)
    """removeVertex :: Eq a => a -> Graph e a -> Graph e a"""  #222 (line in Coconut source)
    return _coconut_tail_call_of(induce)((_coconut_complex_partial(_coconut.operator.ne, {1: x}, 2, ())), g)  #223 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(removeVertex)  #221 (line in Coconut source)


_coconut_typevar_E_16 = _coconut.typing.TypeVar("_coconut_typevar_E_16", infer_variance=True)  #226 (line in Coconut source)
_coconut_typevar_A_22 = _coconut.typing.TypeVar("_coconut_typevar_A_22", infer_variance=True)  #226 (line in Coconut source)

@_coconut_tco  #227 (line in Coconut source)
def removeEdge(x: _coconut_typevar_A_22, y: _coconut_typevar_A_22, g: Graph[_coconut_typevar_E_16, _coconut_typevar_A_22]) -> Graph[_coconut_typevar_E_16, _coconut_typevar_A_22]:  #226 (line in Coconut source)
    """removeEdge :: (Eq a, Eq e, Monoid e) => a -> a -> Graph e a -> Graph e a"""  #227 (line in Coconut source)
    _coconut_case_match_to_1 = context((_coconut_complex_partial(_coconut.operator.eq, {1: x}, 2, ())), g)  #228 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #229 (line in Coconut source)
    if TYPE_CHECKING:  #229 (line in Coconut source)
        _coconut_match_set_name_before = _coconut.unmatched  #229 (line in Coconut source)
        _coconut_match_set_name_after = _coconut.unmatched  #229 (line in Coconut source)
        before = _coconut.unmatched  #229 (line in Coconut source)
        after = _coconut.unmatched  #229 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #229 (line in Coconut source)
        _coconut_match_temp_3 = _coconut_match_fields(_coconut_case_match_to_1, Just, 'Just', 1)  # type: _coconut_matched_fields  #229 (line in Coconut source)
        if _coconut_match_temp_3 is not None:  #229 (line in Coconut source)
            _coconut_match_temp_4 = _coconut_match_temp_3[0]  #229 (line in Coconut source)
            if _coconut.isinstance(_coconut_match_temp_4, Context):  #229 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, Context, 'Context', 2)  # type: _coconut_matched_fields  #229 (line in Coconut source)
                if _coconut_match_temp_5 is not None:  #229 (line in Coconut source)
                    _coconut_match_set_name_before = _coconut_match_temp_5[0]  #229 (line in Coconut source)
                    _coconut_match_set_name_after = _coconut_match_temp_5[1]  #229 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #229 (line in Coconut source)
    if _coconut_case_match_check_1:  #229 (line in Coconut source)
        before = _coconut_match_set_name_before  #229 (line in Coconut source)
        after = _coconut_match_set_name_after  #229 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #229 (line in Coconut source)
        return _coconut_tail_call_of(overlays)([  #229 (line in Coconut source)
            vertex(x),  #230 (line in Coconut source)
            induce((_coconut_complex_partial(_coconut.operator.ne, {1: x}, 2, ())), g),  #231 (line in Coconut source)
            edges(((e, v, x) for e, v in before if v != x)),  #232 (line in Coconut source)
            edges(((e, x, v) for e, v in after if v != y))])  #233 (line in Coconut source)
    return g  #235 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(removeEdge)  #226 (line in Coconut source)


_coconut_typevar_E_17 = _coconut.typing.TypeVar("_coconut_typevar_E_17", infer_variance=True)  #238 (line in Coconut source)
_coconut_typevar_A_23 = _coconut.typing.TypeVar("_coconut_typevar_A_23", infer_variance=True)  #238 (line in Coconut source)

@_coconut_tco  #239 (line in Coconut source)
def replaceVertex(x: _coconut_typevar_A_23, y: _coconut_typevar_A_23, g: Graph[_coconut_typevar_E_17, _coconut_typevar_A_23]) -> Graph[_coconut_typevar_E_17, _coconut_typevar_A_23]:  #238 (line in Coconut source)
    """replaceVertex :: Eq a => a -> a -> Graph e a -> Graph e a"""  #239 (line in Coconut source)
    return _coconut_tail_call_of(g.__fmap__)(lambda v: y if v == x else v)  #240 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(replaceVertex)  #238 (line in Coconut source)


_coconut_typevar_E_18 = _coconut.typing.TypeVar("_coconut_typevar_E_18", infer_variance=True)  #243 (line in Coconut source)
_coconut_typevar_A_24 = _coconut.typing.TypeVar("_coconut_typevar_A_24", infer_variance=True)  #243 (line in Coconut source)

@_coconut_tco  #244 (line in Coconut source)
def replaceEdge(e: _coconut_typevar_E_18, x: _coconut_typevar_A_24, y: _coconut_typevar_A_24, g: Graph[_coconut_typevar_E_18, _coconut_typevar_A_24]) -> Graph[_coconut_typevar_E_18, _coconut_typevar_A_24]:  #243 (line in Coconut source)
    """replaceEdge :: (Eq e, Monoid e, Ord a) => e -> a -> a -> Graph e a -> Graph e a"""  #244 (line in Coconut source)
    return _coconut_tail_call_of(overlay)(edge(e, x, y), removeEdge(x, y, g))  #245 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(replaceEdge)  #243 (line in Coconut source)


_coconut_typevar_E_19 = _coconut.typing.TypeVar("_coconut_typevar_E_19", infer_variance=True)  #248 (line in Coconut source)
_coconut_typevar_A_25 = _coconut.typing.TypeVar("_coconut_typevar_A_25", infer_variance=True)  #248 (line in Coconut source)

@_coconut_tco  #249 (line in Coconut source)
def transpose(g: Graph[_coconut_typevar_E_19, _coconut_typevar_A_25]) -> Graph[_coconut_typevar_E_19, _coconut_typevar_A_25]:  #248 (line in Coconut source)
    """transpose :: Graph e a -> Graph e a"""  #249 (line in Coconut source)
    return _coconut_tail_call_of(foldg)(empty, Vertex, lambda e, x, y: Connect(e, y, x), g)  # type: ignore  #250 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(transpose)  #248 (line in Coconut source)


_coconut_typevar_E_20 = _coconut.typing.TypeVar("_coconut_typevar_E_20", infer_variance=True)  #253 (line in Coconut source)
_coconut_typevar_F_0 = _coconut.typing.TypeVar("_coconut_typevar_F_0", infer_variance=True)  #253 (line in Coconut source)
_coconut_typevar_A_26 = _coconut.typing.TypeVar("_coconut_typevar_A_26", infer_variance=True)  #253 (line in Coconut source)

@_coconut_tco  #254 (line in Coconut source)
def emap(func: _coconut.typing.Callable[[_coconut_typevar_E_20], _coconut_typevar_F_0], g: Graph[_coconut_typevar_E_20, _coconut_typevar_A_26]) -> Graph[_coconut_typevar_F_0, _coconut_typevar_A_26]:  #253 (line in Coconut source)
    """emap :: (e -> f) -> Graph e a -> Graph f a -- func(mempty) has to be mempty, and func a Monoid homomorphism"""  #254 (line in Coconut source)
    return _coconut_tail_call_of(foldg)(empty, Vertex, lambda e, x, y: Connect(func(e), x, y), g)  # type: ignore  #255 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(emap)  #253 (line in Coconut source)


_coconut_typevar_E_21 = _coconut.typing.TypeVar("_coconut_typevar_E_21", infer_variance=True)  #258 (line in Coconut source)
_coconut_typevar_A_27 = _coconut.typing.TypeVar("_coconut_typevar_A_27", infer_variance=True)  #258 (line in Coconut source)

@_coconut_tco  #259 (line in Coconut source)
def induce(pred: _coconut.typing.Callable[[_coconut_typevar_A_27], bool], g: Graph[_coconut_typevar_E_21, _coconut_typevar_A_27]) -> Graph[_coconut_typevar_E_21, _coconut_typevar_A_27]:  #258 (line in Coconut source)
    """induce :: (a -> Bool) -> Graph e a -> Graph e a"""  #259 (line in Coconut source)
    return _coconut_tail_call_of(foldg)(Empty(), lambda x: Vertex(x) if pred(x) else Empty(), _nonempty, g)  #260 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(induce)  #258 (line in Coconut source)


def _nonempty(e: T.Any, x: T.Any, y: T.Any) -> T.Any:  #263 (line in Coconut source)
    """connect, without keeping any Empty in the graph."""  #264 (line in Coconut source)
    return x if (_coconut.isinstance)(y, Empty) else y if (_coconut.isinstance)(x, Empty) else Connect(e, x, y)  #265 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_nonempty)  #263 (line in Coconut source)


_coconut_typevar_E_22 = _coconut.typing.TypeVar("_coconut_typevar_E_22", infer_variance=True)  #268 (line in Coconut source)
_coconut_typevar_A_28 = _coconut.typing.TypeVar("_coconut_typevar_A_28", infer_variance=True)  #268 (line in Coconut source)

@_coconut_tco  #269 (line in Coconut source)
def induceJust(g: Graph[_coconut_typevar_E_22, Maybe[_coconut_typevar_A_28]]) -> Graph[_coconut_typevar_E_22, _coconut_typevar_A_28]:  #268 (line in Coconut source)
    """induceJust :: Graph e (Maybe a) -> Graph e a"""  #269 (line in Coconut source)
    return _coconut_tail_call_of(foldg)(Empty(), lambda x: Vertex(x.x) if (isinstance)(x, Just) else Empty(), _nonempty, g)  #270 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(induceJust)  #268 (line in Coconut source)


_coconut_typevar_E_23 = _coconut.typing.TypeVar("_coconut_typevar_E_23", infer_variance=True)  #273 (line in Coconut source)
_coconut_typevar_A_29 = _coconut.typing.TypeVar("_coconut_typevar_A_29", infer_variance=True)  #273 (line in Coconut source)

@_coconut_tco  #277 (line in Coconut source)
def closure(g: Graph[_coconut_typevar_E_23, _coconut_typevar_A_29]) -> Graph[_coconut_typevar_E_23, _coconut_typevar_A_29]:  #273 (line in Coconut source)
    """
    closure :: (Eq e, Ord a, StarSemiring e) => Graph e a -> Graph e a
    -- both reflexive and transitive: the labels of the paths between any two vertices
    """  #277 (line in Coconut source)
    return _coconut_tail_call_of(fromAdjacencyMap)(_AM.closure(toAdjacencyMap(g)))  #278 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(closure)  #273 (line in Coconut source)


_coconut_typevar_E_24 = _coconut.typing.TypeVar("_coconut_typevar_E_24", infer_variance=True)  #281 (line in Coconut source)
_coconut_typevar_A_30 = _coconut.typing.TypeVar("_coconut_typevar_A_30", infer_variance=True)  #281 (line in Coconut source)

@_coconut_tco  #282 (line in Coconut source)
def reflexiveClosure(g: Graph[_coconut_typevar_E_24, _coconut_typevar_A_30]) -> Graph[_coconut_typevar_E_24, _coconut_typevar_A_30]:  #281 (line in Coconut source)
    """reflexiveClosure :: (Ord a, Semiring e) => Graph e a -> Graph e a -- with an edge from each vertex to itself"""  #282 (line in Coconut source)
    return _coconut_tail_call_of(fromAdjacencyMap)(_AM.reflexiveClosure(toAdjacencyMap(g)))  #283 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reflexiveClosure)  #281 (line in Coconut source)


_coconut_typevar_E_25 = _coconut.typing.TypeVar("_coconut_typevar_E_25", infer_variance=True)  #286 (line in Coconut source)
_coconut_typevar_A_31 = _coconut.typing.TypeVar("_coconut_typevar_A_31", infer_variance=True)  #286 (line in Coconut source)

@_coconut_tco  #287 (line in Coconut source)
def symmetricClosure(g: Graph[_coconut_typevar_E_25, _coconut_typevar_A_31]) -> Graph[_coconut_typevar_E_25, _coconut_typevar_A_31]:  #286 (line in Coconut source)
    """symmetricClosure :: Monoid e => Graph e a -> Graph e a"""  #287 (line in Coconut source)
    return _coconut_tail_call_of(overlay)(g, transpose(g))  #288 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(symmetricClosure)  #286 (line in Coconut source)


_coconut_typevar_E_26 = _coconut.typing.TypeVar("_coconut_typevar_E_26", infer_variance=True)  #291 (line in Coconut source)
_coconut_typevar_A_32 = _coconut.typing.TypeVar("_coconut_typevar_A_32", infer_variance=True)  #291 (line in Coconut source)

@_coconut_tco  #292 (line in Coconut source)
def transitiveClosure(g: Graph[_coconut_typevar_E_26, _coconut_typevar_A_32]) -> Graph[_coconut_typevar_E_26, _coconut_typevar_A_32]:  #291 (line in Coconut source)
    """transitiveClosure :: (Eq e, Ord a, StarSemiring e) => Graph e a -> Graph e a"""  #292 (line in Coconut source)
    return _coconut_tail_call_of(fromAdjacencyMap)(_AM.transitiveClosure(toAdjacencyMap(g)))  #293 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(transitiveClosure)  #291 (line in Coconut source)


_coconut_typevar_E_27 = _coconut.typing.TypeVar("_coconut_typevar_E_27", infer_variance=True)  #296 (line in Coconut source)
_coconut_typevar_A_33 = _coconut.typing.TypeVar("_coconut_typevar_A_33", infer_variance=True)  #296 (line in Coconut source)
if TYPE_CHECKING:  #296 (line in Coconut source)
    class _coconut_data_fields_Context(_coconut.typing.Tuple['T.List[(_coconut.typing.Tuple[_coconut_typevar_E_27, _coconut_typevar_A_33])]', 'T.List[(_coconut.typing.Tuple[_coconut_typevar_E_27, _coconut_typevar_A_33])]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_E_27, _coconut_typevar_A_33]):  #296 (line in Coconut source)
        __match_args__ = ('inputs', 'outputs')  #296 (line in Coconut source)
        def __new__(cls, inputs: 'T.List[(_coconut.typing.Tuple[_coconut_typevar_E_27, _coconut_typevar_A_33])]', outputs: 'T.List[(_coconut.typing.Tuple[_coconut_typevar_E_27, _coconut_typevar_A_33])]'):  #296 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #296 (line in Coconut source)
        @_coconut.property  #296 (line in Coconut source)
        def inputs(self) -> 'T.List[(_coconut.typing.Tuple[_coconut_typevar_E_27, _coconut_typevar_A_33])]':  #296 (line in Coconut source)
            raise _coconut.NotImplementedError()  #296 (line in Coconut source)
        @_coconut.property  #296 (line in Coconut source)
        def outputs(self) -> 'T.List[(_coconut.typing.Tuple[_coconut_typevar_E_27, _coconut_typevar_A_33])]':  #296 (line in Coconut source)
            raise _coconut.NotImplementedError()  #296 (line in Coconut source)
else:  #296 (line in Coconut source)
    class _coconut_data_fields_Context(_coconut.NamedTuple("Context", [("inputs", 'T.List[(_coconut.typing.Tuple[_coconut_typevar_E_27, _coconut_typevar_A_33])]'), ("outputs", 'T.List[(_coconut.typing.Tuple[_coconut_typevar_E_27, _coconut_typevar_A_33])]')]), _coconut.typing.Generic[_coconut_typevar_E_27, _coconut_typevar_A_33]):  #296 (line in Coconut source)
        __slots__ = ()  #296 (line in Coconut source)
class Context(_coconut_data_fields_Context[_coconut_typevar_E_27, _coconut_typevar_A_33], _coconut.typing.Generic[_coconut_typevar_E_27, _coconut_typevar_A_33]):  #296 (line in Coconut source)
    """
    data Context e a = Context {inputs :: [(e, a)], outputs :: [(e, a)]}
    -- the edges to and from some part of a graph
    """  #300 (line in Coconut source)
    __slots__ = ()  #296 (line in Coconut source)
    _coconut_is_data = True  #296 (line in Coconut source)
    __match_args__ = ('inputs', 'outputs')  #296 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #296 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #296 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #296 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #296 (line in Coconut source)
    def __eq__(self, other):  #296 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #296 (line in Coconut source)
    def __hash__(self):  #296 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #296 (line in Coconut source)
    if not TYPE_CHECKING:  #296 (line in Coconut source)
        inputs: T.List[(_coconut.typing.Tuple[_coconut_typevar_E_27, _coconut_typevar_A_33])]  #296 (line in Coconut source)
        outputs: T.List[(_coconut.typing.Tuple[_coconut_typevar_E_27, _coconut_typevar_A_33])]  #296 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #296 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #296 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #296 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #296 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #296 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #296 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (inputs, outputs,) = _coconut.data_field_getters(2)  #296 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #296 (line in Coconut source)
    __record_syntax__ = True  #301 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('inputs', 'outputs'))  #301 (line in Coconut source)

_coconut_typevar_E_28 = _coconut.typing.TypeVar("_coconut_typevar_E_28", infer_variance=True)  #304 (line in Coconut source)
_coconut_typevar_A_34 = _coconut.typing.TypeVar("_coconut_typevar_A_34", infer_variance=True)  #304 (line in Coconut source)

@_coconut_tco  #305 (line in Coconut source)
def context(pred: _coconut.typing.Callable[[_coconut_typevar_A_34], bool], g: Graph[_coconut_typevar_E_28, _coconut_typevar_A_34]) -> Maybe[Context[_coconut_typevar_E_28, _coconut_typevar_A_34]]:  #304 (line in Coconut source)
    """context :: (Eq e, Monoid e) => (a -> Bool) -> Graph e a -> Maybe (Context e a)"""  #305 (line in Coconut source)

    # (whether it has any of them, what's before them, what's after them, and all of its vertices)
    def connected(e: T.Any, x: T.Any, y: T.Any) -> T.Any:  #308 (line in Coconut source)
        joined = not _is_zero(e)  #309 (line in Coconut source)
        return (  #310 (line in Coconut source)
            x[0] or y[0],  #311 (line in Coconut source)
            ([(e, v) for v in x[3]] if joined and y[0] else x[1]) + y[1],  #312 (line in Coconut source)
            x[2] + ([(e, v) for v in y[3]] if joined and x[0] else y[2]),  #313 (line in Coconut source)
            x[3] + y[3])  #314 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(connected, None, lambda: {"T": lambda: T})  #308 (line in Coconut source)


    ok, before, after, _ = foldg(  #317 (line in Coconut source)
        (False, [], [], []), lambda x: (pred(x), [], [], [x,]), connected, g)  #318 (line in Coconut source)
    if ok:  #320 (line in Coconut source)
        return _coconut_tail_call_of(Just)(Context(before, after))  #320 (line in Coconut source)
    return nothing  #320 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(context)  #304 (line in Coconut source)


__all__ = [  #323 (line in Coconut source)
    "edges",  #324 (line in Coconut source)
    "edge",  #325 (line in Coconut source)
    "Graph",  #326 (line in Coconut source)
    "foldg",  #327 (line in Coconut source)
    "buildg",  #328 (line in Coconut source)
    "toAdjacencyMap",  #329 (line in Coconut source)
    "fromAdjacencyMap",  #330 (line in Coconut source)
    "empty",  #331 (line in Coconut source)
    "vertex",  #332 (line in Coconut source)
    "overlay",  #333 (line in Coconut source)
    "connect",  #334 (line in Coconut source)
    "vertices",  #335 (line in Coconut source)
    "overlays",  #336 (line in Coconut source)
    "isSubgraphOf",  #337 (line in Coconut source)
    "isEmpty",  #338 (line in Coconut source)
    "size",  #339 (line in Coconut source)
    "hasVertex",  #340 (line in Coconut source)
    "hasEdge",  #341 (line in Coconut source)
    "edgeLabel",  #342 (line in Coconut source)
    "vertexList",  #343 (line in Coconut source)
    "edgeList",  #344 (line in Coconut source)
    "vertexSet",  #345 (line in Coconut source)
    "edgeSet",  #346 (line in Coconut source)
    "removeVertex",  #347 (line in Coconut source)
    "removeEdge",  #348 (line in Coconut source)
    "replaceVertex",  #349 (line in Coconut source)
    "replaceEdge",  #350 (line in Coconut source)
    "transpose",  #351 (line in Coconut source)
    "emap",  #352 (line in Coconut source)
    "induce",  #353 (line in Coconut source)
    "induceJust",  #354 (line in Coconut source)
    "closure",  #355 (line in Coconut source)
    "reflexiveClosure",  #356 (line in Coconut source)
    "symmetricClosure",  #357 (line in Coconut source)
    "transitiveClosure",  #358 (line in Coconut source)
    "Context",  #359 (line in Coconut source)
    "context",  #360 (line in Coconut source)
    "UnlabelledGraph",  #361 (line in Coconut source)
    "Automaton",  #362 (line in Coconut source)
    "Network",  #363 (line in Coconut source)
    "Empty",  #364 (line in Coconut source)
    "Vertex",  #365 (line in Coconut source)
    "Connect", "_coconut_op_U2d_U3c", "_coconut_op_U3e_U2d"]  #366 (line in Coconut source)
