#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xc38b0b8d

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../prelude-source/Data/GraphViz/Types/Graph.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.GraphViz.Types.Graph: graphs for looking things up in and for changing,
with each node's edges beside it. Every node and cluster has only one place,
and only clusters are kept, not other subgraphs.

A graph can also be taken apart into, and made from, the context of each of its
nodes, as in fgl:

    match decompose("a", graph):
        case Just((context, rest)): ...    # (context & rest) == graph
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



if TYPE_CHECKING:  #13 (line in Coconut source)
    import typing as T  #13 (line in Coconut source)
else:  #13 (line in Coconut source)
    try:  #13 (line in Coconut source)
        T = _coconut.typing  #13 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #13 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #13 (line in Coconut source)

from prelude.base.classes import alt  #15 (line in Coconut source)
from prelude.base.deriving import Ord  #16 (line in Coconut source)
from prelude.base.deriving import Read  #16 (line in Coconut source)
from prelude.base.deriving import deriving  #16 (line in Coconut source)
from prelude.base.read import lex  #17 (line in Coconut source)
from prelude.base.read import read  #17 (line in Coconut source)
from prelude.base.read import readsPrec  #17 (line in Coconut source)
from prelude.base.show import showParen  #18 (line in Coconut source)
from prelude.base.show import showsPrec  #18 (line in Coconut source)
from prelude.base.types import Just  #19 (line in Coconut source)
from prelude.base.types import Maybe  #19 (line in Coconut source)
from prelude.base.types import Nothing  #19 (line in Coconut source)
from prelude.base.types import error  #19 (line in Coconut source)
from prelude.base.types import maybe  #19 (line in Coconut source)
from prelude.base.types import snd  #19 (line in Coconut source)
from prelude.Data.GraphViz.Internal.Util import noItems  #20 (line in Coconut source)
from prelude.Data.GraphViz.Algorithms import COpts  #21 (line in Coconut source)
from prelude.Data.GraphViz.Algorithms import canonicaliseOptions  #21 (line in Coconut source)
from prelude.Data.GraphViz.Algorithms import Clustering as _Clustering  #22 (line in Coconut source)
from prelude.Data.GraphViz.Attributes.Complete import Attribute  #23 (line in Coconut source)
from prelude.Data.GraphViz.Attributes.Same import SAttrs  #24 (line in Coconut source)
from prelude.Data.GraphViz.Attributes.Same import toSAttr  #24 (line in Coconut source)
from prelude.Data.GraphViz.Attributes.Same import union  #24 (line in Coconut source)
from prelude.Data.GraphViz.Attributes.Same import unSame  #24 (line in Coconut source)
from prelude.Data.GraphViz.Parsing import Parse  #25 (line in Coconut source)
from prelude.Data.GraphViz.Printing import DotCode  #26 (line in Coconut source)
from prelude.Data.GraphViz.Printing import unqtDot  #26 (line in Coconut source)
from prelude.Data.GraphViz.Types import ClusterLookup  #27 (line in Coconut source)
from prelude.Data.GraphViz.Types import DotEdge  #27 (line in Coconut source)
from prelude.Data.GraphViz.Types import DotNode  #27 (line in Coconut source)
from prelude.Data.GraphViz.Types import DotRepr  #27 (line in Coconut source)
from prelude.Data.GraphViz.Types import EdgeAttrs  #27 (line in Coconut source)
from prelude.Data.GraphViz.Types import GlobalAttributes  #27 (line in Coconut source)
from prelude.Data.GraphViz.Types import GraphAttrs  #27 (line in Coconut source)
from prelude.Data.GraphViz.Types import GraphID  #27 (line in Coconut source)
from prelude.Data.GraphViz.Types import NodeAttrs  #27 (line in Coconut source)
from prelude.Data.GraphViz.Types import NodeLookup  #27 (line in Coconut source)
from prelude.Data.GraphViz.Types import Num  #27 (line in Coconut source)
from prelude.Data.GraphViz.Types import Str  #27 (line in Coconut source)
from prelude.Data.GraphViz.Types import unAnonymise  #27 (line in Coconut source)
from prelude.Data.GraphViz.Types import Canonical as _C  #42 (line in Coconut source)
from prelude.Data.GraphViz.Types import Generalised as _G  #43 (line in Coconut source)
from prelude.Data.GraphViz.Types.Internal.Common import partitionGlobal  #44 (line in Coconut source)
from prelude.Data.GraphViz.Types.Internal.Common import unPartitionGlobal  #44 (line in Coconut source)
from prelude.typevars import TypeForm  #48 (line in Coconut source)

if TYPE_CHECKING:  #50 (line in Coconut source)
    EdgeMap = _coconut.TypeAliasType("EdgeMap", 'T.Mapping[T.Any, T.List[_coconut.typing.Sequence[Attribute]]]')  # type: _coconut.typing.TypeAlias  #50 (line in Coconut source)
else:  #50 (line in Coconut source)
    EdgeMap = _coconut_type_alias('EdgeMap', 'T.Mapping[T.Any, T.List[_coconut.typing.Sequence[Attribute]]]', _coconut.globals())  #50 (line in Coconut source)



@deriving(Ord, Read)  #53 (line in Coconut source)
class GlobAttrs(_coconut.NamedTuple("GlobAttrs", [("graphAs", 'SAttrs'), ("nodeAs", 'SAttrs'), ("edgeAs", 'SAttrs')])):  #54 (line in Coconut source)
    """data GlobAttrs = GA {graphAs, nodeAs, edgeAs :: SAttrs}"""  #55 (line in Coconut source)


    __slots__ = ()  #54 (line in Coconut source)
    _coconut_is_data = True  #54 (line in Coconut source)
    __match_args__ = ('graphAs', 'nodeAs', 'edgeAs')  #54 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #54 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #54 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #54 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #54 (line in Coconut source)
    def __eq__(self, other):  #54 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #54 (line in Coconut source)
    def __hash__(self):  #54 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #54 (line in Coconut source)
    if not TYPE_CHECKING:  #54 (line in Coconut source)
        graphAs: SAttrs  #54 (line in Coconut source)
        nodeAs: SAttrs  #54 (line in Coconut source)
        edgeAs: SAttrs  #54 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #54 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #54 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #54 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #54 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #54 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (graphAs, nodeAs, edgeAs,) = _coconut.data_field_getters(3)  #54 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #54 (line in Coconut source)
    def __new__(cls, graphAs: SAttrs={}, nodeAs: SAttrs={}, edgeAs: SAttrs={}):  #54 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (graphAs, nodeAs, edgeAs))  #54 (line in Coconut source)
    if not TYPE_CHECKING:  #54 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2]}  #54 (line in Coconut source)
        _field_defaults = {"graphAs": __new__.__defaults__[0], "nodeAs": __new__.__defaults__[1], "edgeAs": __new__.__defaults__[2]}  #54 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('graphAs', 'nodeAs', 'edgeAs'))  #54 (line in Coconut source)

@deriving(Ord, Read)  #58 (line in Coconut source)
class NodeInfo(_coconut.NamedTuple("NodeInfo", [("cluster", 'Maybe[GraphID]'), ("attributes", '_coconut.typing.Sequence[Attribute]'), ("predecessors", 'EdgeMap'), ("successors", 'EdgeMap')])):  #59 (line in Coconut source)
    """
    data NodeInfo n = NI {_inCluster :: Maybe GraphID, _attributes :: Attributes,
                          _predecessors, _successors :: EdgeMap n}
    -- an edge from a node to itself is only one of its successors
    """  #69 (line in Coconut source)


    __slots__ = ()  #59 (line in Coconut source)
    _coconut_is_data = True  #59 (line in Coconut source)
    __match_args__ = ('cluster', 'attributes', 'predecessors', 'successors')  #59 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #59 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #59 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #59 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #59 (line in Coconut source)
    def __eq__(self, other):  #59 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #59 (line in Coconut source)
    def __hash__(self):  #59 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #59 (line in Coconut source)
    if not TYPE_CHECKING:  #59 (line in Coconut source)
        cluster: Maybe[GraphID]  #59 (line in Coconut source)
        attributes: _coconut.typing.Sequence[Attribute]  #59 (line in Coconut source)
        predecessors: EdgeMap  #59 (line in Coconut source)
        successors: EdgeMap  #59 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #59 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #59 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #59 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #59 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #59 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (cluster, attributes, predecessors, successors,) = _coconut.data_field_getters(4)  #59 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #59 (line in Coconut source)
    def __new__(cls,  #59 (line in Coconut source)
        cluster: Maybe[GraphID],  #60 (line in Coconut source)
        attributes: _coconut.typing.Sequence[Attribute],  #61 (line in Coconut source)
        predecessors: EdgeMap={},  #62 (line in Coconut source)
        successors: EdgeMap={}):  #63 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (cluster, attributes, predecessors, successors))  #59 (line in Coconut source)
    if not TYPE_CHECKING:  #59 (line in Coconut source)
        _coconut_data_defaults = {2: __new__.__defaults__[0], 3: __new__.__defaults__[1]}  #59 (line in Coconut source)
        _field_defaults = {"predecessors": __new__.__defaults__[0], "successors": __new__.__defaults__[1]}  #59 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('cluster', 'attributes', 'predecessors', 'successors'))  #59 (line in Coconut source)

@deriving(Ord, Read)  #72 (line in Coconut source)
class ClusterInfo(_coconut.NamedTuple("ClusterInfo", [("parentCluster", 'Maybe[GraphID]'), ("clusterAttrs", 'GlobAttrs')])):  #73 (line in Coconut source)
    """data ClusterInfo = CI {parentCluster :: Maybe GraphID, clusterAttrs :: GlobAttrs}"""  #77 (line in Coconut source)


    __slots__ = ()  #73 (line in Coconut source)
    _coconut_is_data = True  #73 (line in Coconut source)
    __match_args__ = ('parentCluster', 'clusterAttrs')  #73 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #73 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #73 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #73 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #73 (line in Coconut source)
    def __eq__(self, other):  #73 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #73 (line in Coconut source)
    def __hash__(self):  #73 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #73 (line in Coconut source)
    if not TYPE_CHECKING:  #73 (line in Coconut source)
        parentCluster: Maybe[GraphID]  #73 (line in Coconut source)
        clusterAttrs: GlobAttrs  #73 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #73 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #73 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #73 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #73 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #73 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (parentCluster, clusterAttrs,) = _coconut.data_field_getters(2)  #73 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #73 (line in Coconut source)
    def __new__(cls,  #73 (line in Coconut source)
        parentCluster: Maybe[GraphID]=Nothing(),  #74 (line in Coconut source)
        clusterAttrs: GlobAttrs=GlobAttrs()):  #75 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (parentCluster, clusterAttrs))  #73 (line in Coconut source)
    if not TYPE_CHECKING:  #73 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1]}  #73 (line in Coconut source)
        _field_defaults = {"parentCluster": __new__.__defaults__[0], "clusterAttrs": __new__.__defaults__[1]}  #73 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('parentCluster', 'clusterAttrs'))  #73 (line in Coconut source)

_coconut_typevar_N_0 = _coconut.typing.TypeVar("_coconut_typevar_N_0", infer_variance=True)  #81 (line in Coconut source)
if TYPE_CHECKING:  #81 (line in Coconut source)
    class _coconut_data_fields_Cntxt(_coconut.typing.Tuple['_coconut_typevar_N_0', 'Maybe[GraphID]', '_coconut.typing.Sequence[Attribute]', '_coconut.typing.Sequence[(_coconut.typing.Tuple[_coconut_typevar_N_0, _coconut.typing.Sequence[Attribute]])]', '_coconut.typing.Sequence[(_coconut.typing.Tuple[_coconut_typevar_N_0, _coconut.typing.Sequence[Attribute]])]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_N_0]):  #81 (line in Coconut source)
        __match_args__ = ('node', 'inCluster', 'attributes', 'predecessors', 'successors')  #81 (line in Coconut source)
        def __new__(cls,  #81 (line in Coconut source)
            node: '_coconut_typevar_N_0',  #82 (line in Coconut source)
            inCluster: 'Maybe[GraphID]',  #83 (line in Coconut source)
            attributes: '_coconut.typing.Sequence[Attribute]',  #84 (line in Coconut source)
            predecessors: '_coconut.typing.Sequence[(_coconut.typing.Tuple[_coconut_typevar_N_0, _coconut.typing.Sequence[Attribute]])]',  #85 (line in Coconut source)
            successors: '_coconut.typing.Sequence[(_coconut.typing.Tuple[_coconut_typevar_N_0, _coconut.typing.Sequence[Attribute]])]'):  #86 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #81 (line in Coconut source)
        @_coconut.property  #81 (line in Coconut source)
        def node(self) -> '_coconut_typevar_N_0':  #81 (line in Coconut source)
            raise _coconut.NotImplementedError()  #81 (line in Coconut source)
        @_coconut.property  #81 (line in Coconut source)
        def inCluster(self) -> 'Maybe[GraphID]':  #81 (line in Coconut source)
            raise _coconut.NotImplementedError()  #81 (line in Coconut source)
        @_coconut.property  #81 (line in Coconut source)
        def attributes(self) -> '_coconut.typing.Sequence[Attribute]':  #81 (line in Coconut source)
            raise _coconut.NotImplementedError()  #81 (line in Coconut source)
        @_coconut.property  #81 (line in Coconut source)
        def predecessors(self) -> '_coconut.typing.Sequence[(_coconut.typing.Tuple[_coconut_typevar_N_0, _coconut.typing.Sequence[Attribute]])]':  #81 (line in Coconut source)
            raise _coconut.NotImplementedError()  #81 (line in Coconut source)
        @_coconut.property  #81 (line in Coconut source)
        def successors(self) -> '_coconut.typing.Sequence[(_coconut.typing.Tuple[_coconut_typevar_N_0, _coconut.typing.Sequence[Attribute]])]':  #81 (line in Coconut source)
            raise _coconut.NotImplementedError()  #81 (line in Coconut source)
else:  #81 (line in Coconut source)
    class _coconut_data_fields_Cntxt(_coconut.NamedTuple("Cntxt", [("node", '_coconut_typevar_N_0'), ("inCluster", 'Maybe[GraphID]'), ("attributes", '_coconut.typing.Sequence[Attribute]'), ("predecessors", '_coconut.typing.Sequence[(_coconut.typing.Tuple[_coconut_typevar_N_0, _coconut.typing.Sequence[Attribute]])]'), ("successors", '_coconut.typing.Sequence[(_coconut.typing.Tuple[_coconut_typevar_N_0, _coconut.typing.Sequence[Attribute]])]')]), _coconut.typing.Generic[_coconut_typevar_N_0]):  #81 (line in Coconut source)
        __slots__ = ()  #81 (line in Coconut source)
@deriving(Ord, Read)  #80 (line in Coconut source)
class Cntxt(_coconut_data_fields_Cntxt[_coconut_typevar_N_0], _coconut.typing.Generic[_coconut_typevar_N_0]):  #81 (line in Coconut source)
    """
    data Context n = Cntxt {node :: n, inCluster :: Maybe GraphID, attributes :: Attributes,
                            predecessors, successors :: [(n, Attributes)]}
    -- a node, with its edges to the other nodes in a graph
    """  #92 (line in Coconut source)
    __slots__ = ()  #81 (line in Coconut source)
    _coconut_is_data = True  #81 (line in Coconut source)
    __match_args__ = ('node', 'inCluster', 'attributes', 'predecessors', 'successors')  #81 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #81 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #81 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #81 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #81 (line in Coconut source)
    def __eq__(self, other):  #81 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #81 (line in Coconut source)
    def __hash__(self):  #81 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #81 (line in Coconut source)
    if not TYPE_CHECKING:  #81 (line in Coconut source)
        node: _coconut_typevar_N_0  #81 (line in Coconut source)
        inCluster: Maybe[GraphID]  #81 (line in Coconut source)
        attributes: _coconut.typing.Sequence[Attribute]  #81 (line in Coconut source)
        predecessors: _coconut.typing.Sequence[(_coconut.typing.Tuple[_coconut_typevar_N_0, _coconut.typing.Sequence[Attribute]])]  #81 (line in Coconut source)
        successors: _coconut.typing.Sequence[(_coconut.typing.Tuple[_coconut_typevar_N_0, _coconut.typing.Sequence[Attribute]])]  #81 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #81 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #81 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #81 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #81 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #81 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #81 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (node, inCluster, attributes, predecessors, successors,) = _coconut.data_field_getters(5)  #81 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #81 (line in Coconut source)
    def __new__(cls,  #81 (line in Coconut source)
        node: _coconut_typevar_N_0,  #82 (line in Coconut source)
        inCluster: Maybe[GraphID]=Nothing(),  #83 (line in Coconut source)
        attributes: _coconut.typing.Sequence[Attribute]=noItems,  #84 (line in Coconut source)
        predecessors: _coconut.typing.Sequence[(_coconut.typing.Tuple[_coconut_typevar_N_0, _coconut.typing.Sequence[Attribute]])]=noItems,  #85 (line in Coconut source)
        successors: _coconut.typing.Sequence[(_coconut.typing.Tuple[_coconut_typevar_N_0, _coconut.typing.Sequence[Attribute]])]=noItems):  #86 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (node, inCluster, attributes, predecessors, successors))  #81 (line in Coconut source)
    if not TYPE_CHECKING:  #81 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0], 2: __new__.__defaults__[1], 3: __new__.__defaults__[2], 4: __new__.__defaults__[3]}  #81 (line in Coconut source)
        _field_defaults = {"inCluster": __new__.__defaults__[0], "attributes": __new__.__defaults__[1], "predecessors": __new__.__defaults__[2], "successors": __new__.__defaults__[3]}  #81 (line in Coconut source)
    __record_syntax__ = True  #93 (line in Coconut source)

    @_coconut_tco  #95 (line in Coconut source)
    def __and__(self, graph: DotGraph[T.Any]) -> DotGraph[_coconut_typevar_N_0]:  #95 (line in Coconut source)
        """
        (&) :: Ord n => Context n -> DotGraph n -> DotGraph n
        -- the graph with this node, whose edges are to nodes that it has
        """  #99 (line in Coconut source)
        before = _edge_map(self.predecessors)  #100 (line in Coconut source)
        after = _edge_map(self.successors)  #101 (line in Coconut source)
        n = self.node  #102 (line in Coconut source)
        added = addNode(n, self.inCluster, self.attributes, graph)  #103 (line in Coconut source)
        return _coconut_tail_call_of(added._replace)(  #104 (line in Coconut source)
            values=frozendict({  #105 (line in Coconut source)
                m: info._replace(predecessors=before, successors=after)  #106 (line in Coconut source)
                if m == n  #107 (line in Coconut source)
                else info._replace(  #108 (line in Coconut source)
                    predecessors=_more_edges(  #109 (line in Coconut source)
                        {n: after[m]} if m in after else {}, info.predecessors),  #110 (line in Coconut source)
                    successors=_more_edges(  #112 (line in Coconut source)
                        {n: before[m]} if m in before else {}, info.successors))  #113 (line in Coconut source)
                for m, info in added.values.items()}))  #116 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('node', 'inCluster', 'attributes', 'predecessors', 'successors'))  #104 (line in Coconut source)

_coconut_typevar_N_1 = _coconut.typing.TypeVar("_coconut_typevar_N_1", infer_variance=True)  #121 (line in Coconut source)
if TYPE_CHECKING:  #121 (line in Coconut source)
    Context = _coconut.TypeAliasType("Context", 'Cntxt[_coconut_typevar_N_1]', type_params=(_coconut_typevar_N_1,))  # type: _coconut.typing.TypeAlias  #121 (line in Coconut source)
else:  #121 (line in Coconut source)
    Context = _coconut_type_alias('Context', 'Cntxt[_coconut_typevar_N_1]', _coconut.globals(), None, None, (_coconut_typevar_N_1,))  #121 (line in Coconut source)



_coconut_typevar_N_2 = _coconut.typing.TypeVar("_coconut_typevar_N_2", infer_variance=True)  #124 (line in Coconut source)

def adjacent(context: Context[_coconut_typevar_N_2]) -> T.List[DotEdge[_coconut_typevar_N_2]]:  #124 (line in Coconut source)
    """
    adjacent :: Context n -> [DotEdge n]
    """  #127 (line in Coconut source)
    return [*(  #128 (line in Coconut source)
            DotEdge(n, context.node, attributes)  #130 (line in Coconut source)
            for n, attributes in context.predecessors),  #131 (line in Coconut source)
        *(DotEdge(context.node, n, attributes) for n, attributes in context.successors)]  #133 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(adjacent)  #124 (line in Coconut source)


_coconut_typevar_N_3 = _coconut.typing.TypeVar("_coconut_typevar_N_3", infer_variance=True)  #137 (line in Coconut source)
_coconut_typevar_M_0 = _coconut.typing.TypeVar("_coconut_typevar_M_0", infer_variance=True)  #166 (line in Coconut source)
if TYPE_CHECKING:  #137 (line in Coconut source)
    class _coconut_data_fields_DotGraph(_coconut.typing.Tuple['bool', 'bool', 'Maybe[GraphID]', 'GlobAttrs', 'T.Mapping[GraphID, ClusterInfo]', 'T.Mapping[_coconut_typevar_N_3, NodeInfo]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_N_3]):  #137 (line in Coconut source)
        __match_args__ = ('strictGraph', 'directedGraph', 'graphID', 'graphAttrs', 'clusters', 'values')  #137 (line in Coconut source)
        def __new__(cls,  #137 (line in Coconut source)
            strictGraph: 'bool',  #138 (line in Coconut source)
            directedGraph: 'bool',  #139 (line in Coconut source)
            graphID: 'Maybe[GraphID]',  #140 (line in Coconut source)
            graphAttrs: 'GlobAttrs',  #141 (line in Coconut source)
            clusters: 'T.Mapping[GraphID, ClusterInfo]',  #142 (line in Coconut source)
            values: 'T.Mapping[_coconut_typevar_N_3, NodeInfo]'):  #143 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #137 (line in Coconut source)
        @_coconut.property  #137 (line in Coconut source)
        def strictGraph(self) -> 'bool':  #137 (line in Coconut source)
            raise _coconut.NotImplementedError()  #137 (line in Coconut source)
        @_coconut.property  #137 (line in Coconut source)
        def directedGraph(self) -> 'bool':  #137 (line in Coconut source)
            raise _coconut.NotImplementedError()  #137 (line in Coconut source)
        @_coconut.property  #137 (line in Coconut source)
        def graphID(self) -> 'Maybe[GraphID]':  #137 (line in Coconut source)
            raise _coconut.NotImplementedError()  #137 (line in Coconut source)
        @_coconut.property  #137 (line in Coconut source)
        def graphAttrs(self) -> 'GlobAttrs':  #137 (line in Coconut source)
            raise _coconut.NotImplementedError()  #137 (line in Coconut source)
        @_coconut.property  #137 (line in Coconut source)
        def clusters(self) -> 'T.Mapping[GraphID, ClusterInfo]':  #137 (line in Coconut source)
            raise _coconut.NotImplementedError()  #137 (line in Coconut source)
        @_coconut.property  #137 (line in Coconut source)
        def values(self) -> 'T.Mapping[_coconut_typevar_N_3, NodeInfo]':  #137 (line in Coconut source)
            raise _coconut.NotImplementedError()  #137 (line in Coconut source)
else:  #137 (line in Coconut source)
    class _coconut_data_fields_DotGraph(_coconut.NamedTuple("DotGraph", [("strictGraph", 'bool'), ("directedGraph", 'bool'), ("graphID", 'Maybe[GraphID]'), ("graphAttrs", 'GlobAttrs'), ("clusters", 'T.Mapping[GraphID, ClusterInfo]'), ("values", 'T.Mapping[_coconut_typevar_N_3, NodeInfo]')]), _coconut.typing.Generic[_coconut_typevar_N_3]):  #137 (line in Coconut source)
        __slots__ = ()  #137 (line in Coconut source)
class DotGraph(_coconut_data_fields_DotGraph[_coconut_typevar_N_3],  #137 (line in Coconut source)
    DotRepr[_coconut_typevar_N_3], _coconut.typing.Generic[_coconut_typevar_N_3]):  #144 (line in Coconut source)
    """
    data DotGraph n
    -- make these with mkGraph, fromCanonical, and the functions here
    """  #148 (line in Coconut source)

    __slots__ = ()  #137 (line in Coconut source)
    _coconut_is_data = True  #137 (line in Coconut source)
    __match_args__ = ('strictGraph', 'directedGraph', 'graphID', 'graphAttrs', 'clusters', 'values')  #137 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #137 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #137 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #137 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #137 (line in Coconut source)
    def __eq__(self, other):  #137 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #137 (line in Coconut source)
    def __hash__(self):  #137 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #137 (line in Coconut source)
    if not TYPE_CHECKING:  #137 (line in Coconut source)
        strictGraph: bool  #137 (line in Coconut source)
        directedGraph: bool  #137 (line in Coconut source)
        graphID: Maybe[GraphID]  #137 (line in Coconut source)
        graphAttrs: GlobAttrs  #137 (line in Coconut source)
        clusters: T.Mapping[GraphID, ClusterInfo]  #137 (line in Coconut source)
        values: T.Mapping[_coconut_typevar_N_3, NodeInfo]  #137 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #137 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #137 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #137 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #137 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #137 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #137 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (strictGraph, directedGraph, graphID, graphAttrs, clusters, values,) = _coconut.data_field_getters(6)  #137 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #137 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #137 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #137 (line in Coconut source)
        __iter_getitem__ = None  #137 (line in Coconut source)
    def __new__(cls,  #137 (line in Coconut source)
        strictGraph: bool=False,  #138 (line in Coconut source)
        directedGraph: bool=True,  #139 (line in Coconut source)
        graphID: Maybe[GraphID]=Nothing(),  #140 (line in Coconut source)
        graphAttrs: GlobAttrs=GlobAttrs(),  #141 (line in Coconut source)
        clusters: T.Mapping[GraphID, ClusterInfo]=frozendict(),  #142 (line in Coconut source)
        values: T.Mapping[_coconut_typevar_N_3, NodeInfo]=frozendict()):  #143 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (strictGraph, directedGraph, graphID, graphAttrs, clusters, values))  #137 (line in Coconut source)
    if not TYPE_CHECKING:  #137 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4], 5: __new__.__defaults__[5]}  #137 (line in Coconut source)
        _field_defaults = {"strictGraph": __new__.__defaults__[0], "directedGraph": __new__.__defaults__[1], "graphID": __new__.__defaults__[2], "graphAttrs": __new__.__defaults__[3], "clusters": __new__.__defaults__[4], "values": __new__.__defaults__[5]}  #137 (line in Coconut source)

    @_coconut_tco  #150 (line in Coconut source)
    def __show__(self) -> str:  #150 (line in Coconut source)
        return _coconut_tail_call_of(self.__showsPrec__(0))("")  #150 (line in Coconut source)


    @_coconut_tco  #152 (line in Coconut source)
    def __showsPrec__(self, prec: int) -> _coconut.typing.Callable[[str], str]:  #152 (line in Coconut source)
        return _coconut_tail_call_of(showParen)(  #153 (line in Coconut source)
            prec > 10,  #154 (line in Coconut source)
            lambda s: "fromCanonical " + showsPrec(11, toCanonical(self))(s))  #155 (line in Coconut source)


    @staticmethod  #158 (line in Coconut source)
    def __readsPrec__(d: int, s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[DotGraph[T.Any], str])]:  #159 (line in Coconut source)
        return [(fromDotRepr(read(after.removesuffix(rest), _C.DotGraph)), rest)  #160 (line in Coconut source)
            for word, after in lex(s)  #161 (line in Coconut source)
            if word == "fromCanonical"  #162 (line in Coconut source)
            for rest in {rest for _, rest in readsPrec(11, after)}]  #163 (line in Coconut source)


    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_N_3], _coconut_typevar_M_0]) -> DotGraph[_coconut_typevar_M_0]:  #166 (line in Coconut source)
        return DotGraph(  #167 (line in Coconut source)
            *self[:5],  #168 (line in Coconut source)
            frozendict({  #169 (line in Coconut source)
                func(n): info._replace(  #170 (line in Coconut source)
                    predecessors=_over_keys(func, info.predecessors),  #171 (line in Coconut source)
                    successors=_over_keys(func, info.successors))  #172 (line in Coconut source)
                for n, info in self.values.items()}))  #174 (line in Coconut source)


    @staticmethod  #178 (line in Coconut source)
    @_coconut_tco  #179 (line in Coconut source)
    def __fromCanonical__(  #179 (line in Coconut source)
        graph: _C.DotGraph[T.Any]  #180 (line in Coconut source)
        ) -> DotGraph[T.Any]:  #181 (line in Coconut source)
        return _coconut_tail_call_of(fromDotRepr)(graph)  #181 (line in Coconut source)


    @staticmethod  #183 (line in Coconut source)
    @_coconut_tco  #184 (line in Coconut source)
    def __fromGeneralised__(  #184 (line in Coconut source)
        graph: _G.DotGraph[T.Any]  #185 (line in Coconut source)
        ) -> DotGraph[T.Any]:  #186 (line in Coconut source)
        return _coconut_tail_call_of(fromDotRepr)(graph)  #186 (line in Coconut source)


    def __graphStructureInformation__(self) -> (_coconut.typing.Tuple[GlobalAttributes, ClusterLookup]):  #188 (line in Coconut source)
        _coconut_where_globs_0, _coconut_where_theirs_0 = _all_attributes(((lambda _coconut_obj: _coconut_obj.graphAs) if TYPE_CHECKING else _coconut.operator.attrgetter("graphAs")), self)  #195 (line in Coconut source)
        _coconut_where_paths_0 = {name: tuple(map(Just, path)) for name, path in _paths(self).items()}  #196 (line in Coconut source)

        return (GraphAttrs(unSame(_coconut_where_globs_0)),  #189 (line in Coconut source)
            frozendict({  #190 (line in Coconut source)
                Just(name): ([_coconut_where_paths_0[name][:-1],], GraphAttrs(unSame(_coconut_where_theirs_0[name])))  #191 (line in Coconut source)
                for name in sorted(self.clusters)}))  #192 (line in Coconut source)


    @_coconut_tco  #198 (line in Coconut source)
    def __nodeInformation__(self, with_globals: bool) -> NodeLookup:  #198 (line in Coconut source)
        _coconut_where_globs_1, _coconut_where_theirs_1 = _all_attributes(((lambda _coconut_obj: _coconut_obj.nodeAs) if TYPE_CHECKING else _coconut.operator.attrgetter("nodeAs")), self)  #211 (line in Coconut source)
        _coconut_where_paths_1 = {name: tuple(map(Just, path)) for name, path in _paths(self).items()}  #212 (line in Coconut source)

        return _coconut_tail_call_of(frozendict)({  #199 (line in Coconut source)
            n: (  #200 (line in Coconut source)
                maybe((), _coconut_where_paths_1.__getitem__, info.cluster),  #201 (line in Coconut source)
                unSame(  #202 (line in Coconut source)
                    (union)(  #204 (line in Coconut source)
                    toSAttr(info.attributes),  #203 (line in Coconut source)
                    maybe(_coconut_where_globs_1, _coconut_where_theirs_1.__getitem__, info.cluster)))  #204 (line in Coconut source)
                if with_globals  #206 (line in Coconut source)
                else info.attributes)  #207 (line in Coconut source)
            for n, info in _by_key(self.values)})  #209 (line in Coconut source)


    def __edgeInformation__(self, with_globals: bool) -> T.List[DotEdge[_coconut_typevar_N_3]]:  #214 (line in Coconut source)
        return [DotEdge(  #215 (line in Coconut source)
                n,  #216 (line in Coconut source)
                other,  #217 (line in Coconut source)
                unSame((union)(toSAttr(attributes), self.graphAttrs.edgeAs))  #218 (line in Coconut source)
                if with_globals  #219 (line in Coconut source)
                else attributes)  #220 (line in Coconut source)
            for n, info in _by_key(self.values)  #222 (line in Coconut source)
            for other, attributes in _edges_in(info.successors)]  #223 (line in Coconut source)


    @_coconut_tco  #226 (line in Coconut source)
    def __unqtDot__(self) -> DotCode:  #226 (line in Coconut source)
        return _coconut_tail_call_of(unqtDot)(toCanonical(self))  #226 (line in Coconut source)


    @_coconut_tco  #228 (line in Coconut source)
    def __toDot__(self) -> DotCode:  #228 (line in Coconut source)
        return _coconut_tail_call_of(unqtDot)(self)  #228 (line in Coconut source)


    @staticmethod  #230 (line in Coconut source)
    @_coconut_tco  #231 (line in Coconut source)
    def __parseUnqt__(tp: TypeForm[T.Any]=str) -> Parse[DotGraph[T.Any]]:  #231 (line in Coconut source)
        return _coconut_tail_call_of(_G.DotGraph.__parseUnqt__(tp).__fmap__)(fromDotRepr)  #232 (line in Coconut source)


    @staticmethod  #234 (line in Coconut source)
    @_coconut_tco  #235 (line in Coconut source)
    def __parse__(tp: TypeForm[T.Any]=str) -> Parse[DotGraph[T.Any]]:  #235 (line in Coconut source)
        return _coconut_tail_call_of(DotGraph.__parseUnqt__)(tp)  #236 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('strictGraph', 'directedGraph', 'graphID', 'graphAttrs', 'clusters', 'values'))  #235 (line in Coconut source)

_coconut_typevar_K_0 = _coconut.typing.TypeVar("_coconut_typevar_K_0", infer_variance=True)  #240 (line in Coconut source)
_coconut_typevar_V_0 = _coconut.typing.TypeVar("_coconut_typevar_V_0", infer_variance=True)  #240 (line in Coconut source)

def _by_key(mapping: T.Mapping[_coconut_typevar_K_0, _coconut_typevar_V_0]) -> T.List[(_coconut.typing.Tuple[_coconut_typevar_K_0, _coconut_typevar_V_0])]:  #240 (line in Coconut source)
    return sorted(mapping.items(), key=_coconut.operator.itemgetter((0)))  # type: ignore  #241 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_by_key)  #240 (line in Coconut source)


def _over_keys(  #244 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any], T.Any],  #245 (line in Coconut source)
    mapping: T.Mapping[T.Any, T.Any]  #246 (line in Coconut source)
    ) -> T.Mapping[T.Any, T.Any]:  #247 (line in Coconut source)
    return {func(n): x for n, x in mapping.items()}  #248 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_over_keys)  #244 (line in Coconut source)


def _edges_in(edges: EdgeMap) -> T.List[(_coconut.typing.Tuple[T.Any, _coconut.typing.Sequence[Attribute]])]:  #251 (line in Coconut source)
    """fromMap: each edge by itself."""  #252 (line in Coconut source)
    return [(n, attributes) for n, found in _by_key(edges) for attributes in found]  #253 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_edges_in)  #251 (line in Coconut source)


def _edge_map(edges: _coconut.typing.Iterable[(_coconut.typing.Tuple[T.Any, _coconut.typing.Sequence[Attribute]])]) -> EdgeMap:  #256 (line in Coconut source)
    """toMap: the edges by the nodes that they're to."""  #257 (line in Coconut source)
    return dict(collectby(_coconut.operator.itemgetter((0)), edges, value_func=_coconut.operator.itemgetter((1))))  #258 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_edge_map)  #256 (line in Coconut source)


def _more_edges(edges: EdgeMap, others: EdgeMap) -> EdgeMap:  #261 (line in Coconut source)
    return {**others, **{n: [*found, *others.get(n, [])] for n, found in edges.items()}}  #262 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_more_edges)  #261 (line in Coconut source)


_coconut_typevar_K_1 = _coconut.typing.TypeVar("_coconut_typevar_K_1", infer_variance=True)  #265 (line in Coconut source)
_coconut_typevar_V_1 = _coconut.typing.TypeVar("_coconut_typevar_V_1", infer_variance=True)  #265 (line in Coconut source)

def _without_key(key: _coconut_typevar_K_1, mapping: T.Mapping[_coconut_typevar_K_1, _coconut_typevar_V_1]) -> T.Mapping[_coconut_typevar_K_1, _coconut_typevar_V_1]:  #265 (line in Coconut source)
    return {k: x for k, x in mapping.items() if k != key}  #266 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_without_key)  #265 (line in Coconut source)


_coconut_typevar_K_2 = _coconut.typing.TypeVar("_coconut_typevar_K_2", infer_variance=True)  #269 (line in Coconut source)
_coconut_typevar_V_2 = _coconut.typing.TypeVar("_coconut_typevar_V_2", infer_variance=True)  #269 (line in Coconut source)

@_coconut_tco  #270 (line in Coconut source)
def _adjust(func: _coconut.typing.Callable[[_coconut_typevar_V_2], _coconut_typevar_V_2], key: _coconut_typevar_K_2, mapping: T.Mapping[_coconut_typevar_K_2, _coconut_typevar_V_2]) -> T.Mapping[_coconut_typevar_K_2, _coconut_typevar_V_2]:  #269 (line in Coconut source)
    """The mapping with a function of what's at a key, if there is something."""  #270 (line in Coconut source)
    if key in mapping:  #271 (line in Coconut source)
        return _coconut_tail_call_of(frozendict)({**mapping, key: func(mapping[key])})  #271 (line in Coconut source)
    return mapping  #271 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_adjust)  #269 (line in Coconut source)


@_coconut_tco  #274 (line in Coconut source)
def _globs(statements: _coconut.typing.Iterable[GlobalAttributes]) -> GlobAttrs:  #274 (line in Coconut source)
    return _coconut_tail_call_of(GlobAttrs)(*map(toSAttr, partitionGlobal(statements)))  #275 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_globs)  #274 (line in Coconut source)


def _from_globs(globs: GlobAttrs) -> T.List[GlobalAttributes]:  #278 (line in Coconut source)
    return [statement for statement in unPartitionGlobal(*map(unSame, globs)) if statement.attrs]  #279 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_from_globs)  #278 (line in Coconut source)


def _paths(graph: DotGraph[T.Any]) -> T.Mapping[GraphID, T.Tuple[GraphID, ...]]:  #283 (line in Coconut source)
    """Each cluster, after the ones that it's in."""  #284 (line in Coconut source)
    return {name: tuple(_ancestors(graph, name))[::-1] for name in graph.clusters}  #285 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_paths)  #283 (line in Coconut source)


@_coconut_tco  #288 (line in Coconut source)
def _ancestors(graph: DotGraph[T.Any], name: GraphID) -> _coconut.typing.Iterable[GraphID]:  #288 (line in Coconut source)
    return _coconut_tail_call_of(unfold)(_coconut_lambda_partial(  #289 (line in Coconut source)
        maybe, None, lambda c: (c, graph.clusters[c].parentCluster)),  #290 (line in Coconut source)
        Just(name))  #291 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_ancestors)  #288 (line in Coconut source)


def _all_attributes(  #295 (line in Coconut source)
    which: _coconut.typing.Callable[[GlobAttrs], SAttrs],  #296 (line in Coconut source)
    graph: DotGraph[T.Any]) -> (  #297 (line in Coconut source)
    _coconut.typing.Tuple[SAttrs, T.Mapping[GraphID, SAttrs]]):  #298 (line in Coconut source)
    """The graph's global attributes, and each cluster's, with those of what it's in."""  #299 (line in Coconut source)
    _coconut_where_globs_2 = which(graph.graphAttrs)  #311 (line in Coconut source)


    # To and from the other kinds of graphs:


    return (  #300 (line in Coconut source)
        _coconut_where_globs_2, {  #301 (line in Coconut source)
            name: reduce(  #303 (line in Coconut source)
                lambda outer, c: (union)(which(graph.clusters[c].clusterAttrs), outer),  #304 (line in Coconut source)
                path, _coconut_where_globs_2)  #305 (line in Coconut source)
            for name, path in _paths(graph).items()})  #308 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_all_attributes)  #295 (line in Coconut source)


_coconut_typevar_N_4 = _coconut.typing.TypeVar("_coconut_typevar_N_4", infer_variance=True)  #317 (line in Coconut source)

@_coconut_tco  #321 (line in Coconut source)
def toCanonical(graph: DotGraph[_coconut_typevar_N_4]) -> _C.DotGraph[_coconut_typevar_N_4]:  #317 (line in Coconut source)
    """
    toCanonical :: DotGraph n -> DotGraph n
    -- without grouping any attributes together
    """  #321 (line in Coconut source)
    _coconut_where_paths_2 = _paths(graph)  #333 (line in Coconut source)
    _coconut_where_subs_0, _coconut_where_nodes_0 = _Clustering.clustersToNodes(  #334 (line in Coconut source)
        _coconut_partial(_within, _coconut_where_paths_2),  #335 (line in Coconut source)
        lambda _: True,  #336 (line in Coconut source)
        ident,  #337 (line in Coconut source)
        lambda name: _from_globs(graph.clusters[name].clusterAttrs),  #338 (line in Coconut source)
        _coconut.operator.itemgetter((1)),  #339 (line in Coconut source)
        _by_key(graph.values))  #340 (line in Coconut source)


    return _coconut_tail_call_of(_C.DotGraph)(  #322 (line in Coconut source)
        graph.strictGraph,  #323 (line in Coconut source)
        graph.directedGraph,  #324 (line in Coconut source)
        graph.graphID,  #325 (line in Coconut source)
        _C.DotStmts(  #326 (line in Coconut source)
            _from_globs(graph.graphAttrs),  #327 (line in Coconut source)
            _coconut_where_subs_0, _coconut_where_nodes_0,  #329 (line in Coconut source)
            graph.__edgeInformation__(False)))  #330 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(toCanonical)  #317 (line in Coconut source)


_coconut_typevar_N_5 = _coconut.typing.TypeVar("_coconut_typevar_N_5", infer_variance=True)  #344 (line in Coconut source)

@_coconut_tco  #348 (line in Coconut source)
def fromDotRepr(graph: DotRepr[_coconut_typevar_N_5]) -> DotGraph[_coconut_typevar_N_5]:  #344 (line in Coconut source)
    """
    fromDotRepr :: DotRepr dg n => dg n -> DotGraph n
    -- canonicalises the graph first, with numbers for clusters without names
    """  #348 (line in Coconut source)
    return _coconut_tail_call_of(unsafeFromCanonical)(  #349 (line in Coconut source)
        canonicaliseOptions(COpts(edgesInClusters=False), unAnonymise(graph)))  #350 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromDotRepr)  #344 (line in Coconut source)


_coconut_typevar_N_6 = _coconut.typing.TypeVar("_coconut_typevar_N_6", infer_variance=True)  #354 (line in Coconut source)

def unsafeFromCanonical(graph: _C.DotGraph[_coconut_typevar_N_6]) -> DotGraph[_coconut_typevar_N_6]:  #354 (line in Coconut source)
    """
    unsafeFromCanonical :: Ord n => DotGraph n -> DotGraph n
    -- for a canonical graph that has each node and cluster (all with names)
    --  in one place, and edges only outside of the clusters
    """  #359 (line in Coconut source)
    _coconut_where_statements_0 = graph.graphStatements  #376 (line in Coconut source)
    _coconut_where_outgoing_0 = collectby(  #377 (line in Coconut source)
        ((lambda _coconut_obj: _coconut_obj.fromNode) if TYPE_CHECKING else _coconut.operator.attrgetter("fromNode")),  #378 (line in Coconut source)
        _coconut_where_statements_0.edgeStmts,  #379 (line in Coconut source)
        value_func=lambda e: (e.toNode, e.edgeAttributes))  #380 (line in Coconut source)
    _coconut_where_incoming_0 = collectby(  #382 (line in Coconut source)
        ((lambda _coconut_obj: _coconut_obj.toNode) if TYPE_CHECKING else _coconut.operator.attrgetter("toNode")),  #383 (line in Coconut source)
        _coconut_where_statements_0.edgeStmts,  #384 (line in Coconut source)
        value_func=lambda e: (e.fromNode, e.edgeAttributes))  #385 (line in Coconut source)


    return DotGraph(  #360 (line in Coconut source)
        graph.strictGraph,  #361 (line in Coconut source)
        graph.directedGraph,  #362 (line in Coconut source)
        graph.graphID,  #363 (line in Coconut source)
        _globs(_coconut_where_statements_0.attrStmts),  #364 (line in Coconut source)
        frozendict(_clusters_in(Nothing(), _coconut_where_statements_0)),  #365 (line in Coconut source)
        frozendict({  #366 (line in Coconut source)
            n: NodeInfo(  #367 (line in Coconut source)
                name,  #368 (line in Coconut source)
                attributes,  #369 (line in Coconut source)
                _without_key(n, _edge_map(_coconut_where_incoming_0.get(n, []))),  #370 (line in Coconut source)
                _edge_map(_coconut_where_outgoing_0.get(n, [])))  #371 (line in Coconut source)
            for n, (name, attributes) in _nodes_in(Nothing(), _coconut_where_statements_0)}))  #373 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(unsafeFromCanonical)  #354 (line in Coconut source)


def _clusters_in(  #389 (line in Coconut source)
    parent: Maybe[GraphID],  #390 (line in Coconut source)
    statements: _C.DotStmts[T.Any]) -> _coconut.typing.Iterable[(_coconut.typing.Tuple[GraphID, ClusterInfo])]:  #391 (line in Coconut source)
    return (found for sub in statements.subGraphs for found in _coconut_chain(_coconut.next(_coconut_lazy_list(_coconut_func() for _coconut_func in (lambda: [(sub.subGraphID.x, ClusterInfo(parent, _globs(sub.subGraphStmts.attrStmts))),], lambda: _clusters_in(sub.subGraphID, sub.subGraphStmts))) for sub in (sub,))))  # type: ignore  #393 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_clusters_in)  #389 (line in Coconut source)


def _nodes_in(  #405 (line in Coconut source)
    parent: Maybe[GraphID],  #406 (line in Coconut source)
    statements: _C.DotStmts[T.Any]) -> _coconut.typing.Iterable[(_coconut.typing.Tuple[T.Any, (_coconut.typing.Tuple[Maybe[GraphID], _coconut.typing.Sequence[Attribute]])])]:  #407 (line in Coconut source)
    return _coconut_chain(_coconut_lazy_list(_coconut_func() for _coconut_func in (lambda: ((node.nodeID, (parent, node.nodeAttributes)) for node in statements.nodeStmts), lambda: (  #409 (line in Coconut source)
        found  #410 (line in Coconut source)
        for sub in statements.subGraphs  #411 (line in Coconut source)
        for found in _nodes_in(sub.subGraphID, sub.subGraphStmts)))))  #412 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_nodes_in)  #405 (line in Coconut source)


def _within(  #416 (line in Coconut source)
    paths: T.Mapping[GraphID, T.Tuple[GraphID, ...]],  #417 (line in Coconut source)
    node: (_coconut.typing.Tuple[T.Any, NodeInfo])  #418 (line in Coconut source)
    ) -> _Clustering.NodeCluster[GraphID, (_coconut.typing.Tuple[T.Any, _coconut.typing.Sequence[Attribute]])]:  #419 (line in Coconut source)
    """A node in the clusters around it."""  #420 (line in Coconut source)
    _coconut_where_n_0, _coconut_where_info_0 = node  #426 (line in Coconut source)


    # Making graphs:


    #: emptyGraph :: DotGraph n
    #: -- a directed one without a name
    return reduce(  #421 (line in Coconut source)
        lambda inside, name: _Clustering.C(name, inside),  #422 (line in Coconut source)
        maybe((), lambda name: paths[name][::-1], _coconut_where_info_0.cluster),  #423 (line in Coconut source)
        _Clustering.N((_coconut_where_n_0, _coconut_where_info_0.attributes)))  #424 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_within)  #416 (line in Coconut source)


emptyGraph: DotGraph[T.Any] = DotGraph()  #434 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #434 (line in Coconut source)


_coconut_typevar_N_7 = _coconut.typing.TypeVar("_coconut_typevar_N_7", infer_variance=True)  #437 (line in Coconut source)

@_coconut_tco  #441 (line in Coconut source)
def mkGraph(nodes: _coconut.typing.Iterable[DotNode[_coconut_typevar_N_7]], edges: _coconut.typing.Iterable[DotEdge[_coconut_typevar_N_7]]) -> DotGraph[_coconut_typevar_N_7]:  #437 (line in Coconut source)
    """
    mkGraph :: Ord n => [DotNode n] -> [DotEdge n] -> DotGraph n
    -- edges are only kept if both of their nodes are there
    """  #441 (line in Coconut source)
    _coconut_where_infos_0 = {  #459 (line in Coconut source)
        n: reduce(lambda old, new: (union)(toSAttr(new), old), found, {})  #460 (line in Coconut source)
        for n, found in collectby(((lambda _coconut_obj: _coconut_obj.nodeID) if TYPE_CHECKING else _coconut.operator.attrgetter("nodeID")), nodes, value_func=((lambda _coconut_obj: _coconut_obj.nodeAttributes) if TYPE_CHECKING else _coconut.operator.attrgetter("nodeAttributes"))).items()}  #461 (line in Coconut source)


    return _coconut_tail_call_of(unsafeFromCanonical)(  #442 (line in Coconut source)
        _C.DotGraph(  #443 (line in Coconut source)
            False,  #444 (line in Coconut source)
            True,  #445 (line in Coconut source)
            Nothing(),  #446 (line in Coconut source)
            _C.DotStmts([], [],  #447 (line in Coconut source)
                [DotNode(n, unSame(attributes)) for n, attributes in _coconut_where_infos_0.items()], [  #450 (line in Coconut source)
                    edge  #452 (line in Coconut source)
                    for edge in edges  #453 (line in Coconut source)
                    if edge.fromNode in _coconut_where_infos_0 and edge.toNode in _coconut_where_infos_0])))  #454 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkGraph)  #437 (line in Coconut source)


_coconut_typevar_N_8 = _coconut.typing.TypeVar("_coconut_typevar_N_8", infer_variance=True)  #465 (line in Coconut source)

def composeList(contexts: _coconut.typing.Sequence[Context[_coconut_typevar_N_8]]) -> DotGraph[_coconut_typevar_N_8]:  #465 (line in Coconut source)
    """
    composeList :: Ord n => [Context n] -> DotGraph n
    """  #468 (line in Coconut source)
    return reduce(lambda graph, context: context & graph, contexts[::-1], emptyGraph)  #469 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(composeList)  #465 (line in Coconut source)


_coconut_typevar_N_9 = _coconut.typing.TypeVar("_coconut_typevar_N_9", infer_variance=True)  #472 (line in Coconut source)

@_coconut_tco  #482 (line in Coconut source)
def addNode(  #472 (line in Coconut source)
    n: _coconut_typevar_N_9,  #473 (line in Coconut source)
    name: Maybe[GraphID],  #474 (line in Coconut source)
    attributes: _coconut.typing.Sequence[Attribute],  #475 (line in Coconut source)
    graph: DotGraph[_coconut_typevar_N_9]  #476 (line in Coconut source)
    ) -> DotGraph[_coconut_typevar_N_9]:  #477 (line in Coconut source)
    """
    addNode :: Ord n => n -> Maybe GraphID -> Attributes -> DotGraph n -> DotGraph n
    -- in a cluster, or not. If the node is there, it's moved to the cluster if
    --  there is one, and gets the attributes too
    """  #482 (line in Coconut source)
    _coconut_where_old_0 = graph.values.get(n)  #489 (line in Coconut source)


    return _coconut_tail_call_of(_add_empty_cluster)(  #483 (line in Coconut source)
        name,  #484 (line in Coconut source)
        graph._replace(  #485 (line in Coconut source)
            values=frozendict({**graph.values, n: _node_added(name, attributes, _coconut_where_old_0)})))  #486 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(addNode)  #472 (line in Coconut source)


@_coconut_tco  #492 (line in Coconut source)
def _node_added(  #492 (line in Coconut source)
    name: Maybe[GraphID],  #493 (line in Coconut source)
    attributes: _coconut.typing.Sequence[Attribute],  #494 (line in Coconut source)
    old: _coconut.typing.Optional[NodeInfo]  #495 (line in Coconut source)
    ) -> NodeInfo:  #496 (line in Coconut source)
    if old is None:  #497 (line in Coconut source)
        return _coconut_tail_call_of(NodeInfo)(name, attributes)  #497 (line in Coconut source)
    return _coconut_tail_call_of(old._replace)(  #497 (line in Coconut source)
        cluster=(alt)(name, old.cluster),  #498 (line in Coconut source)
        attributes=unSame((union)(toSAttr(attributes), toSAttr(old.attributes))))  #499 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_node_added)  #492 (line in Coconut source)


_coconut_typevar_N_10 = _coconut.typing.TypeVar("_coconut_typevar_N_10", infer_variance=True)  #503 (line in Coconut source)

@_coconut_tco  #506 (line in Coconut source)
def addDotNode(node: DotNode[_coconut_typevar_N_10], graph: DotGraph[_coconut_typevar_N_10]) -> DotGraph[_coconut_typevar_N_10]:  #503 (line in Coconut source)
    """
    addDotNode :: Ord n => DotNode n -> DotGraph n -> DotGraph n
    """  #506 (line in Coconut source)
    return _coconut_tail_call_of(addNode)(node.nodeID, Nothing(), node.nodeAttributes, graph)  #507 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addDotNode)  #503 (line in Coconut source)


_coconut_typevar_N_11 = _coconut.typing.TypeVar("_coconut_typevar_N_11", infer_variance=True)  #510 (line in Coconut source)

@_coconut_tco  #517 (line in Coconut source)
def _over_nodes(  #510 (line in Coconut source)
    start: _coconut_typevar_N_11,  #511 (line in Coconut source)
    end: _coconut_typevar_N_11,  #512 (line in Coconut source)
    before: _coconut.typing.Callable[[EdgeMap], EdgeMap],  #513 (line in Coconut source)
    after: _coconut.typing.Callable[[EdgeMap], EdgeMap],  #514 (line in Coconut source)
    graph: DotGraph[_coconut_typevar_N_11]  #515 (line in Coconut source)
    ) -> DotGraph[_coconut_typevar_N_11]:  #516 (line in Coconut source)
    """Functions of the end's predecessors and of the start's successors."""  #517 (line in Coconut source)
    return _coconut_tail_call_of(graph._replace)(  #518 (line in Coconut source)
        values=_adjust(  #519 (line in Coconut source)
            lambda info: info._replace(successors=after(info.successors)),  #520 (line in Coconut source)
            start,  #521 (line in Coconut source)
            _adjust(  #522 (line in Coconut source)
                lambda info: info._replace(predecessors=before(info.predecessors)),  #523 (line in Coconut source)
                end,  #524 (line in Coconut source)
                graph.values)))  #525 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_over_nodes)  #510 (line in Coconut source)


_coconut_typevar_N_12 = _coconut.typing.TypeVar("_coconut_typevar_N_12", infer_variance=True)  #531 (line in Coconut source)

@_coconut_tco  #540 (line in Coconut source)
def addEdge(  #531 (line in Coconut source)
    start: _coconut_typevar_N_12,  #532 (line in Coconut source)
    end: _coconut_typevar_N_12,  #533 (line in Coconut source)
    attributes: _coconut.typing.Sequence[Attribute],  #534 (line in Coconut source)
    graph: DotGraph[_coconut_typevar_N_12]  #535 (line in Coconut source)
    ) -> DotGraph[_coconut_typevar_N_12]:  #536 (line in Coconut source)
    """
    addEdge :: Ord n => n -> n -> Attributes -> DotGraph n -> DotGraph n
    -- between nodes that are there
    """  #540 (line in Coconut source)
    return _coconut_tail_call_of(_over_nodes)(  #541 (line in Coconut source)
        start,  #542 (line in Coconut source)
        end,  #543 (line in Coconut source)
        lambda edges: edges if start == end else _more_edges({start: [attributes,]}, edges),  #544 (line in Coconut source)
        _coconut_partial(_more_edges, {end: [attributes,]}),  #545 (line in Coconut source)
        graph)  #546 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addEdge)  #531 (line in Coconut source)


_coconut_typevar_N_13 = _coconut.typing.TypeVar("_coconut_typevar_N_13", infer_variance=True)  #550 (line in Coconut source)

@_coconut_tco  #553 (line in Coconut source)
def addDotEdge(edge: DotEdge[_coconut_typevar_N_13], graph: DotGraph[_coconut_typevar_N_13]) -> DotGraph[_coconut_typevar_N_13]:  #550 (line in Coconut source)
    """
    addDotEdge :: Ord n => DotEdge n -> DotGraph n -> DotGraph n
    """  #553 (line in Coconut source)
    return _coconut_tail_call_of(addEdge)(edge.fromNode, edge.toNode, edge.edgeAttributes, graph)  #554 (line in Coconut source)


# Clusters:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addDotEdge)  #550 (line in Coconut source)


_coconut_typevar_N_14 = _coconut.typing.TypeVar("_coconut_typevar_N_14", infer_variance=True)  #560 (line in Coconut source)

@_coconut_tco  #561 (line in Coconut source)
def _add_empty_cluster(name: Maybe[GraphID], graph: DotGraph[_coconut_typevar_N_14]) -> DotGraph[_coconut_typevar_N_14]:  #560 (line in Coconut source)
    return _coconut_tail_call_of(maybe)(  #561 (line in Coconut source)
        graph,  #562 (line in Coconut source)
        lambda c: graph  #563 (line in Coconut source)
        if c in graph.clusters  #564 (line in Coconut source)
        else graph._replace(clusters=frozendict({**graph.clusters, c: ClusterInfo()})),  #565 (line in Coconut source)
        name)  #566 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_add_empty_cluster)  #560 (line in Coconut source)


_coconut_typevar_N_15 = _coconut.typing.TypeVar("_coconut_typevar_N_15", infer_variance=True)  #570 (line in Coconut source)

@_coconut_tco  #579 (line in Coconut source)
def addCluster(  #570 (line in Coconut source)
    name: GraphID,  #571 (line in Coconut source)
    parent: Maybe[GraphID],  #572 (line in Coconut source)
    attributes: _coconut.typing.Sequence[GlobalAttributes],  #573 (line in Coconut source)
    graph: DotGraph[_coconut_typevar_N_15]  #574 (line in Coconut source)
    ) -> DotGraph[_coconut_typevar_N_15]:  #575 (line in Coconut source)
    """
    addCluster :: GraphID -> Maybe GraphID -> [GlobalAttributes] -> DotGraph n -> DotGraph n
    -- a new cluster, in another one or not. Raises if it's there already
    """  #579 (line in Coconut source)
    if name in graph.clusters:  #582 (line in Coconut source)
        return _coconut_tail_call_of(error)("Cluster already exists in the graph")  #581 (line in Coconut source)
    return _coconut_tail_call_of(_add_empty_cluster)(  #583 (line in Coconut source)
            parent,  #584 (line in Coconut source)
            graph._replace(  #585 (line in Coconut source)
                clusters=frozendict({  #586 (line in Coconut source)
                    **graph.clusters,  #587 (line in Coconut source)
                    name: ClusterInfo(parent, _globs(attributes))})))  #588 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addCluster)  #570 (line in Coconut source)


_coconut_typevar_N_16 = _coconut.typing.TypeVar("_coconut_typevar_N_16", infer_variance=True)  #595 (line in Coconut source)

@_coconut_tco  #603 (line in Coconut source)
def setClusterParent(  #595 (line in Coconut source)
    name: GraphID,  #596 (line in Coconut source)
    parent: Maybe[GraphID],  #597 (line in Coconut source)
    graph: DotGraph[_coconut_typevar_N_16]  #598 (line in Coconut source)
    ) -> DotGraph[_coconut_typevar_N_16]:  #599 (line in Coconut source)
    """
    setClusterParent :: GraphID -> Maybe GraphID -> DotGraph n -> DotGraph n
    -- moves a cluster into another one, or into none. They're added if needed
    """  #603 (line in Coconut source)
    _coconut_where_added_0 = _add_empty_cluster(parent, _add_empty_cluster(Just(name), graph))  #607 (line in Coconut source)


    return _coconut_tail_call_of(_coconut_where_added_0._replace)(  #604 (line in Coconut source)
        clusters=_adjust(_coconut.operator.methodcaller("_replace", parentCluster=parent), name, _coconut_where_added_0.clusters))  #605 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(setClusterParent)  #595 (line in Coconut source)


_coconut_typevar_N_17 = _coconut.typing.TypeVar("_coconut_typevar_N_17", infer_variance=True)  #610 (line in Coconut source)

@_coconut_tco  #617 (line in Coconut source)
def setClusterAttributes(  #610 (line in Coconut source)
    name: GraphID,  #611 (line in Coconut source)
    attributes: _coconut.typing.Sequence[GlobalAttributes],  #612 (line in Coconut source)
    graph: DotGraph[_coconut_typevar_N_17]  #613 (line in Coconut source)
    ) -> DotGraph[_coconut_typevar_N_17]:  #614 (line in Coconut source)
    """
    setClusterAttributes :: GraphID -> [GlobalAttributes] -> DotGraph n -> DotGraph n
    """  #617 (line in Coconut source)
    _coconut_where_added_1 = _add_empty_cluster(Just(name), graph)  #623 (line in Coconut source)


    return _coconut_tail_call_of(_coconut_where_added_1._replace)(  #618 (line in Coconut source)
        clusters=_adjust(  #619 (line in Coconut source)
            _coconut.operator.methodcaller("_replace", clusterAttrs=_globs(attributes)), name, _coconut_where_added_1.clusters))  #620 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(setClusterAttributes)  #610 (line in Coconut source)


_coconut_typevar_N_18 = _coconut.typing.TypeVar("_coconut_typevar_N_18", infer_variance=True)  #626 (line in Coconut source)

@_coconut_tco  #630 (line in Coconut source)
def deleteCluster(name: GraphID, graph: DotGraph[_coconut_typevar_N_18]) -> DotGraph[_coconut_typevar_N_18]:  #626 (line in Coconut source)
    """
    deleteCluster :: GraphID -> DotGraph n -> DotGraph n
    -- what was in the cluster is then in the one around it
    """  #630 (line in Coconut source)
    _coconut_where_parent_0 = (  #644 (line in Coconut source)
        graph.clusters[name].parentCluster if name in graph.clusters else Nothing())  #645 (line in Coconut source)


    return _coconut_tail_call_of(graph._replace)(  #631 (line in Coconut source)
        clusters=frozendict({  #632 (line in Coconut source)
            c: info._replace(parentCluster=_coconut_where_parent_0)  #633 (line in Coconut source)
            if info.parentCluster == Just(name)  #634 (line in Coconut source)
            else info  #635 (line in Coconut source)
            for c, info in graph.clusters.items()  #636 (line in Coconut source)
            if c != name}),  #637 (line in Coconut source)
        values=frozendict({  #639 (line in Coconut source)
            n: info._replace(cluster=_coconut_where_parent_0) if info.cluster == Just(name) else info  #640 (line in Coconut source)
            for n, info in graph.values.items()}))  #641 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(deleteCluster)  #626 (line in Coconut source)


_coconut_typevar_N_19 = _coconut.typing.TypeVar("_coconut_typevar_N_19", infer_variance=True)  #649 (line in Coconut source)

@_coconut_tco  #653 (line in Coconut source)
def removeEmptyClusters(graph: DotGraph[_coconut_typevar_N_19]) -> DotGraph[_coconut_typevar_N_19]:  #649 (line in Coconut source)
    """
    removeEmptyClusters :: DotGraph n -> DotGraph n
    -- without the clusters that have no nodes or clusters in them
    """  #653 (line in Coconut source)
    _coconut_where_used_0 = {  #659 (line in Coconut source)
        *(info.parentCluster for info in graph.clusters.values()),  #660 (line in Coconut source)
        *(info.cluster for info in graph.values.values())}  #661 (line in Coconut source)


    # Taking graphs apart:


    return _coconut_tail_call_of(graph._replace)(  #654 (line in Coconut source)
        clusters=frozendict({  #655 (line in Coconut source)
            c: info for c, info in graph.clusters.items() if Just(c) in _coconut_where_used_0}))  #656 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(removeEmptyClusters)  #649 (line in Coconut source)


_coconut_typevar_N_20 = _coconut.typing.TypeVar("_coconut_typevar_N_20", infer_variance=True)  #668 (line in Coconut source)

@_coconut_tco  #672 (line in Coconut source)
def decompose(n: _coconut_typevar_N_20, graph: DotGraph[_coconut_typevar_N_20]) -> Maybe[(_coconut.typing.Tuple[Context[_coconut_typevar_N_20], DotGraph[_coconut_typevar_N_20]])]:  #668 (line in Coconut source)
    """
    decompose :: Ord n => n -> DotGraph n -> Maybe (Context n, DotGraph n)
    -- a node with its edges, and the graph without them
    """  #672 (line in Coconut source)
    if n not in graph.values:  #673 (line in Coconut source)
        return _coconut_tail_call_of(Nothing)()  #674 (line in Coconut source)
    info = graph.values[n]  #675 (line in Coconut source)
    return _coconut_tail_call_of(Just)((  #676 (line in Coconut source)
        Cntxt(  #677 (line in Coconut source)
            n,  #678 (line in Coconut source)
            info.cluster,  #679 (line in Coconut source)
            info.attributes,  #680 (line in Coconut source)
            _edges_in(info.predecessors),  #681 (line in Coconut source)
            _edges_in(info.successors)),  #682 (line in Coconut source)
        graph._replace(  #684 (line in Coconut source)
            values=frozendict({  #685 (line in Coconut source)
                m: other._replace(  #686 (line in Coconut source)
                    predecessors=_without_key(n, other.predecessors),  #687 (line in Coconut source)
                    successors=_without_key(n, other.successors))  #688 (line in Coconut source)
                if m in info.predecessors or m in info.successors  #690 (line in Coconut source)
                else other  #691 (line in Coconut source)
                for m, other in graph.values.items()  #692 (line in Coconut source)
                if m != n}))))  #693 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decompose)  #668 (line in Coconut source)


_coconut_typevar_N_21 = _coconut.typing.TypeVar("_coconut_typevar_N_21", infer_variance=True)  #699 (line in Coconut source)

@_coconut_tco  #703 (line in Coconut source)
def decomposeAny(graph: DotGraph[_coconut_typevar_N_21]) -> Maybe[(_coconut.typing.Tuple[Context[_coconut_typevar_N_21], DotGraph[_coconut_typevar_N_21]])]:  #699 (line in Coconut source)
    """
    decomposeAny :: Ord n => DotGraph n -> Maybe (Context n, DotGraph n)
    -- decompose for the first node, if there are any
    """  #703 (line in Coconut source)
    if isEmpty(graph):  # type: ignore  #704 (line in Coconut source)
        return _coconut_tail_call_of(Nothing)()  # type: ignore  #704 (line in Coconut source)
    return _coconut_tail_call_of(decompose)(min(graph.values), graph)  # type: ignore  #704 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decomposeAny)  #699 (line in Coconut source)


_coconut_typevar_N_22 = _coconut.typing.TypeVar("_coconut_typevar_N_22", infer_variance=True)  #707 (line in Coconut source)

def decomposeList(graph: DotGraph[_coconut_typevar_N_22]) -> T.List[Context[_coconut_typevar_N_22]]:  #707 (line in Coconut source)
    """
    decomposeList :: Ord n => DotGraph n -> [Context n]
    -- each node, with its edges to the ones after it
    """  #711 (line in Coconut source)
    return list(unfold(lambda g: maybe(None, ident, decomposeAny(g)), graph))  #712 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decomposeList)  #707 (line in Coconut source)


_coconut_typevar_N_23 = _coconut.typing.TypeVar("_coconut_typevar_N_23", infer_variance=True)  #715 (line in Coconut source)

@_coconut_tco  #718 (line in Coconut source)
def deleteNode(n: _coconut_typevar_N_23, graph: DotGraph[_coconut_typevar_N_23]) -> DotGraph[_coconut_typevar_N_23]:  #715 (line in Coconut source)
    """
    deleteNode :: Ord n => n -> DotGraph n -> DotGraph n
    """  #718 (line in Coconut source)
    return _coconut_tail_call_of(maybe)(graph, snd, decompose(n, graph))  #719 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deleteNode)  #715 (line in Coconut source)


_coconut_typevar_N_24 = _coconut.typing.TypeVar("_coconut_typevar_N_24", infer_variance=True)  #722 (line in Coconut source)

@_coconut_tco  #726 (line in Coconut source)
def deleteAllEdges(start: _coconut_typevar_N_24, end: _coconut_typevar_N_24, graph: DotGraph[_coconut_typevar_N_24]) -> DotGraph[_coconut_typevar_N_24]:  #722 (line in Coconut source)
    """
    deleteAllEdges :: Ord n => n -> n -> DotGraph n -> DotGraph n
    -- the ones between two nodes, in both directions
    """  #726 (line in Coconut source)
    _coconut_where_without_0 = lambda a, b, g: _over_nodes(a, b, _coconut_partial(_without_key, a), _coconut_partial(_without_key, b), g)  #728 (line in Coconut source)


    return _coconut_tail_call_of(_coconut_where_without_0)(end, start, _coconut_where_without_0(start, end, graph))  #727 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(deleteAllEdges)  #722 (line in Coconut source)


_coconut_typevar_N_25 = _coconut.typing.TypeVar("_coconut_typevar_N_25", infer_variance=True)  #731 (line in Coconut source)

@_coconut_tco  #740 (line in Coconut source)
def deleteEdge(  #731 (line in Coconut source)
    start: _coconut_typevar_N_25,  #732 (line in Coconut source)
    end: _coconut_typevar_N_25,  #733 (line in Coconut source)
    attributes: _coconut.typing.Sequence[Attribute],  #734 (line in Coconut source)
    graph: DotGraph[_coconut_typevar_N_25]  #735 (line in Coconut source)
    ) -> DotGraph[_coconut_typevar_N_25]:  #736 (line in Coconut source)
    """
    deleteEdge :: Ord n => n -> n -> Attributes -> DotGraph n -> DotGraph n
    -- one with the same attributes, in either direction if it's undirected
    """  #740 (line in Coconut source)
    _coconut_where_without_1 = lambda a, b, g: _over_nodes(  #744 (line in Coconut source)
        a,  #745 (line in Coconut source)
        b,  #746 (line in Coconut source)
        _coconut_partial(_without_edge, a, attributes),  #747 (line in Coconut source)
        _coconut_partial(_without_edge, b, attributes),  #748 (line in Coconut source)
        g)  #749 (line in Coconut source)


    return _coconut_tail_call_of(_coconut_where_without_1)(  #741 (line in Coconut source)
        start, end, graph if graph.directedGraph else _coconut_where_without_1(end, start, graph))  #742 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(deleteEdge)  #731 (line in Coconut source)


def _without_edge(n: T.Any, attributes: _coconut.typing.Sequence[Attribute], edges: EdgeMap) -> EdgeMap:  #753 (line in Coconut source)
    _coconut_where_found_0 = edges.get(n, [])  #763 (line in Coconut source)


    return ({**edges, n: [*_coconut_where_found_0[:i], *_coconut_where_found_0[i + 1:]]}  #754 (line in Coconut source)
        if (  #755 (line in Coconut source)
            i := next(  #756 (line in Coconut source)
                (i for i, x in enumerate(_coconut_where_found_0) if list(x) == list(attributes)), None))  #757 (line in Coconut source)
        is not None  #760 (line in Coconut source)
        else edges)  #761 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_without_edge)  #753 (line in Coconut source)


_coconut_typevar_N_26 = _coconut.typing.TypeVar("_coconut_typevar_N_26", infer_variance=True)  #766 (line in Coconut source)

@_coconut_tco  #769 (line in Coconut source)
def deleteDotEdge(edge: DotEdge[_coconut_typevar_N_26], graph: DotGraph[_coconut_typevar_N_26]) -> DotGraph[_coconut_typevar_N_26]:  #766 (line in Coconut source)
    """
    deleteDotEdge :: Ord n => DotEdge n -> DotGraph n -> DotGraph n
    """  #769 (line in Coconut source)
    return _coconut_tail_call_of(deleteEdge)(edge.fromNode, edge.toNode, edge.edgeAttributes, graph)  #770 (line in Coconut source)


# Looking things up:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deleteDotEdge)  #766 (line in Coconut source)


def isEmpty(graph: DotGraph[T.Any]) -> bool:  #776 (line in Coconut source)
    """
    isEmpty :: DotGraph n -> Bool
    -- whether there are no nodes
    """  #780 (line in Coconut source)
    return not graph.values  #781 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isEmpty)  #776 (line in Coconut source)


def hasClusters(graph: DotGraph[T.Any]) -> bool:  #784 (line in Coconut source)
    """
    hasClusters :: DotGraph n -> Bool
    """  #787 (line in Coconut source)
    return bool(graph.clusters)  #788 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hasClusters)  #784 (line in Coconut source)


def isEmptyGraph(graph: DotGraph[T.Any]) -> bool:  #791 (line in Coconut source)
    """
    isEmptyGraph :: DotGraph n -> Bool
    -- whether there are no nodes or clusters
    """  #795 (line in Coconut source)
    return isEmpty(graph) and not hasClusters(graph)  #796 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isEmptyGraph)  #791 (line in Coconut source)


@_coconut_tco  #799 (line in Coconut source)
def graphAttributes(graph: DotGraph[T.Any]) -> T.List[GlobalAttributes]:  #799 (line in Coconut source)
    """
    graphAttributes :: DotGraph n -> [GlobalAttributes]
    """  #802 (line in Coconut source)
    return _coconut_tail_call_of(_from_globs)(graph.graphAttrs)  #803 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(graphAttributes)  #799 (line in Coconut source)


def parentOf(graph: DotGraph[T.Any], name: GraphID) -> Maybe[GraphID]:  #806 (line in Coconut source)
    """
    parentOf :: DotGraph n -> GraphID -> Maybe GraphID
    -- the cluster that a cluster is in
    """  #810 (line in Coconut source)
    return graph.clusters[name].parentCluster  #811 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parentOf)  #806 (line in Coconut source)


@_coconut_tco  #814 (line in Coconut source)
def clusterAttributes(  #814 (line in Coconut source)
    graph: DotGraph[T.Any],  #815 (line in Coconut source)
    name: GraphID  #816 (line in Coconut source)
    ) -> T.List[GlobalAttributes]:  #817 (line in Coconut source)
    """
    clusterAttributes :: DotGraph n -> GraphID -> [GlobalAttributes]
    """  #820 (line in Coconut source)
    return _coconut_tail_call_of(_from_globs)(graph.clusters[name].clusterAttrs)  #821 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(clusterAttributes)  #814 (line in Coconut source)


_coconut_typevar_N_27 = _coconut.typing.TypeVar("_coconut_typevar_N_27", infer_variance=True)  #824 (line in Coconut source)

def foundInCluster(graph: DotGraph[_coconut_typevar_N_27], n: _coconut_typevar_N_27) -> Maybe[GraphID]:  #824 (line in Coconut source)
    """
    foundInCluster :: Ord n => DotGraph n -> n -> Maybe GraphID
    """  #827 (line in Coconut source)
    return graph.values[n].cluster  #828 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foundInCluster)  #824 (line in Coconut source)


_coconut_typevar_N_28 = _coconut.typing.TypeVar("_coconut_typevar_N_28", infer_variance=True)  #831 (line in Coconut source)

def attributesOf(graph: DotGraph[_coconut_typevar_N_28], n: _coconut_typevar_N_28) -> _coconut.typing.Sequence[Attribute]:  #831 (line in Coconut source)
    """
    attributesOf :: Ord n => DotGraph n -> n -> Attributes
    """  #834 (line in Coconut source)
    return graph.values[n].attributes  #835 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(attributesOf)  #831 (line in Coconut source)


_coconut_typevar_N_29 = _coconut.typing.TypeVar("_coconut_typevar_N_29", infer_variance=True)  #838 (line in Coconut source)

@_coconut_tco  #842 (line in Coconut source)
def predecessorsOf(graph: DotGraph[_coconut_typevar_N_29], n: _coconut_typevar_N_29) -> T.List[DotEdge[_coconut_typevar_N_29]]:  #838 (line in Coconut source)
    """
    predecessorsOf :: Ord n => DotGraph n -> n -> [DotEdge n]
    -- the edges to a node, or all of its edges if the graph is undirected
    """  #842 (line in Coconut source)
    if graph.directedGraph:  #845 (line in Coconut source)
        return _coconut_tail_call_of(_edges_to)(graph.values[n].predecessors, n)  #844 (line in Coconut source)
    return _coconut_tail_call_of(adjacentTo)(graph, n)  #846 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(predecessorsOf)  #838 (line in Coconut source)


_coconut_typevar_N_30 = _coconut.typing.TypeVar("_coconut_typevar_N_30", infer_variance=True)  #850 (line in Coconut source)

@_coconut_tco  #854 (line in Coconut source)
def successorsOf(graph: DotGraph[_coconut_typevar_N_30], n: _coconut_typevar_N_30) -> T.List[DotEdge[_coconut_typevar_N_30]]:  #850 (line in Coconut source)
    """
    successorsOf :: Ord n => DotGraph n -> n -> [DotEdge n]
    -- the edges from a node, or all of its edges if the graph is undirected
    """  #854 (line in Coconut source)
    if graph.directedGraph:  #857 (line in Coconut source)
        return _coconut_tail_call_of(_edges_from)(n, graph.values[n].successors)  #856 (line in Coconut source)
    return _coconut_tail_call_of(adjacentTo)(graph, n)  #858 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(successorsOf)  #850 (line in Coconut source)


_coconut_typevar_N_31 = _coconut.typing.TypeVar("_coconut_typevar_N_31", infer_variance=True)  #862 (line in Coconut source)

def adjacentTo(graph: DotGraph[_coconut_typevar_N_31], n: _coconut_typevar_N_31) -> T.List[DotEdge[_coconut_typevar_N_31]]:  #862 (line in Coconut source)
    """
    adjacentTo :: Ord n => DotGraph n -> n -> [DotEdge n]
    -- all of a node's edges
    """  #866 (line in Coconut source)
    _coconut_where_info_1 = graph.values[n]  #868 (line in Coconut source)


    return _edges_from(n, _coconut_where_info_1.successors) + _edges_to(_coconut_where_info_1.predecessors, n)  #867 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(adjacentTo)  #862 (line in Coconut source)


def _edges_from(n: T.Any, edges: EdgeMap) -> T.List[DotEdge[T.Any]]:  #871 (line in Coconut source)
    return [DotEdge(n, other, attributes) for other, attributes in _edges_in(edges)]  #872 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_edges_from)  #871 (line in Coconut source)


def _edges_to(edges: EdgeMap, n: T.Any) -> T.List[DotEdge[T.Any]]:  #875 (line in Coconut source)
    return [DotEdge(other, n, attributes) for other, attributes in _edges_in(edges)]  #876 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_edges_to)  #875 (line in Coconut source)


__all__ = [  #879 (line in Coconut source)
    "ClusterLookup",  #880 (line in Coconut source)
    "DotEdge",  #881 (line in Coconut source)
    "DotNode",  #882 (line in Coconut source)
    "DotRepr",  #883 (line in Coconut source)
    "EdgeAttrs",  #884 (line in Coconut source)
    "GlobalAttributes",  #885 (line in Coconut source)
    "GraphAttrs",  #886 (line in Coconut source)
    "GraphID",  #887 (line in Coconut source)
    "NodeAttrs",  #888 (line in Coconut source)
    "NodeLookup",  #889 (line in Coconut source)
    "Num",  #890 (line in Coconut source)
    "Str",  #891 (line in Coconut source)
    "unAnonymise",  #892 (line in Coconut source)
    "EdgeMap",  #893 (line in Coconut source)
    "GlobAttrs",  #894 (line in Coconut source)
    "NodeInfo",  #895 (line in Coconut source)
    "ClusterInfo",  #896 (line in Coconut source)
    "Cntxt",  #897 (line in Coconut source)
    "Context",  #898 (line in Coconut source)
    "adjacent",  #899 (line in Coconut source)
    "DotGraph",  #900 (line in Coconut source)
    "toCanonical",  #901 (line in Coconut source)
    "fromDotRepr",  #902 (line in Coconut source)
    "unsafeFromCanonical",  #903 (line in Coconut source)
    "emptyGraph",  #904 (line in Coconut source)
    "mkGraph",  #905 (line in Coconut source)
    "composeList",  #906 (line in Coconut source)
    "addNode",  #907 (line in Coconut source)
    "addDotNode",  #908 (line in Coconut source)
    "addEdge",  #909 (line in Coconut source)
    "addDotEdge",  #910 (line in Coconut source)
    "addCluster",  #911 (line in Coconut source)
    "setClusterParent",  #912 (line in Coconut source)
    "setClusterAttributes",  #913 (line in Coconut source)
    "deleteCluster",  #914 (line in Coconut source)
    "removeEmptyClusters",  #915 (line in Coconut source)
    "decompose",  #916 (line in Coconut source)
    "decomposeAny",  #917 (line in Coconut source)
    "decomposeList",  #918 (line in Coconut source)
    "deleteNode",  #919 (line in Coconut source)
    "deleteAllEdges",  #920 (line in Coconut source)
    "deleteEdge",  #921 (line in Coconut source)
    "deleteDotEdge",  #922 (line in Coconut source)
    "isEmpty",  #923 (line in Coconut source)
    "hasClusters",  #924 (line in Coconut source)
    "isEmptyGraph",  #925 (line in Coconut source)
    "graphAttributes",  #926 (line in Coconut source)
    "parentOf",  #927 (line in Coconut source)
    "clusterAttributes",  #928 (line in Coconut source)
    "foundInCluster",  #929 (line in Coconut source)
    "attributesOf",  #930 (line in Coconut source)
    "predecessorsOf",  #931 (line in Coconut source)
    "successorsOf",  #932 (line in Coconut source)
    "adjacentTo"]  #933 (line in Coconut source)
