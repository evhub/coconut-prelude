#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x2300cb33

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../prelude-source/Data/GraphViz/Internal/State.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.GraphViz.Internal.State: what has been seen so far, for printing and
parsing what depends on it: which color scheme names of colors are in, and
what separates layers. These work both in Printing's DotCodeM and in Parsing's
Parse.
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



if TYPE_CHECKING:  #8 (line in Coconut source)
    import typing as T  #8 (line in Coconut source)
else:  #8 (line in Coconut source)
    try:  #8 (line in Coconut source)
        T = _coconut.typing  #8 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #8 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #8 (line in Coconut source)

from prelude.base.classes import ByType  #10 (line in Coconut source)
from prelude.base.deriving import Ord  #11 (line in Coconut source)
from prelude.base.deriving import Read  #11 (line in Coconut source)
from prelude.base.deriving import deriving  #11 (line in Coconut source)
from prelude.base.instances import method  #12 (line in Coconut source)
from prelude.Data.GraphViz.Internal.ColorScheme import ColorScheme  #13 (line in Coconut source)
from prelude.Data.GraphViz.Internal.ColorScheme import X11  #13 (line in Coconut source)


@deriving(Ord, Read)  #16 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('AttributeType'))  #17 (line in Coconut source)
class _coconut_union_AttributeType(_coconut.union_base):  #17 (line in Coconut source)
    """
    data AttributeType = GraphAttribute | SubGraphAttribute | ClusterAttribute
                       | NodeAttribute | EdgeAttribute
    """  #21 (line in Coconut source)
    __slots__ = ()  #17 (line in Coconut source)
    if TYPE_CHECKING:  #17 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[GraphAttribute], _coconut.typing.Type[SubGraphAttribute], _coconut.typing.Type[ClusterAttribute], _coconut.typing.Type[NodeAttribute], _coconut.typing.Type[EdgeAttribute]], ...]]'  #17 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_AttributeType]]'  #17 (line in Coconut source)
    else:  #17 (line in Coconut source)
        _coconut_union_variants = ('GraphAttribute', 'SubGraphAttribute', 'ClusterAttribute', 'NodeAttribute', 'EdgeAttribute')  #17 (line in Coconut source)
class GraphAttribute(_coconut_union_AttributeType, _coconut.collections.namedtuple("GraphAttribute", ()), _coconut.union_variant):  #22 (line in Coconut source)
    __slots__ = ()  #22 (line in Coconut source)
    _coconut_is_data = True  #22 (line in Coconut source)
    __match_args__ = ()  #22 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #22 (line in Coconut source)
    def __eq__(self, other):  #22 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #22 (line in Coconut source)
    def __hash__(self):  #22 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #22 (line in Coconut source)
    if not TYPE_CHECKING:  #22 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #22 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #22 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #22 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #22 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #22 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #22 (line in Coconut source)

class SubGraphAttribute(_coconut_union_AttributeType, _coconut.collections.namedtuple("SubGraphAttribute", ()), _coconut.union_variant):  #23 (line in Coconut source)
    __slots__ = ()  #23 (line in Coconut source)
    _coconut_is_data = True  #23 (line in Coconut source)
    __match_args__ = ()  #23 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #23 (line in Coconut source)
    def __eq__(self, other):  #23 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #23 (line in Coconut source)
    def __hash__(self):  #23 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #23 (line in Coconut source)
    if not TYPE_CHECKING:  #23 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #23 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #23 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #23 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #23 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #23 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #23 (line in Coconut source)

class ClusterAttribute(_coconut_union_AttributeType, _coconut.collections.namedtuple("ClusterAttribute", ()), _coconut.union_variant):  #24 (line in Coconut source)
    __slots__ = ()  #24 (line in Coconut source)
    _coconut_is_data = True  #24 (line in Coconut source)
    __match_args__ = ()  #24 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #24 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #24 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #24 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #24 (line in Coconut source)
    def __eq__(self, other):  #24 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #24 (line in Coconut source)
    def __hash__(self):  #24 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #24 (line in Coconut source)
    if not TYPE_CHECKING:  #24 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #24 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #24 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #24 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #24 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #24 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #24 (line in Coconut source)

class NodeAttribute(_coconut_union_AttributeType, _coconut.collections.namedtuple("NodeAttribute", ()), _coconut.union_variant):  #25 (line in Coconut source)
    __slots__ = ()  #25 (line in Coconut source)
    _coconut_is_data = True  #25 (line in Coconut source)
    __match_args__ = ()  #25 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #25 (line in Coconut source)
    def __eq__(self, other):  #25 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #25 (line in Coconut source)
    def __hash__(self):  #25 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #25 (line in Coconut source)
    if not TYPE_CHECKING:  #25 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #25 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #25 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #25 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #25 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #25 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #25 (line in Coconut source)

class EdgeAttribute(_coconut_union_AttributeType, _coconut.collections.namedtuple("EdgeAttribute", ()), _coconut.union_variant):  #26 (line in Coconut source)
    __slots__ = ()  #26 (line in Coconut source)
    _coconut_is_data = True  #26 (line in Coconut source)
    __match_args__ = ()  #26 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #26 (line in Coconut source)
    def __eq__(self, other):  #26 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #26 (line in Coconut source)
    def __hash__(self):  #26 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #26 (line in Coconut source)
    if not TYPE_CHECKING:  #26 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #26 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #26 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #26 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #26 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #26 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #26 (line in Coconut source)



if TYPE_CHECKING:  #17 (line in Coconut source)
    AttributeType: _coconut.typing.TypeAlias = GraphAttribute | SubGraphAttribute | ClusterAttribute | NodeAttribute | EdgeAttribute  #17 (line in Coconut source)
else:  #17 (line in Coconut source)
    _coconut_union_AttributeType.__union_variants__ = (GraphAttribute, SubGraphAttribute, ClusterAttribute, NodeAttribute, EdgeAttribute)  #17 (line in Coconut source)
    _coconut_union_AttributeType.__union__ = _coconut_union_AttributeType  #17 (line in Coconut source)
    AttributeType = _coconut_union_AttributeType  #17 (line in Coconut source)

class GraphvizState(_coconut.NamedTuple("GraphvizState", [("parseStrictly", 'bool'), ("directedEdges", 'bool'), ("layerSep", 'str'), ("layerListSep", 'str'), ("attributeType", 'AttributeType'), ("graphColor", 'ColorScheme'), ("clusterColor", 'ColorScheme'), ("nodeColor", 'ColorScheme'), ("edgeColor", 'ColorScheme')])):  #29 (line in Coconut source)
    """
    data GraphvizState = GS {parseStrictly, directedEdges :: Bool, layerSep, layerListSep :: String, ...}
    -- each kind of attribute has a color scheme of its own
    """  #43 (line in Coconut source)
    __slots__ = ()  #29 (line in Coconut source)
    _coconut_is_data = True  #29 (line in Coconut source)
    __match_args__ = ('parseStrictly', 'directedEdges', 'layerSep', 'layerListSep', 'attributeType', 'graphColor', 'clusterColor', 'nodeColor', 'edgeColor')  #29 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #29 (line in Coconut source)
    def __eq__(self, other):  #29 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #29 (line in Coconut source)
    def __hash__(self):  #29 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #29 (line in Coconut source)
    if not TYPE_CHECKING:  #29 (line in Coconut source)
        parseStrictly: bool  #29 (line in Coconut source)
        directedEdges: bool  #29 (line in Coconut source)
        layerSep: str  #29 (line in Coconut source)
        layerListSep: str  #29 (line in Coconut source)
        attributeType: AttributeType  #29 (line in Coconut source)
        graphColor: ColorScheme  #29 (line in Coconut source)
        clusterColor: ColorScheme  #29 (line in Coconut source)
        nodeColor: ColorScheme  #29 (line in Coconut source)
        edgeColor: ColorScheme  #29 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #29 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #29 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #29 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #29 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #29 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (parseStrictly, directedEdges, layerSep, layerListSep, attributeType, graphColor, clusterColor, nodeColor, edgeColor,) = _coconut.data_field_getters(9)  #29 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #29 (line in Coconut source)
    def __new__(cls,  #29 (line in Coconut source)
        parseStrictly: bool=True,  #30 (line in Coconut source)
        directedEdges: bool=True,  #31 (line in Coconut source)
        layerSep: str=" :\t",  #32 (line in Coconut source)
        layerListSep: str=",",  #33 (line in Coconut source)
        attributeType: AttributeType=GraphAttribute(),  #34 (line in Coconut source)
        graphColor: ColorScheme=X11(),  #35 (line in Coconut source)
        clusterColor: ColorScheme=X11(),  #36 (line in Coconut source)
        nodeColor: ColorScheme=X11(),  #37 (line in Coconut source)
        edgeColor: ColorScheme=X11()):  #38 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (parseStrictly, directedEdges, layerSep, layerListSep, attributeType, graphColor, clusterColor, nodeColor, edgeColor))  #29 (line in Coconut source)
    if not TYPE_CHECKING:  #29 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4], 5: __new__.__defaults__[5], 6: __new__.__defaults__[6], 7: __new__.__defaults__[7], 8: __new__.__defaults__[8]}  #29 (line in Coconut source)
        _field_defaults = {"parseStrictly": __new__.__defaults__[0], "directedEdges": __new__.__defaults__[1], "layerSep": __new__.__defaults__[2], "layerListSep": __new__.__defaults__[3], "attributeType": __new__.__defaults__[4], "graphColor": __new__.__defaults__[5], "clusterColor": __new__.__defaults__[6], "nodeColor": __new__.__defaults__[7], "edgeColor": __new__.__defaults__[8]}  #29 (line in Coconut source)
    __record_syntax__ = True  #44 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('parseStrictly', 'directedEdges', 'layerSep', 'layerListSep', 'attributeType', 'graphColor', 'clusterColor', 'nodeColor', 'edgeColor'))  #44 (line in Coconut source)

initialState = GraphvizState()  #47 (line in Coconut source)


@_coconut_tco  #50 (line in Coconut source)
def modifyGS(func: _coconut.typing.Callable[[GraphvizState], GraphvizState]) -> T.Any:  #50 (line in Coconut source)
    """
    modifyGS :: GraphvizStateM m => (GraphvizState -> GraphvizState) -> m ()
    """  #53 (line in Coconut source)
    return _coconut_tail_call_of(ByType)("modifyGS", lambda example: method(example, "__modifyGS__")(func))  #54 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(modifyGS)  #50 (line in Coconut source)


@_coconut_tco  #57 (line in Coconut source)
def getsGS(func: _coconut.typing.Callable[[GraphvizState], T.Any]) -> T.Any:  #57 (line in Coconut source)
    """
    getsGS :: GraphvizStateM m => (GraphvizState -> a) -> m a
    """  #60 (line in Coconut source)
    return _coconut_tail_call_of(ByType)("getsGS", lambda example: method(example, "__getsGS__")(func))  #61 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getsGS)  #57 (line in Coconut source)


getDirectedness = getsGS(((lambda _coconut_obj: _coconut_obj.directedEdges) if TYPE_CHECKING else _coconut.operator.attrgetter("directedEdges")))  #64 (line in Coconut source)
getAttributeType = getsGS(((lambda _coconut_obj: _coconut_obj.attributeType) if TYPE_CHECKING else _coconut.operator.attrgetter("attributeType")))  #65 (line in Coconut source)
getLayerSep = getsGS(((lambda _coconut_obj: _coconut_obj.layerSep) if TYPE_CHECKING else _coconut.operator.attrgetter("layerSep")))  #66 (line in Coconut source)
getLayerListSep = getsGS(((lambda _coconut_obj: _coconut_obj.layerListSep) if TYPE_CHECKING else _coconut.operator.attrgetter("layerListSep")))  #67 (line in Coconut source)


@_coconut_tco  #70 (line in Coconut source)
def setDirectedness(directed: bool) -> T.Any:  #70 (line in Coconut source)
    return _coconut_tail_call_of(modifyGS)(  #70 (line in Coconut source)
        lambda gs: gs._replace(directedEdges=directed))  #71 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setDirectedness)  #70 (line in Coconut source)


@_coconut_tco  #75 (line in Coconut source)
def setAttributeType(tp: AttributeType) -> T.Any:  #75 (line in Coconut source)
    return _coconut_tail_call_of(modifyGS)(  #75 (line in Coconut source)
        lambda gs: gs._replace(attributeType=tp))  #76 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setAttributeType)  #75 (line in Coconut source)


@_coconut_tco  #80 (line in Coconut source)
def setLayerSep(sep: str) -> T.Any:  #80 (line in Coconut source)
    return _coconut_tail_call_of(modifyGS)(lambda gs: gs._replace(layerSep=sep))  #80 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setLayerSep)  #80 (line in Coconut source)


@_coconut_tco  #83 (line in Coconut source)
def setLayerListSep(sep: str) -> T.Any:  #83 (line in Coconut source)
    return _coconut_tail_call_of(modifyGS)(lambda gs: gs._replace(layerListSep=sep))  #83 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setLayerListSep)  #83 (line in Coconut source)


if TYPE_CHECKING:  #86 (line in Coconut source)
    def _color_field(tp: AttributeType) -> str:  #86 (line in Coconut source)
        """The field with the color scheme of a kind of attribute."""  #86 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #86 (line in Coconut source)
            if _coconut.isinstance(tp, GraphAttribute) or _coconut.isinstance(tp, SubGraphAttribute) or _coconut.isinstance(tp, ClusterAttribute) or _coconut.isinstance(tp, NodeAttribute) or _coconut.isinstance(tp, EdgeAttribute):  #86 (line in Coconut source)
                pass  #86 (line in Coconut source)
            else:  #86 (line in Coconut source)
                _coconut.match_must_be_total(tp)  #86 (line in Coconut source)
        if (_coconut.isinstance(tp, GraphAttribute) or _coconut.isinstance(tp, SubGraphAttribute)):  #89 (line in Coconut source)
            return "graphColor"  #89 (line in Coconut source)
        if _coconut.isinstance(tp, ClusterAttribute):  #90 (line in Coconut source)
            return "clusterColor"  #90 (line in Coconut source)
        if _coconut.isinstance(tp, NodeAttribute):  #91 (line in Coconut source)
            return "nodeColor"  #91 (line in Coconut source)
        if _coconut.isinstance(tp, EdgeAttribute):  #92 (line in Coconut source)
            return "edgeColor"  #92 (line in Coconut source)


        raise _coconut.NotImplementedError  #86 (line in Coconut source)
else:  #86 (line in Coconut source)
    @_coconut_match_params('1 tp', {"tp": 'AttributeType', "return": 'str'})  #86 (line in Coconut source)
    def _color_field(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #86 (line in Coconut source)
        """The field with the color scheme of a kind of attribute."""  #86 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #86 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #86 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #86 (line in Coconut source)
        if not _coconut_match_check_0:  #89 (line in Coconut source)
            if _coconut_match_args_len == 1:  #89 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #89 (line in Coconut source)
                if not _coconut_match_kwargs:  #89 (line in Coconut source)
                    _coconut_match_check_0 = True  #89 (line in Coconut source)
            if _coconut_match_check_0:  #89 (line in Coconut source)
                _coconut_match_check_0 = False  #89 (line in Coconut source)
                if not _coconut_match_check_0:  #89 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_0, GraphAttribute):  #89 (line in Coconut source)
                        _coconut_match_temp_1 = _coconut_match_data_fields(_coconut_match_temp_0, GraphAttribute, 'GraphAttribute', 0)  #89 (line in Coconut source)
                        if _coconut_match_temp_1 is not None:  #89 (line in Coconut source)
                            _coconut_match_check_0 = True  #89 (line in Coconut source)

                if not _coconut_match_check_0:  #89 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_temp_0  #89 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_2, SubGraphAttribute):  #89 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_data_fields(_coconut_match_temp_2, SubGraphAttribute, 'SubGraphAttribute', 0)  #89 (line in Coconut source)
                        if _coconut_match_temp_3 is not None:  #89 (line in Coconut source)
                            _coconut_match_check_0 = True  #89 (line in Coconut source)

            if _coconut_match_check_0:  #89 (line in Coconut source)

                return "graphColor"  #89 (line in Coconut source)

        if not _coconut_match_check_0:  #90 (line in Coconut source)
            if _coconut_match_args_len == 1:  #90 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #90 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, ClusterAttribute):  #90 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_data_fields(_coconut_match_temp_4, ClusterAttribute, 'ClusterAttribute', 0)  #90 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #90 (line in Coconut source)
                        if not _coconut_match_kwargs:  #90 (line in Coconut source)
                            _coconut_match_check_0 = True  #90 (line in Coconut source)
            if _coconut_match_check_0:  #90 (line in Coconut source)

                return "clusterColor"  #90 (line in Coconut source)

        if not _coconut_match_check_0:  #91 (line in Coconut source)
            if _coconut_match_args_len == 1:  #91 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #91 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, NodeAttribute):  #91 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_data_fields(_coconut_match_temp_6, NodeAttribute, 'NodeAttribute', 0)  #91 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #91 (line in Coconut source)
                        if not _coconut_match_kwargs:  #91 (line in Coconut source)
                            _coconut_match_check_0 = True  #91 (line in Coconut source)
            if _coconut_match_check_0:  #91 (line in Coconut source)

                return "nodeColor"  #91 (line in Coconut source)

        if not _coconut_match_check_0:  #92 (line in Coconut source)
            if _coconut_match_args_len == 1:  #92 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #92 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, EdgeAttribute):  #92 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_data_fields(_coconut_match_temp_8, EdgeAttribute, 'EdgeAttribute', 0)  #92 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #92 (line in Coconut source)
                        if not _coconut_match_kwargs:  #92 (line in Coconut source)
                            _coconut_match_check_0 = True  #92 (line in Coconut source)
            if _coconut_match_check_0:  #92 (line in Coconut source)

                return "edgeColor"  #92 (line in Coconut source)



        if _coconut_match_check_0 is False:  #86 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _color_field', _coconut_match_args, _coconut_match_kwargs)  #86 (line in Coconut source)




getColorScheme = getsGS(lambda gs: getattr(gs, _color_field(gs.attributeType)))  #95 (line in Coconut source)


@_coconut_tco  #98 (line in Coconut source)
def setColorScheme(scheme: ColorScheme) -> T.Any:  #98 (line in Coconut source)
    return _coconut_tail_call_of(modifyGS)(lambda gs: gs._replace(**{_color_field(gs.attributeType): scheme}))  #99 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setColorScheme)  #98 (line in Coconut source)


@_coconut_tco  #102 (line in Coconut source)
def withColorSchemeOf(gs: GraphvizState, other: GraphvizState) -> GraphvizState:  #102 (line in Coconut source)
    """gs with the color scheme that other has for its kind of attribute."""  #103 (line in Coconut source)
    _coconut_where_field_0 = _color_field(other.attributeType)  #105 (line in Coconut source)


    return _coconut_tail_call_of(gs._replace)(**{_coconut_where_field_0: getattr(other, _coconut_where_field_0)})  #104 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(withColorSchemeOf)  #102 (line in Coconut source)


__all__ = [  #108 (line in Coconut source)
    "AttributeType",  #109 (line in Coconut source)
    "GraphAttribute",  #110 (line in Coconut source)
    "SubGraphAttribute",  #111 (line in Coconut source)
    "ClusterAttribute",  #112 (line in Coconut source)
    "NodeAttribute",  #113 (line in Coconut source)
    "EdgeAttribute",  #114 (line in Coconut source)
    "GraphvizState",  #115 (line in Coconut source)
    "initialState",  #116 (line in Coconut source)
    "modifyGS",  #117 (line in Coconut source)
    "getsGS",  #118 (line in Coconut source)
    "getDirectedness",  #119 (line in Coconut source)
    "getAttributeType",  #120 (line in Coconut source)
    "getLayerSep",  #121 (line in Coconut source)
    "getLayerListSep",  #122 (line in Coconut source)
    "setDirectedness",  #123 (line in Coconut source)
    "setAttributeType",  #124 (line in Coconut source)
    "setLayerSep",  #125 (line in Coconut source)
    "setLayerListSep",  #126 (line in Coconut source)
    "getColorScheme",  #127 (line in Coconut source)
    "setColorScheme",  #128 (line in Coconut source)
    "withColorSchemeOf"]  #129 (line in Coconut source)
