#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x12ea33c8

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../../prelude-source/Data/GraphViz/Algorithms/Clustering.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.GraphViz.Algorithms.Clustering: putting nodes into (nested) clusters.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #5 (line in Coconut source)

from prelude.base.deriving import Ord  #7 (line in Coconut source)
from prelude.base.deriving import deriving  #7 (line in Coconut source)
from prelude.base.types import Just  #8 (line in Coconut source)
from prelude.Data.GraphViz.Attributes.Complete import Attribute  #9 (line in Coconut source)
from prelude.Data.GraphViz.Types.Canonical import DotNode  #10 (line in Coconut source)
from prelude.Data.GraphViz.Types.Canonical import DotSG  #10 (line in Coconut source)
from prelude.Data.GraphViz.Types.Canonical import DotStmts  #10 (line in Coconut source)
from prelude.Data.GraphViz.Types.Canonical import GlobalAttributes  #10 (line in Coconut source)
from prelude.Data.GraphViz.Types.Canonical import GraphID  #10 (line in Coconut source)


_coconut_typevar_K_0 = _coconut.typing.TypeVar("_coconut_typevar_K_0", infer_variance=True)  #20 (line in Coconut source)
_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #20 (line in Coconut source)
if TYPE_CHECKING:  #20 (line in Coconut source)
    class _coconut_type_first_NodeCluster(_coconut.type_first['NodeCluster']): pass  # pyright: ignore[reportMissingTypeArgument]  #20 (line in Coconut source)
@deriving(Ord)  #19 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('NodeCluster'))  #20 (line in Coconut source)
class _coconut_union_NodeCluster(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_K_0, _coconut_typevar_A_0]):  #20 (line in Coconut source)
    """
    data NodeCluster c a = N a | C c (NodeCluster c a)
    -- a node, or what's in a cluster: C("outer", C("inner", N(1)))
    """  #24 (line in Coconut source)
    __slots__ = ()  #20 (line in Coconut source)
    if TYPE_CHECKING:  #20 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_NodeCluster[_coconut.typing.Any, _coconut.typing.Any]], ...]]'  #20 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_NodeCluster[_coconut.typing.Any, _coconut.typing.Any]]]'  #20 (line in Coconut source)
    else:  #20 (line in Coconut source)
        _coconut_union_variants = ('N', 'C')  #20 (line in Coconut source)
if TYPE_CHECKING:  #25 (line in Coconut source)
    class _coconut_data_tuple_N(_coconut.typing.Tuple['_coconut_typevar_A_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_K_0, _coconut_typevar_A_0]):  #25 (line in Coconut source)
        pass  #25 (line in Coconut source)
    class _coconut_data_fields_N(_coconut_type_first_NodeCluster, _coconut_data_tuple_N[_coconut_typevar_K_0, _coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_K_0, _coconut_typevar_A_0]):  #25 (line in Coconut source)
        __match_args__ = ('node',)  #25 (line in Coconut source)
        def __new__(cls, node: '_coconut_typevar_A_0') -> 'N[_coconut.typing.Any, _coconut_typevar_A_0]':  #25 (line in Coconut source)
            raise _coconut.NotImplementedError()  #25 (line in Coconut source)
        @_coconut.property  #25 (line in Coconut source)
        def node(self) -> '_coconut_typevar_A_0':  #25 (line in Coconut source)
            raise _coconut.NotImplementedError()  #25 (line in Coconut source)
else:  #25 (line in Coconut source)
    class _coconut_data_fields_N(_coconut.NamedTuple("N", [("node", '_coconut_typevar_A_0')]), _coconut.typing.Generic[_coconut_typevar_K_0, _coconut_typevar_A_0]):  #25 (line in Coconut source)
        __slots__ = ()  #25 (line in Coconut source)
class N(_coconut_union_NodeCluster[_coconut_typevar_K_0, _coconut_typevar_A_0], _coconut_data_fields_N[_coconut_typevar_K_0, _coconut_typevar_A_0], _coconut.union_variant):  #25 (line in Coconut source)
    __slots__ = ()  #25 (line in Coconut source)
    _coconut_is_data = True  #25 (line in Coconut source)
    __match_args__ = ('node',)  #25 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #25 (line in Coconut source)
    def __eq__(self, other):  #25 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #25 (line in Coconut source)
    def __hash__(self):  #25 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #25 (line in Coconut source)
    if not TYPE_CHECKING:  #25 (line in Coconut source)
        node: _coconut_typevar_A_0  #25 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #25 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #25 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #25 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #25 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #25 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #25 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (node,) = _coconut.data_field_getters(1)  #25 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #25 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('node',))  #25 (line in Coconut source)
if TYPE_CHECKING:  #26 (line in Coconut source)
    class _coconut_data_tuple_C(_coconut.typing.Tuple['_coconut_typevar_K_0', 'NodeCluster[_coconut_typevar_K_0, _coconut_typevar_A_0]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_K_0, _coconut_typevar_A_0]):  #26 (line in Coconut source)
        pass  #26 (line in Coconut source)
    class _coconut_data_fields_C(_coconut_type_first_NodeCluster, _coconut_data_tuple_C[_coconut_typevar_K_0, _coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_K_0, _coconut_typevar_A_0]):  #26 (line in Coconut source)
        __match_args__ = ('cluster', 'inside')  #26 (line in Coconut source)
        def __new__(cls, cluster: '_coconut_typevar_K_0', inside: 'NodeCluster[_coconut_typevar_K_0, _coconut_typevar_A_0]'):  #26 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #26 (line in Coconut source)
        @_coconut.property  #26 (line in Coconut source)
        def cluster(self) -> '_coconut_typevar_K_0':  #26 (line in Coconut source)
            raise _coconut.NotImplementedError()  #26 (line in Coconut source)
        @_coconut.property  #26 (line in Coconut source)
        def inside(self) -> 'NodeCluster[_coconut_typevar_K_0, _coconut_typevar_A_0]':  #26 (line in Coconut source)
            raise _coconut.NotImplementedError()  #26 (line in Coconut source)
else:  #26 (line in Coconut source)
    class _coconut_data_fields_C(_coconut.NamedTuple("C", [("cluster", '_coconut_typevar_K_0'), ("inside", 'NodeCluster[_coconut_typevar_K_0, _coconut_typevar_A_0]')]), _coconut.typing.Generic[_coconut_typevar_K_0, _coconut_typevar_A_0]):  #26 (line in Coconut source)
        __slots__ = ()  #26 (line in Coconut source)
class C(_coconut_union_NodeCluster[_coconut_typevar_K_0, _coconut_typevar_A_0], _coconut_data_fields_C[_coconut_typevar_K_0, _coconut_typevar_A_0], _coconut.union_variant):  #26 (line in Coconut source)
    __slots__ = ()  #26 (line in Coconut source)
    _coconut_is_data = True  #26 (line in Coconut source)
    __match_args__ = ('cluster', 'inside')  #26 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #26 (line in Coconut source)
    def __eq__(self, other):  #26 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #26 (line in Coconut source)
    def __hash__(self):  #26 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #26 (line in Coconut source)
    if not TYPE_CHECKING:  #26 (line in Coconut source)
        cluster: _coconut_typevar_K_0  #26 (line in Coconut source)
        inside: NodeCluster[_coconut_typevar_K_0, _coconut_typevar_A_0]  #26 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #26 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #26 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #26 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #26 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #26 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #26 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (cluster, inside,) = _coconut.data_field_getters(2)  #26 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #26 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('cluster', 'inside'))  #26 (line in Coconut source)


if TYPE_CHECKING:  #20 (line in Coconut source)
    _coconut_never_type_NodeCluster: _coconut.typing.TypeAlias = _coconut.Annotated[_coconut.typing.NoReturn, _coconut.type_first['_coconut.typing.Tuple[_coconut_data_tuple_N[_coconut.typing.Any, _coconut.typing.Any], _coconut_data_tuple_C[_coconut.typing.Any, _coconut.typing.Any]]']]  # pyright: ignore[reportMissingTypeArgument]  #20 (line in Coconut source)
    NodeCluster: _coconut.typing.TypeAlias = _coconut.typing.Union[_coconut_never_type_NodeCluster, N[_coconut_typevar_K_0, _coconut_typevar_A_0], C[_coconut_typevar_K_0, _coconut_typevar_A_0]]  #20 (line in Coconut source)
else:  #20 (line in Coconut source)
    _coconut_union_NodeCluster.__union_variants__ = (N, C)  #20 (line in Coconut source)
    _coconut_union_NodeCluster.__union__ = _coconut_union_NodeCluster  #20 (line in Coconut source)
    NodeCluster = _coconut_union_NodeCluster  #20 (line in Coconut source)

if TYPE_CHECKING:  #29 (line in Coconut source)
    @_coconut_tco  #29 (line in Coconut source)
    def _path_of(cluster: NodeCluster[T.Any, T.Any], path: T.Tuple[T.Any, ...]) -> (_coconut.typing.Tuple[T.Any, T.Any]):  #29 (line in Coconut source)
        """A node with the clusters around it."""  #29 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #29 (line in Coconut source)
            if _coconut.isinstance(cluster, N) or _coconut.isinstance(cluster, C):  #29 (line in Coconut source)
                pass  #29 (line in Coconut source)
            else:  #29 (line in Coconut source)
                _coconut.match_must_be_total(cluster)  #29 (line in Coconut source)
        if _coconut.isinstance(cluster, N):  #32 (line in Coconut source)
            node = cluster.node  #32 (line in Coconut source)
            return (path, node)  #32 (line in Coconut source)
        if _coconut.isinstance(cluster, C):  #33 (line in Coconut source)
            _coconut_case_cluster_0 = cluster.cluster  #33 (line in Coconut source)
            inside = cluster.inside  #33 (line in Coconut source)
            return _path_of(inside, (*path, _coconut_case_cluster_0))  #33 (line in Coconut source)


        raise _coconut.NotImplementedError  #29 (line in Coconut source)
else:  #29 (line in Coconut source)
    @_coconut_tco  #29 (line in Coconut source)
    @_coconut_match_params('1 cluster, path', {"cluster": 'NodeCluster[T.Any, T.Any]', "path": 'T.Tuple[T.Any, ...]', "return": '(_coconut.typing.Tuple[T.Any, T.Any])'})  #29 (line in Coconut source)
    def _path_of(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #29 (line in Coconut source)
        """A node with the clusters around it."""  #29 (line in Coconut source)
        while True:  #29 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #29 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #29 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #29 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #29 (line in Coconut source)
            if not _coconut_match_check_0:  #32 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #32 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("path" in _coconut_match_kwargs)):  #32 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #32 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("path")  #32 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_0, N):  #32 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_data_fields(_coconut_match_temp_0, N, 'N', 1)  #32 (line in Coconut source)
                        _coconut_match_set_name_path = _coconut_match_temp_1  #32 (line in Coconut source)
                        if _coconut_match_temp_2 is not None:  #32 (line in Coconut source)
                            _coconut_match_set_name_node = _coconut_match_temp_2[0]  #32 (line in Coconut source)
                            if not _coconut_match_kwargs:  #32 (line in Coconut source)
                                _coconut_match_check_0 = True  #32 (line in Coconut source)
                if _coconut_match_check_0:  #32 (line in Coconut source)
                    node = _coconut_match_set_name_node  #32 (line in Coconut source)
                    path = _coconut_match_set_name_path  #32 (line in Coconut source)

                    return (path, node)  #32 (line in Coconut source)

            if not _coconut_match_check_0:  #33 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #33 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("path" in _coconut_match_kwargs)):  #33 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[0]  #33 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("path")  #33 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_3, C):  #33 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_data_fields(_coconut_match_temp_3, C, 'C', 2)  #33 (line in Coconut source)
                        _coconut_match_set_name_path = _coconut_match_temp_4  #33 (line in Coconut source)
                        if _coconut_match_temp_5 is not None:  #33 (line in Coconut source)
                            _coconut_match_set_name_cluster = _coconut_match_temp_5[0]  #33 (line in Coconut source)
                            _coconut_match_set_name_inside = _coconut_match_temp_5[1]  #33 (line in Coconut source)
                            if not _coconut_match_kwargs:  #33 (line in Coconut source)
                                _coconut_match_check_0 = True  #33 (line in Coconut source)
                if _coconut_match_check_0:  #33 (line in Coconut source)
                    cluster = _coconut_match_set_name_cluster  #33 (line in Coconut source)
                    inside = _coconut_match_set_name_inside  #33 (line in Coconut source)
                    path = _coconut_match_set_name_path  #33 (line in Coconut source)

                    try:  #33 (line in Coconut source)
                        _coconut_tre_check_0 = _path_of is _coconut_recursive_func_0  #33 (line in Coconut source)
                    except _coconut.NameError:  #33 (line in Coconut source)
                        _coconut_tre_check_0 = False  #33 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #33 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = (inside, (*path, cluster),), {}  #33 (line in Coconut source)
                        continue  #33 (line in Coconut source)
                    else:  #33 (line in Coconut source)
                        return _coconut_tail_call_of(_path_of)(inside, (*path, cluster))  #33 (line in Coconut source)




            if _coconut_match_check_0 is False:  #29 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _path_of', _coconut_match_args, _coconut_match_kwargs)  #29 (line in Coconut source)
            return None  #29 (line in Coconut source)

    _coconut_recursive_func_0 = _path_of  #29 (line in Coconut source)



@_coconut_tco  #36 (line in Coconut source)
def clustersToNodes(  #36 (line in Coconut source)
    clusterBy: _coconut.typing.Callable[[T.Any], NodeCluster[T.Any, T.Any]],  #37 (line in Coconut source)
    isDotCluster: _coconut.typing.Callable[[T.Any], bool],  #38 (line in Coconut source)
    clusterID: _coconut.typing.Callable[[T.Any], GraphID],  #39 (line in Coconut source)
    fmtCluster: _coconut.typing.Callable[[T.Any], _coconut.typing.Sequence[GlobalAttributes]],  #40 (line in Coconut source)
    fmtNode: _coconut.typing.Callable[[T.Any], _coconut.typing.Sequence[Attribute]],  #41 (line in Coconut source)
    nodes: _coconut.typing.Iterable[T.Any]) -> (  #42 (line in Coconut source)
    _coconut.typing.Tuple[T.List[DotSG[T.Any]], T.List[DotNode[T.Any]]]):  #43 (line in Coconut source)
    """
    clustersToNodes :: Ord c => ((n, a) -> NodeCluster c (n, l)) -> (c -> Bool) -> (c -> GraphID)
                       -> (c -> [GlobalAttributes]) -> ((n, l) -> Attributes) -> [(n, a)]
                       -> ([DotSubGraph n], [DotNode n])
    -- the clusters, which are sorted, and the nodes that aren't in any
    """  #49 (line in Coconut source)

    def statements(  #51 (line in Coconut source)
        placed: _coconut.typing.Iterable[(_coconut.typing.Tuple[T.Any, T.Any])]) -> (  #52 (line in Coconut source)
        _coconut.typing.Tuple[T.List[DotSG[T.Any]], T.List[DotNode[T.Any]]]):  #53 (line in Coconut source)
        groups = collectby(((lambda _coconut_obj: _coconut_obj[0][_coconut.slice(None, 1)]) if TYPE_CHECKING else _coconut_attritemgetter(None, (False, (0)), (False, (_coconut.slice(None, 1))))), placed)  #54 (line in Coconut source)
        return ([  #55 (line in Coconut source)
                DotSG(  #57 (line in Coconut source)
                    isDotCluster(cluster),  #58 (line in Coconut source)
                    Just(clusterID(cluster)),  #59 (line in Coconut source)
                    DotStmts(fmtCluster(cluster), *inside, []))  #60 (line in Coconut source)
                for cluster, in sorted((key for key in groups if key))  #62 (line in Coconut source)
                for inside in [  #63 (line in Coconut source)
                    statements(((path[1:], node) for path, node in groups[(cluster,)])),]],  #64 (line in Coconut source)
            [DotNode(node[0], fmtNode(node)) for _, node in groups.get((), [])])  #67 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(statements, None, lambda: {"_coconut": lambda: _coconut, "T": lambda: T,  #51 (line in Coconut source)
        "DotSG": lambda: DotSG, "DotNode": lambda: DotNode})  #53 (line in Coconut source)


    return _coconut_tail_call_of(statements)((_path_of(clusterBy(node), ()) for node in nodes))  #70 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(clustersToNodes)  #36 (line in Coconut source)


__all__ = [  #73 (line in Coconut source)
    "NodeCluster",  #74 (line in Coconut source)
    "N",  #75 (line in Coconut source)
    "C",  #76 (line in Coconut source)
    "clustersToNodes"]  #77 (line in Coconut source)
