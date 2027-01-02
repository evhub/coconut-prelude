#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xbd827344

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../prelude-source/Data/GraphViz/Types/State.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.GraphViz.Types.State: what applies to each statement of a graph: the
global attributes before it, and the clusters that it's in.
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

from prelude.base.types import Maybe  #8 (line in Coconut source)
from prelude.Data.GraphViz.Attributes.Complete import Attribute  #9 (line in Coconut source)
from prelude.Data.GraphViz.Attributes.Complete import usedByClusters  #9 (line in Coconut source)
from prelude.Data.GraphViz.Attributes.Complete import usedByGraphs  #9 (line in Coconut source)
from prelude.Data.GraphViz.Attributes.Same import SAttrs  #14 (line in Coconut source)
from prelude.Data.GraphViz.Attributes.Same import toSAttr  #14 (line in Coconut source)
from prelude.Data.GraphViz.Attributes.Same import union  #14 (line in Coconut source)
from prelude.Data.GraphViz.Attributes.Same import unSame  #14 (line in Coconut source)
from prelude.Data.GraphViz.Types.Internal.Common import DotEdge  #15 (line in Coconut source)
from prelude.Data.GraphViz.Types.Internal.Common import DotNode  #15 (line in Coconut source)
from prelude.Data.GraphViz.Types.Internal.Common import EdgeAttrs  #15 (line in Coconut source)
from prelude.Data.GraphViz.Types.Internal.Common import GlobalAttributes  #15 (line in Coconut source)
from prelude.Data.GraphViz.Types.Internal.Common import GraphAttrs  #15 (line in Coconut source)
from prelude.Data.GraphViz.Types.Internal.Common import GraphID  #15 (line in Coconut source)
from prelude.Data.GraphViz.Types.Internal.Common import NodeAttrs  #15 (line in Coconut source)

#: the names of the clusters around something, from the outside in
if TYPE_CHECKING:  #26 (line in Coconut source)
    Path = _coconut.TypeAliasType("Path", 'T.Tuple[Maybe[GraphID], ...]')  # type: _coconut.typing.TypeAlias  #26 (line in Coconut source)
else:  #26 (line in Coconut source)
    Path = _coconut_type_alias('Path', 'T.Tuple[Maybe[GraphID], ...]', _coconut.globals())  #26 (line in Coconut source)


if TYPE_CHECKING:  #28 (line in Coconut source)
    ClusterLookup = _coconut.TypeAliasType("ClusterLookup", 'T.Mapping[Maybe[GraphID], (_coconut.typing.Tuple[_coconut.typing.Sequence[Path], GlobalAttributes])]')  # type: _coconut.typing.TypeAlias  #28 (line in Coconut source)
else:  #28 (line in Coconut source)
    ClusterLookup = _coconut_type_alias('ClusterLookup', 'T.Mapping[Maybe[GraphID], (_coconut.typing.Tuple[_coconut.typing.Sequence[Path], GlobalAttributes])]', _coconut.globals())  #28 (line in Coconut source)


if TYPE_CHECKING:  #30 (line in Coconut source)
    NodeLookup = _coconut.TypeAliasType("NodeLookup", 'T.Mapping[T.Any, (_coconut.typing.Tuple[Path, _coconut.typing.Sequence[Attribute]])]')  # type: _coconut.typing.TypeAlias  #30 (line in Coconut source)
else:  #30 (line in Coconut source)
    NodeLookup = _coconut_type_alias('NodeLookup', 'T.Mapping[T.Any, (_coconut.typing.Tuple[Path, _coconut.typing.Sequence[Attribute]])]', _coconut.globals())  #30 (line in Coconut source)



class _Placed(_coconut.NamedTuple("_Placed", [("item", 'T.Any'), ("globs", 'SAttrs'), ("path", 'Path')])):  #33 (line in Coconut source)
    """An item of a graph, the global attributes that it has, and where it is."""  #34 (line in Coconut source)


    __slots__ = ()  #33 (line in Coconut source)
    _coconut_is_data = True  #33 (line in Coconut source)
    __match_args__ = ('item', 'globs', 'path')  #33 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #33 (line in Coconut source)
    def __eq__(self, other):  #33 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #33 (line in Coconut source)
    def __hash__(self):  #33 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #33 (line in Coconut source)
    if not TYPE_CHECKING:  #33 (line in Coconut source)
        item: T.Any  #33 (line in Coconut source)
        globs: SAttrs  #33 (line in Coconut source)
        path: Path  #33 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #33 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #33 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #33 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #33 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #33 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (item, globs, path,) = _coconut.data_field_getters(3)  #33 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #33 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('item', 'globs', 'path'))  #33 (line in Coconut source)

@_coconut_tco  #37 (line in Coconut source)
def _after(con: _coconut.typing.Optional[type], globs: SAttrs, item: T.Any) -> SAttrs:  #37 (line in Coconut source)
    """The global attributes of a kind (or none of them) after an item."""  #38 (line in Coconut source)
    if con is not None and (isinstance)(item, con):  #41 (line in Coconut source)
        return _coconut_tail_call_of((union))(toSAttr(item.attrs), globs)  #40 (line in Coconut source)
    return globs  #41 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_after)  #37 (line in Coconut source)


def _placed(con: _coconut.typing.Optional[type], items: _coconut.typing.Iterable[T.Any], globs: SAttrs, path: Path) -> _coconut.typing.Iterable[_Placed]:  #46 (line in Coconut source)
    """
    Every item, including the ones in subgraphs, which only see the global
    attributes that are before them. A subgraph comes after what's in it, with
    its own global attributes, but not on its own path.
    """  #51 (line in Coconut source)
    parts = tuple(items)  #52 (line in Coconut source)
    before = scan(_coconut_partial(_after, con), parts, globs)  #53 (line in Coconut source)
    return (  #54 (line in Coconut source)
        placed  #55 (line in Coconut source)
        for item, now in zip(parts, before)  #56 (line in Coconut source)
        for placed in _place(con, item, now, path))  #57 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_placed)  #46 (line in Coconut source)


def _place(con: _coconut.typing.Optional[type], item: T.Any, globs: SAttrs, path: Path) -> _coconut.typing.Iterable[_Placed]:  #61 (line in Coconut source)
    """An item, or, for a subgraph, what's in it and then the subgraph."""  #62 (line in Coconut source)
    _coconut_where_inside_0 = (*path, item.subGraphID) if getattr(item, "isCluster", False) else path  #68 (line in Coconut source)
    _coconut_where_last_0 = (  #69 (line in Coconut source)
        reduce(_coconut_partial(_after, con), item.__items__(), globs)  #70 (line in Coconut source)
        if hasattr(item, "__items__")  #71 (line in Coconut source)
        else globs)  #72 (line in Coconut source)


    return (  #63 (line in Coconut source)
        [_Placed(item, globs, path),] if  #64 (line in Coconut source)
        (isinstance)(item, (GlobalAttributes, DotNode, DotEdge)) else _coconut_chain(_coconut_lazy_list(_coconut_func() for _coconut_func in  #65 (line in Coconut source)
        (lambda: _placed(con, item.__items__(), globs, _coconut_where_inside_0), lambda: [_Placed(item, _coconut_where_last_0, path),]))))  #66 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_place)  #61 (line in Coconut source)


_coconut_typevar_K_0 = _coconut.typing.TypeVar("_coconut_typevar_K_0", infer_variance=True)  #76 (line in Coconut source)
_coconut_typevar_V_0 = _coconut.typing.TypeVar("_coconut_typevar_V_0", infer_variance=True)  #76 (line in Coconut source)

@_coconut_tco  # type: ignore  #77 (line in Coconut source)
def _sorted_mapping(pairs: _coconut.typing.Iterable[(_coconut.typing.Tuple[_coconut_typevar_K_0, _coconut_typevar_V_0])]) -> T.Mapping[_coconut_typevar_K_0, _coconut_typevar_V_0]:  #76 (line in Coconut source)
    return _coconut_tail_call_of(frozendict)(sorted(pairs, key=_coconut.operator.itemgetter((0))))  # type: ignore  #77 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sorted_mapping)  #76 (line in Coconut source)


def getGraphInfo(items: _coconut.typing.Iterable[T.Any]) -> (_coconut.typing.Tuple[GlobalAttributes, ClusterLookup]):  #80 (line in Coconut source)
    """
    getGraphInfo :: GraphState a -> (GlobalAttributes, ClusterLookup)
    -- the attributes of a graph with these items, and those of each cluster,
    --  with the paths to where it is
    """  #85 (line in Coconut source)
    parts = tuple(items)  #86 (line in Coconut source)
    clusters = collectby(  #87 (line in Coconut source)
        ((lambda _coconut_obj: _coconut_obj.item.subGraphID) if TYPE_CHECKING else _coconut.operator.attrgetter("item.subGraphID")), [  #88 (line in Coconut source)
            placed  #90 (line in Coconut source)
            for placed in _placed(GraphAttrs, parts, {}, ())  #91 (line in Coconut source)
            if getattr(placed.item, "isCluster", False)])  #92 (line in Coconut source)
    return (  #95 (line in Coconut source)
        GraphAttrs(_only(usedByGraphs, reduce(_coconut_partial(_after, GraphAttrs), parts, {}))),  #96 (line in Coconut source)
        _sorted_mapping(  #97 (line in Coconut source)
            ((name, (paths, GraphAttrs(_only(usedByClusters, attributes))))  #98 (line in Coconut source)
            for name, found in clusters.items()  #99 (line in Coconut source)
            for paths in [sorted({placed.path for placed in found}),]  #100 (line in Coconut source)
            for attributes in [reduce(lambda old, new: (union)(new.globs, old), found, {}),])))  #101 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getGraphInfo)  #80 (line in Coconut source)


def _only(pred: _coconut.typing.Callable[[Attribute], bool], attributes: SAttrs) -> T.List[Attribute]:  #106 (line in Coconut source)
    return [attribute for attribute in unSame(attributes) if pred(attribute)]  #107 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_only)  #106 (line in Coconut source)


class _NodeInfo(_coconut.NamedTuple("_NodeInfo", [("attributes", 'SAttrs'), ("globs", 'SAttrs'), ("path", 'Path')])):  #110 (line in Coconut source)
    __slots__ = ()  #110 (line in Coconut source)
    _coconut_is_data = True  #110 (line in Coconut source)
    __match_args__ = ('attributes', 'globs', 'path')  #110 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #110 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #110 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #110 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #110 (line in Coconut source)
    def __eq__(self, other):  #110 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #110 (line in Coconut source)
    def __hash__(self):  #110 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #110 (line in Coconut source)
    if not TYPE_CHECKING:  #110 (line in Coconut source)
        attributes: SAttrs  #110 (line in Coconut source)
        globs: SAttrs  #110 (line in Coconut source)
        path: Path  #110 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #110 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #110 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #110 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #110 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #110 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (attributes, globs, path,) = _coconut.data_field_getters(3)  #110 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #110 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('attributes', 'globs', 'path'))  #110 (line in Coconut source)


def _merge_nodes(old: _NodeInfo, new: _NodeInfo) -> _NodeInfo:  #113 (line in Coconut source)
    """What two statements say about a node: the global attributes of the first win."""  #114 (line in Coconut source)
    return _NodeInfo(  #115 (line in Coconut source)
        (union)(new.attributes, old.attributes),  #116 (line in Coconut source)
        (union)(old.globs, new.globs),  #117 (line in Coconut source)
        new.path if new.path[:len(old.path)] == old.path else old.path)  #118 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_merge_nodes)  #113 (line in Coconut source)


def _nodes_of(placed: _Placed) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, _NodeInfo])]:  #122 (line in Coconut source)
    _coconut_case_match_to_0 = placed.item  #123 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #124 (line in Coconut source)
    if TYPE_CHECKING:  #124 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #124 (line in Coconut source)
        _coconut_match_set_name_n = _coconut.unmatched  #124 (line in Coconut source)
        _coconut_match_set_name_attributes = _coconut.unmatched  #124 (line in Coconut source)
        n = _coconut.unmatched  #124 (line in Coconut source)
        attributes = _coconut.unmatched  #124 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, DotNode if TYPE_CHECKING or _coconut_type(DotNode) is _coconut_type else _coconut_checkable(DotNode)):  #124 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, DotNode, 'DotNode', 2)  # type: _coconut_matched_fields  #124 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #124 (line in Coconut source)
            _coconut_match_set_name_n = _coconut_match_temp_0[0]  #124 (line in Coconut source)
            _coconut_match_set_name_attributes = _coconut_match_temp_0[1]  #124 (line in Coconut source)
            _coconut_case_match_check_0 = True  #124 (line in Coconut source)
    if _coconut_case_match_check_0:  #124 (line in Coconut source)
        n = _coconut_match_set_name_n  #124 (line in Coconut source)
        attributes = _coconut_match_set_name_attributes  #124 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #124 (line in Coconut source)
        return [(n, _NodeInfo(toSAttr(attributes), placed.globs, placed.path)),]  #125 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #126 (line in Coconut source)
        if TYPE_CHECKING:  #126 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #126 (line in Coconut source)
            _coconut_match_set_name_start = _coconut.unmatched  #126 (line in Coconut source)
            _coconut_match_set_name_end = _coconut.unmatched  #126 (line in Coconut source)
            start = _coconut.unmatched  #126 (line in Coconut source)
            end = _coconut.unmatched  #126 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, DotEdge if TYPE_CHECKING or _coconut_type(DotEdge) is _coconut_type else _coconut_checkable(DotEdge)):  #126 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, DotEdge, 'DotEdge', 3)  # type: _coconut_matched_fields  #126 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #126 (line in Coconut source)
                _coconut_match_set_name_start = _coconut_match_temp_1[0]  #126 (line in Coconut source)
                _coconut_match_set_name_end = _coconut_match_temp_1[1]  #126 (line in Coconut source)
                _coconut_case_match_check_0 = True  #126 (line in Coconut source)
        if _coconut_case_match_check_0:  #126 (line in Coconut source)
            start = _coconut_match_set_name_start  #126 (line in Coconut source)
            end = _coconut_match_set_name_end  #126 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #126 (line in Coconut source)
            return [(n, _NodeInfo({}, placed.globs, placed.path)) for n in (start, end)]  #127 (line in Coconut source)
    return []  #128 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_nodes_of)  #122 (line in Coconut source)


@_coconut_tco  #131 (line in Coconut source)
def getNodeLookup(with_globals: bool, items: _coconut.typing.Iterable[T.Any]) -> NodeLookup:  #131 (line in Coconut source)
    """
    getNodeLookup :: Bool -> NodeState n a -> NodeLookup n
    -- where each node is, and its attributes, maybe with the global ones too
    """  #135 (line in Coconut source)
    infos = collectby(  #136 (line in Coconut source)
        _coconut.operator.itemgetter((0)), (  #137 (line in Coconut source)
            info  #139 (line in Coconut source)
            for placed in _placed(NodeAttrs if with_globals else None, items, {}, ())  #140 (line in Coconut source)
            for info in _nodes_of(placed)),  #141 (line in Coconut source)
        value_func=_coconut.operator.itemgetter((1)))  #143 (line in Coconut source)
    return _coconut_tail_call_of(_sorted_mapping)(  #145 (line in Coconut source)
        ((n, (info.path, unSame((union)(info.attributes, info.globs))))  #146 (line in Coconut source)
        for n, found in infos.items()  #147 (line in Coconut source)
        for info in [reduce(_merge_nodes, found),]))  #148 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getNodeLookup)  #131 (line in Coconut source)


def getDotEdges(with_globals: bool, items: _coconut.typing.Iterable[T.Any]) -> T.List[DotEdge[T.Any]]:  #152 (line in Coconut source)
    """
    getDotEdges :: Bool -> EdgeState n a -> [DotEdge n]
    """  #155 (line in Coconut source)
    return [  #156 (line in Coconut source)
        placed.item._replace(  #157 (line in Coconut source)
            edgeAttributes=unSame(  #158 (line in Coconut source)
                (union)(toSAttr(placed.item.edgeAttributes), placed.globs)))  #159 (line in Coconut source)
        for placed in _placed(EdgeAttrs if with_globals else None, items, {}, ())  #162 (line in Coconut source)
        if (isinstance)(placed.item, DotEdge)]  #163 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getDotEdges)  #152 (line in Coconut source)


__all__ = [  #167 (line in Coconut source)
    "Path",  #168 (line in Coconut source)
    "ClusterLookup",  #169 (line in Coconut source)
    "NodeLookup",  #170 (line in Coconut source)
    "getGraphInfo",  #171 (line in Coconut source)
    "getNodeLookup",  #172 (line in Coconut source)
    "getDotEdges"]  #173 (line in Coconut source)
