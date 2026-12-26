#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x99218505

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../../prelude-source/Algebra/Graph/Export/Dot.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Algebra.Graph.Export.Dot (from the algebraic-graphs package): writing graphs
for Graphviz.

    print(exportAsIs(circuit("abc")))
    print(export(defaultStyle(str)._replace(
        graphName="numbers", vertexAttributes=x => [Attribute("color", "red")] if x > 1 else [],
    ), path([1, 2, 3])))
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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



if TYPE_CHECKING:  #11 (line in Coconut source)
    import typing as T  #11 (line in Coconut source)
else:  #11 (line in Coconut source)
    try:  #11 (line in Coconut source)
        T = _coconut.typing  #11 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #11 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #11 (line in Coconut source)

from prelude.base.show import show  #13 (line in Coconut source)
from prelude.Algebra.Graph.Export import Doc  #14 (line in Coconut source)
from prelude.Algebra.Graph.Export import _together  #14 (line in Coconut source)
from prelude.Algebra.Graph.Export import brackets  #14 (line in Coconut source)
from prelude.Algebra.Graph.Export import doubleQuotes  #14 (line in Coconut source)
from prelude.Algebra.Graph.Export import indent  #14 (line in Coconut source)
from prelude.Algebra.Graph.Export import literal  #14 (line in Coconut source)
from prelude.Algebra.Graph.Export import render  #14 (line in Coconut source)
from prelude.Algebra.Graph.Export import unlines  #14 (line in Coconut source)
from prelude.Algebra.Graph.Export import _coconut_op_U3c_U2b_U3e  #14 (line in Coconut source)
from prelude.Algebra.Graph.Export import export as _export  #25 (line in Coconut source)


class Attribute(_coconut.NamedTuple("Attribute", [("name", 'str'), ("value", 'str')])):  #28 (line in Coconut source)
    """data Attribute s = (:=) s s"""  #29 (line in Coconut source)


    __slots__ = ()  #28 (line in Coconut source)
    _coconut_is_data = True  #28 (line in Coconut source)
    __match_args__ = ('name', 'value')  #28 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #28 (line in Coconut source)
    def __eq__(self, other):  #28 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #28 (line in Coconut source)
    def __hash__(self):  #28 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #28 (line in Coconut source)
    if not TYPE_CHECKING:  #28 (line in Coconut source)
        name: str  #28 (line in Coconut source)
        value: str  #28 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #28 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #28 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #28 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #28 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #28 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, value,) = _coconut.data_field_getters(2)  #28 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #28 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'value'))  #28 (line in Coconut source)

class _coconut_union_Quoting(_coconut.union_base):  #32 (line in Coconut source)
    """
    data Quoting = DoubleQuotes | NoQuotes
    -- how the values of attributes are written
    """  #36 (line in Coconut source)
    __slots__ = ()  #32 (line in Coconut source)
    if TYPE_CHECKING:  #32 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[DoubleQuotes], _coconut.typing.Type[NoQuotes]], ...]]'  #32 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Quoting]]'  #32 (line in Coconut source)
    else:  #32 (line in Coconut source)
        _coconut_union_variants = ('DoubleQuotes', 'NoQuotes')  #32 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Quoting = _coconut.class_named(_coconut_py_str('Quoting'))(_coconut_union_Quoting)  #32 (line in Coconut source)
class DoubleQuotes(_coconut_union_Quoting, _coconut.collections.namedtuple("DoubleQuotes", ()), _coconut.union_variant):  #37 (line in Coconut source)
    __slots__ = ()  #37 (line in Coconut source)
    _coconut_is_data = True  #37 (line in Coconut source)
    __match_args__ = ()  #37 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #37 (line in Coconut source)
    def __eq__(self, other):  #37 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #37 (line in Coconut source)
    def __hash__(self):  #37 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #37 (line in Coconut source)
    if not TYPE_CHECKING:  #37 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #37 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #37 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #37 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #37 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #37 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #37 (line in Coconut source)

class NoQuotes(_coconut_union_Quoting, _coconut.collections.namedtuple("NoQuotes", ()), _coconut.union_variant):  #38 (line in Coconut source)
    __slots__ = ()  #38 (line in Coconut source)
    _coconut_is_data = True  #38 (line in Coconut source)
    __match_args__ = ()  #38 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #38 (line in Coconut source)
    def __eq__(self, other):  #38 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #38 (line in Coconut source)
    def __hash__(self):  #38 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #38 (line in Coconut source)
    if not TYPE_CHECKING:  #38 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #38 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #38 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #38 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #38 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #38 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #38 (line in Coconut source)



if TYPE_CHECKING:  #32 (line in Coconut source)
    Quoting = DoubleQuotes | NoQuotes  #32 (line in Coconut source)
else:  #32 (line in Coconut source)
    _coconut_union_Quoting.__union_variants__ = (DoubleQuotes, NoQuotes)  #32 (line in Coconut source)
    _coconut_union_Quoting.__union__ = _coconut_union_Quoting  #32 (line in Coconut source)
    Quoting = _coconut_union_Quoting  #32 (line in Coconut source)

_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #41 (line in Coconut source)
if TYPE_CHECKING:  #41 (line in Coconut source)
    class _coconut_data_fields_Style(_coconut.typing.Tuple['str', '_coconut.typing.Iterable[str]', '_coconut.typing.Iterable[Attribute]', '_coconut.typing.Iterable[Attribute]', '_coconut.typing.Iterable[Attribute]', '_coconut.typing.Callable[[_coconut_typevar_A_0], str]', '_coconut.typing.Callable[[_coconut_typevar_A_0], _coconut.typing.Iterable[Attribute]]', '_coconut.typing.Callable[[_coconut_typevar_A_0, _coconut_typevar_A_0], _coconut.typing.Iterable[Attribute]]', 'Quoting'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #41 (line in Coconut source)
        __match_args__ = ('graphName', 'preamble', 'graphAttributes', 'defaultVertexAttributes', 'defaultEdgeAttributes', 'vertexName', 'vertexAttributes', 'edgeAttributes', 'attributeQuoting')  #41 (line in Coconut source)
        def __new__(cls,  #41 (line in Coconut source)
            graphName: 'str',  #42 (line in Coconut source)
            preamble: '_coconut.typing.Iterable[str]',  #43 (line in Coconut source)
            graphAttributes: '_coconut.typing.Iterable[Attribute]',  #44 (line in Coconut source)
            defaultVertexAttributes: '_coconut.typing.Iterable[Attribute]',  #45 (line in Coconut source)
            defaultEdgeAttributes: '_coconut.typing.Iterable[Attribute]',  #46 (line in Coconut source)
            vertexName: '_coconut.typing.Callable[[_coconut_typevar_A_0], str]',  #47 (line in Coconut source)
            vertexAttributes: '_coconut.typing.Callable[[_coconut_typevar_A_0], _coconut.typing.Iterable[Attribute]]',  #48 (line in Coconut source)
            edgeAttributes: '_coconut.typing.Callable[[_coconut_typevar_A_0, _coconut_typevar_A_0], _coconut.typing.Iterable[Attribute]]',  #49 (line in Coconut source)
            attributeQuoting: 'Quoting'):  #50 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #41 (line in Coconut source)
        @_coconut.property  #41 (line in Coconut source)
        def graphName(self) -> 'str':  #41 (line in Coconut source)
            raise _coconut.NotImplementedError()  #41 (line in Coconut source)
        @_coconut.property  #41 (line in Coconut source)
        def preamble(self) -> '_coconut.typing.Iterable[str]':  #41 (line in Coconut source)
            raise _coconut.NotImplementedError()  #41 (line in Coconut source)
        @_coconut.property  #41 (line in Coconut source)
        def graphAttributes(self) -> '_coconut.typing.Iterable[Attribute]':  #41 (line in Coconut source)
            raise _coconut.NotImplementedError()  #41 (line in Coconut source)
        @_coconut.property  #41 (line in Coconut source)
        def defaultVertexAttributes(self) -> '_coconut.typing.Iterable[Attribute]':  #41 (line in Coconut source)
            raise _coconut.NotImplementedError()  #41 (line in Coconut source)
        @_coconut.property  #41 (line in Coconut source)
        def defaultEdgeAttributes(self) -> '_coconut.typing.Iterable[Attribute]':  #41 (line in Coconut source)
            raise _coconut.NotImplementedError()  #41 (line in Coconut source)
        @_coconut.property  #41 (line in Coconut source)
        def vertexName(self) -> '_coconut.typing.Callable[[_coconut_typevar_A_0], str]':  #41 (line in Coconut source)
            raise _coconut.NotImplementedError()  #41 (line in Coconut source)
        @_coconut.property  #41 (line in Coconut source)
        def vertexAttributes(self) -> '_coconut.typing.Callable[[_coconut_typevar_A_0], _coconut.typing.Iterable[Attribute]]':  #41 (line in Coconut source)
            raise _coconut.NotImplementedError()  #41 (line in Coconut source)
        @_coconut.property  #41 (line in Coconut source)
        def edgeAttributes(self) -> '_coconut.typing.Callable[[_coconut_typevar_A_0, _coconut_typevar_A_0], _coconut.typing.Iterable[Attribute]]':  #41 (line in Coconut source)
            raise _coconut.NotImplementedError()  #41 (line in Coconut source)
        @_coconut.property  #41 (line in Coconut source)
        def attributeQuoting(self) -> 'Quoting':  #41 (line in Coconut source)
            raise _coconut.NotImplementedError()  #41 (line in Coconut source)
else:  #41 (line in Coconut source)
    class _coconut_data_fields_Style(_coconut.NamedTuple("Style", [("graphName", 'str'), ("preamble", '_coconut.typing.Iterable[str]'), ("graphAttributes", '_coconut.typing.Iterable[Attribute]'), ("defaultVertexAttributes", '_coconut.typing.Iterable[Attribute]'), ("defaultEdgeAttributes", '_coconut.typing.Iterable[Attribute]'), ("vertexName", '_coconut.typing.Callable[[_coconut_typevar_A_0], str]'), ("vertexAttributes", '_coconut.typing.Callable[[_coconut_typevar_A_0], _coconut.typing.Iterable[Attribute]]'), ("edgeAttributes", '_coconut.typing.Callable[[_coconut_typevar_A_0, _coconut_typevar_A_0], _coconut.typing.Iterable[Attribute]]'), ("attributeQuoting", 'Quoting')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #41 (line in Coconut source)
        __slots__ = ()  #41 (line in Coconut source)
class Style(_coconut_data_fields_Style[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #41 (line in Coconut source)
    """
    data Style a s = Style {graphName, preamble, graphAttributes, defaultVertexAttributes, ...}
    -- what's written for a graph, where preamble is lines of any other text
    """  #55 (line in Coconut source)
    __slots__ = ()  #41 (line in Coconut source)
    _coconut_is_data = True  #41 (line in Coconut source)
    __match_args__ = ('graphName', 'preamble', 'graphAttributes', 'defaultVertexAttributes', 'defaultEdgeAttributes', 'vertexName', 'vertexAttributes', 'edgeAttributes', 'attributeQuoting')  #41 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #41 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #41 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #41 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #41 (line in Coconut source)
    def __eq__(self, other):  #41 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #41 (line in Coconut source)
    def __hash__(self):  #41 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #41 (line in Coconut source)
    if not TYPE_CHECKING:  #41 (line in Coconut source)
        graphName: str  #41 (line in Coconut source)
        preamble: _coconut.typing.Iterable[str]  #41 (line in Coconut source)
        graphAttributes: _coconut.typing.Iterable[Attribute]  #41 (line in Coconut source)
        defaultVertexAttributes: _coconut.typing.Iterable[Attribute]  #41 (line in Coconut source)
        defaultEdgeAttributes: _coconut.typing.Iterable[Attribute]  #41 (line in Coconut source)
        vertexName: _coconut.typing.Callable[[_coconut_typevar_A_0], str]  #41 (line in Coconut source)
        vertexAttributes: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut.typing.Iterable[Attribute]]  #41 (line in Coconut source)
        edgeAttributes: _coconut.typing.Callable[[_coconut_typevar_A_0, _coconut_typevar_A_0], _coconut.typing.Iterable[Attribute]]  #41 (line in Coconut source)
        attributeQuoting: Quoting  #41 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #41 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #41 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #41 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #41 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #41 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (graphName, preamble, graphAttributes, defaultVertexAttributes, defaultEdgeAttributes, vertexName, vertexAttributes, edgeAttributes, attributeQuoting,) = _coconut.data_field_getters(9)  #41 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #41 (line in Coconut source)
    def __new__(cls,  #41 (line in Coconut source)
        graphName: str,  #42 (line in Coconut source)
        preamble: _coconut.typing.Iterable[str],  #43 (line in Coconut source)
        graphAttributes: _coconut.typing.Iterable[Attribute],  #44 (line in Coconut source)
        defaultVertexAttributes: _coconut.typing.Iterable[Attribute],  #45 (line in Coconut source)
        defaultEdgeAttributes: _coconut.typing.Iterable[Attribute],  #46 (line in Coconut source)
        vertexName: _coconut.typing.Callable[[_coconut_typevar_A_0], str],  #47 (line in Coconut source)
        vertexAttributes: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut.typing.Iterable[Attribute]],  #48 (line in Coconut source)
        edgeAttributes: _coconut.typing.Callable[[_coconut_typevar_A_0, _coconut_typevar_A_0], _coconut.typing.Iterable[Attribute]],  #49 (line in Coconut source)
        attributeQuoting: Quoting=DoubleQuotes()):  #50 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (graphName, preamble, graphAttributes, defaultVertexAttributes, defaultEdgeAttributes, vertexName, vertexAttributes, edgeAttributes, attributeQuoting))  #41 (line in Coconut source)
    if not TYPE_CHECKING:  #41 (line in Coconut source)
        _coconut_data_defaults = {8: __new__.__defaults__[0]}  #41 (line in Coconut source)
        _field_defaults = {"attributeQuoting": __new__.__defaults__[0]}  #41 (line in Coconut source)
    __record_syntax__ = True  #56 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('graphName', 'preamble', 'graphAttributes', 'defaultVertexAttributes', 'defaultEdgeAttributes', 'vertexName', 'vertexAttributes', 'edgeAttributes', 'attributeQuoting'))  #56 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #59 (line in Coconut source)

def defaultStyle(vertexName: _coconut.typing.Callable[[_coconut_typevar_A_1], str]) -> Style[_coconut_typevar_A_1]:  #59 (line in Coconut source)
    """defaultStyle :: Monoid s => (a -> s) -> Style a s -- without any attributes"""  #60 (line in Coconut source)
    return Style("", [], [], [], [], vertexName, const([]), const([]))  #61 (line in Coconut source)


#: defaultStyleViaShow :: (Show a, IsString s, Monoid s) => Style a s
if not TYPE_CHECKING: _coconut_lazy_annotate_def(defaultStyle)  #59 (line in Coconut source)


defaultStyleViaShow: Style[T.Any] = defaultStyle(show)  #65 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #65 (line in Coconut source)


@_coconut_tco  #68 (line in Coconut source)
def _attributes(quoting: Quoting, attributes: _coconut.typing.Sequence[Attribute]) -> Doc:  #68 (line in Coconut source)
    quoted = doubleQuotes if (isinstance)(quoting, DoubleQuotes) else ident  #69 (line in Coconut source)
    written = [_together([a.name, "=", quoted(literal(a.value))]) for a in attributes]  #70 (line in Coconut source)
    if written:  #71 (line in Coconut source)
        return _coconut_tail_call_of(brackets)(literal(" ".join(map(render, written))))  #71 (line in Coconut source)
    return _coconut_tail_call_of(Doc)(())  #71 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_attributes)  #68 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #74 (line in Coconut source)

@_coconut_tco  #75 (line in Coconut source)
def export(style: Style[_coconut_typevar_A_2], g: T.Any) -> str:  #74 (line in Coconut source)
    """export :: (IsString s, Monoid s, Ord a, ToGraph g, ToVertex g ~ a) => Style a s -> g -> s"""  #75 (line in Coconut source)
    line = lambda x: _together([indent(2, x), "\n"])  #76 (line in Coconut source)
    attributes = lambda xs: _attributes(style.attributeQuoting, list(xs))  #77 (line in Coconut source)
    label = _coconut_base_compose(style.vertexName, (literal, 0, False), (doubleQuotes, 0, False))  #78 (line in Coconut source)

    @_coconut_tco  #80 (line in Coconut source)
    def section(name: str, given: _coconut.typing.Iterable[Attribute]) -> Doc:  #80 (line in Coconut source)
        written = attributes(given)  #81 (line in Coconut source)
        if written.parts:  #82 (line in Coconut source)
            return _coconut_tail_call_of(line)((_coconut_op_U3c_U2b_U3e)(literal(name), written))  #82 (line in Coconut source)
        return _coconut_tail_call_of(Doc)(())  #82 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(section, None, lambda: {"str": lambda: str, "_coconut": lambda: _coconut, "Attribute": lambda: Attribute, "Doc": lambda: Doc})  #80 (line in Coconut source)


    return _coconut_tail_call_of(render)(_together([(_coconut_op_U3c_U2b_U3e)(  #84 (line in Coconut source)
        literal("digraph"), literal(style.graphName)),  #85 (line in Coconut source)
        "\n{\n",  #86 (line in Coconut source)
        unlines(map(literal, style.preamble)),  #87 (line in Coconut source)
        section("graph", style.graphAttributes),  #88 (line in Coconut source)
        section("node", style.defaultVertexAttributes),  #89 (line in Coconut source)
        section("edge", style.defaultEdgeAttributes),  #90 (line in Coconut source)
        _export(  #91 (line in Coconut source)
            lambda x: line((_coconut_op_U3c_U2b_U3e)(label(x), attributes(style.vertexAttributes(x)))),  #92 (line in Coconut source)
            lambda x, y: line((_coconut_op_U3c_U2b_U3e)(  #93 (line in Coconut source)
                _together([label(x), " -> ", label(y)]),  #94 (line in Coconut source)
                attributes(style.edgeAttributes(x, y)))),  #95 (line in Coconut source)
            g),  #97 (line in Coconut source)
        "}\n"]))  #99 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(export)  #74 (line in Coconut source)


@_coconut_tco  #103 (line in Coconut source)
def exportAsIs(g: T.Any) -> str:  #103 (line in Coconut source)
    """exportAsIs :: (IsString s, Monoid s, Ord (ToVertex g), ToGraph g, ToVertex g ~ s) => g -> s -- of strs"""  #104 (line in Coconut source)
    return _coconut_tail_call_of(export)(defaultStyle(str), g)  #105 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(exportAsIs)  #103 (line in Coconut source)


@_coconut_tco  #108 (line in Coconut source)
def exportViaShow(g: T.Any) -> str:  #108 (line in Coconut source)
    """exportViaShow :: (IsString s, Monoid s, Ord (ToVertex g), Show (ToVertex g), ToGraph g) => g -> s"""  #109 (line in Coconut source)
    return _coconut_tail_call_of(export)(defaultStyleViaShow, g)  #110 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(exportViaShow)  #108 (line in Coconut source)


__all__ = [  #113 (line in Coconut source)
    "Attribute",  #114 (line in Coconut source)
    "Quoting",  #115 (line in Coconut source)
    "Style",  #116 (line in Coconut source)
    "defaultStyle",  #117 (line in Coconut source)
    "defaultStyleViaShow",  #118 (line in Coconut source)
    "export",  #119 (line in Coconut source)
    "exportAsIs",  #120 (line in Coconut source)
    "exportViaShow",  #121 (line in Coconut source)
    "DoubleQuotes",  #122 (line in Coconut source)
    "NoQuotes"]  #123 (line in Coconut source)
