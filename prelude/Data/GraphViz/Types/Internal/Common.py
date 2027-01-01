#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x149ef1ff

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../../../prelude-source/Data/GraphViz/Types/Internal/Common.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.GraphViz.Types.Internal.Common: the parts of graphs, and how statements
are printed and parsed.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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



import re as _re  #6 (line in Coconut source)
if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #7 (line in Coconut source)

from prelude.base.deriving import Ord  #9 (line in Coconut source)
from prelude.base.deriving import Read  #9 (line in Coconut source)
from prelude.base.deriving import deriving  #9 (line in Coconut source)
from prelude.base.do_notation import do  #10 (line in Coconut source)
from prelude.base.types import Just  #11 (line in Coconut source)
from prelude.base.types import Maybe  #11 (line in Coconut source)
from prelude.base.types import Nothing  #11 (line in Coconut source)
from prelude.base.types import nothing  #11 (line in Coconut source)
from prelude.Data.GraphViz.Attributes.Complete import Attribute  #12 (line in Coconut source)
from prelude.Data.GraphViz.Attributes.Complete import HeadPort  #12 (line in Coconut source)
from prelude.Data.GraphViz.Attributes.Complete import TailPort  #12 (line in Coconut source)
from prelude.Data.GraphViz.Attributes.Complete import usedByClusters  #12 (line in Coconut source)
from prelude.Data.GraphViz.Attributes.Complete import usedByGraphs  #12 (line in Coconut source)
from prelude.Data.GraphViz.Attributes.Complete import usedByNodes  #12 (line in Coconut source)
from prelude.Data.GraphViz.Attributes.Internal import PortPos  #20 (line in Coconut source)
from prelude.Data.GraphViz.Attributes.Internal import parseEdgeBasedPP  #20 (line in Coconut source)
from prelude.Data.GraphViz.Attributes.Values import Dbl  #21 (line in Coconut source)
from prelude.Data.GraphViz.Attributes.Values import Int  #21 (line in Coconut source)
from prelude.Data.GraphViz.Attributes.Values import Number  #21 (line in Coconut source)
from prelude.Data.GraphViz.Internal.State import AttributeType  #22 (line in Coconut source)
from prelude.Data.GraphViz.Internal.State import ClusterAttribute  #22 (line in Coconut source)
from prelude.Data.GraphViz.Internal.State import EdgeAttribute  #22 (line in Coconut source)
from prelude.Data.GraphViz.Internal.State import GraphvizState  #22 (line in Coconut source)
from prelude.Data.GraphViz.Internal.State import NodeAttribute  #22 (line in Coconut source)
from prelude.Data.GraphViz.Internal.State import SubGraphAttribute  #22 (line in Coconut source)
from prelude.Data.GraphViz.Internal.State import getDirectedness  #22 (line in Coconut source)
from prelude.Data.GraphViz.Internal.State import getsGS  #22 (line in Coconut source)
from prelude.Data.GraphViz.Internal.State import modifyGS  #22 (line in Coconut source)
from prelude.Data.GraphViz.Internal.State import setAttributeType  #22 (line in Coconut source)
from prelude.Data.GraphViz.Internal.State import setDirectedness  #22 (line in Coconut source)
from prelude.Data.GraphViz.Internal.State import withColorSchemeOf  #22 (line in Coconut source)
from prelude.Data.GraphViz.Internal.Util import noItems  #36 (line in Coconut source)
from prelude.Data.GraphViz.Internal.Util import isIntString  #37 (line in Coconut source)
from prelude.Data.GraphViz.Internal.Util import isNumString  #37 (line in Coconut source)
from prelude.Data.GraphViz.Parsing import Parse  #38 (line in Coconut source)
from prelude.Data.GraphViz.Parsing import both  #38 (line in Coconut source)
from prelude.Data.GraphViz.Parsing import character  #38 (line in Coconut source)
from prelude.Data.GraphViz.Parsing import discard  #38 (line in Coconut source)
from prelude.Data.GraphViz.Parsing import many1  #38 (line in Coconut source)
from prelude.Data.GraphViz.Parsing import matching  #38 (line in Coconut source)
from prelude.Data.GraphViz.Parsing import newline_  #38 (line in Coconut source)
from prelude.Data.GraphViz.Parsing import optional  #38 (line in Coconut source)
from prelude.Data.GraphViz.Parsing import parse  #38 (line in Coconut source)
from prelude.Data.GraphViz.Parsing import parseAndSpace  #38 (line in Coconut source)
from prelude.Data.GraphViz.Parsing import parseBraced  #38 (line in Coconut source)
from prelude.Data.GraphViz.Parsing import parseComma  #38 (line in Coconut source)
from prelude.Data.GraphViz.Parsing import parseList  #38 (line in Coconut source)
from prelude.Data.GraphViz.Parsing import parseUnqt  #38 (line in Coconut source)
from prelude.Data.GraphViz.Parsing import parseUnqtList  #38 (line in Coconut source)
from prelude.Data.GraphViz.Parsing import sepBy  #38 (line in Coconut source)
from prelude.Data.GraphViz.Parsing import sepBy1  #38 (line in Coconut source)
from prelude.Data.GraphViz.Parsing import string  #38 (line in Coconut source)
from prelude.Data.GraphViz.Parsing import stringRep  #38 (line in Coconut source)
from prelude.Data.GraphViz.Parsing import stringValue  #38 (line in Coconut source)
from prelude.Data.GraphViz.Parsing import then  #38 (line in Coconut source)
from prelude.Data.GraphViz.Parsing import tryParseList_  #38 (line in Coconut source)
from prelude.Data.GraphViz.Parsing import whitespace  #38 (line in Coconut source)
from prelude.Data.GraphViz.Parsing import whitespace1  #38 (line in Coconut source)
from prelude.Data.GraphViz.Parsing import wrapWhitespace  #38 (line in Coconut source)
from prelude.Data.GraphViz.Printing import DotCode  #65 (line in Coconut source)
from prelude.Data.GraphViz.Printing import DotCodeM  #65 (line in Coconut source)
from prelude.Data.GraphViz.Printing import emptyCode  #65 (line in Coconut source)
from prelude.Data.GraphViz.Printing import hcat  #65 (line in Coconut source)
from prelude.Data.GraphViz.Printing import hsep  #65 (line in Coconut source)
from prelude.Data.GraphViz.Printing import indent  #65 (line in Coconut source)
from prelude.Data.GraphViz.Printing import renderDot  #65 (line in Coconut source)
from prelude.Data.GraphViz.Printing import text  #65 (line in Coconut source)
from prelude.Data.GraphViz.Printing import toDot  #65 (line in Coconut source)
from prelude.Data.GraphViz.Printing import unqtDot  #65 (line in Coconut source)
from prelude.Data.GraphViz.Printing import unqtListToDot  #65 (line in Coconut source)
from prelude.Data.GraphViz.Printing import vcat  #65 (line in Coconut source)
from prelude.typevars import TypeForm  #79 (line in Coconut source)


# Names of graphs:


@deriving(Ord, Read)  #85 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('GraphID'))  #86 (line in Coconut source)
class _coconut_union_GraphID(_coconut.union_base):  #86 (line in Coconut source)
    """
    data GraphID = Str Text | Num Number
    """  #89 (line in Coconut source)
    __slots__ = ()  #86 (line in Coconut source)
    if TYPE_CHECKING:  #86 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Str], _coconut.typing.Type[Num]], ...]]'  #86 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_GraphID]]'  #86 (line in Coconut source)
    else:  #86 (line in Coconut source)
        _coconut_union_variants = ('Str', 'Num')  #86 (line in Coconut source)

    @_coconut_tco  #94 (line in Coconut source)
    def __unqtDot__(self: GraphID) -> DotCode:  # pyright: ignore[reportGeneralTypeIssues]  #94 (line in Coconut source)
        return _coconut_tail_call_of(unqtDot)(tuple.__getitem__(self, 0))  #94 (line in Coconut source)


    @_coconut_tco  #96 (line in Coconut source)
    def __toDot__(self: GraphID) -> DotCode:  # pyright: ignore[reportGeneralTypeIssues]  #96 (line in Coconut source)
        return _coconut_tail_call_of(toDot)(tuple.__getitem__(self, 0))  #96 (line in Coconut source)


    @staticmethod  #98 (line in Coconut source)
    @_coconut_tco  #99 (line in Coconut source)
    def __parseUnqt__() -> Parse[GraphID]:  #99 (line in Coconut source)
        return _coconut_tail_call_of(parseUnqt(str).__fmap__)(_string_num)  #99 (line in Coconut source)


    @staticmethod  #101 (line in Coconut source)
    @_coconut_tco  #102 (line in Coconut source)
    def __parse__() -> Parse[GraphID]:  #102 (line in Coconut source)
        return _coconut_tail_call_of(parse(str).__fmap__(_string_num).adjustErr)((_coconut_left_section(_coconut.operator.add, "Not a valid GraphID\n\t")))  #103 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #86 (line in Coconut source)
class Str(_coconut_union_GraphID, _coconut.NamedTuple("Str", [("text", 'str')]), _coconut.union_variant):  #90 (line in Coconut source)
    __slots__ = ()  #90 (line in Coconut source)
    _coconut_is_data = True  #90 (line in Coconut source)
    __match_args__ = ('text',)  #90 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #90 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #90 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #90 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #90 (line in Coconut source)
    def __eq__(self, other):  #90 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #90 (line in Coconut source)
    def __hash__(self):  #90 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #90 (line in Coconut source)
    if not TYPE_CHECKING:  #90 (line in Coconut source)
        text: str  #90 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #90 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #90 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #90 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #90 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #90 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (text,) = _coconut.data_field_getters(1)  #90 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #90 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('text',))  #90 (line in Coconut source)
class Num(_coconut_union_GraphID, _coconut.NamedTuple("Num", [("number", 'Number')]), _coconut.union_variant):  #91 (line in Coconut source)
    __slots__ = ()  #91 (line in Coconut source)
    _coconut_is_data = True  #91 (line in Coconut source)
    __match_args__ = ('number',)  #91 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #91 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #91 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #91 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #91 (line in Coconut source)
    def __eq__(self, other):  #91 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #91 (line in Coconut source)
    def __hash__(self):  #91 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #91 (line in Coconut source)
    if not TYPE_CHECKING:  #91 (line in Coconut source)
        number: Number  #91 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #91 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #91 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #91 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #91 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #91 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (number,) = _coconut.data_field_getters(1)  #91 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #91 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('number',))  #91 (line in Coconut source)

if TYPE_CHECKING:  #86 (line in Coconut source)
    GraphID: _coconut.typing.TypeAlias = Str | Num  #86 (line in Coconut source)
else:  #86 (line in Coconut source)
    _coconut_union_GraphID.__union_variants__ = (Str, Num)  #86 (line in Coconut source)
    _coconut_union_GraphID.__union__ = _coconut_union_GraphID  #86 (line in Coconut source)
    GraphID = _coconut_union_GraphID  #86 (line in Coconut source)

if TYPE_CHECKING:  #106 (line in Coconut source)
    def _string_num(s: str) -> GraphID:  #106 (line in Coconut source)
        """A name, which is a number if it looks like one."""  #106 (line in Coconut source)

        if isIntString(s):  #109 (line in Coconut source)
            return Num(Int(int(s)))  #109 (line in Coconut source)
        if isNumString(True, s):  #110 (line in Coconut source)
            return Num(Dbl(float(s)))  #110 (line in Coconut source)
        return Str(s)  #111 (line in Coconut source)


else:  #106 (line in Coconut source)
    @_coconut_match_params('0 s', {"s": 'str', "return": 'GraphID'})  #106 (line in Coconut source)
    def _string_num(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #106 (line in Coconut source)
        """A name, which is a number if it looks like one."""  #106 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #106 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #106 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #106 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #106 (line in Coconut source)
        if not _coconut_match_check_0:  #109 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #109 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("s" in _coconut_match_kwargs)):  #109 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("s")  #109 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_0  #109 (line in Coconut source)
                if not _coconut_match_kwargs:  #109 (line in Coconut source)
                    _coconut_match_check_0 = True  #109 (line in Coconut source)
            if _coconut_match_check_0:  #109 (line in Coconut source)
                s = _coconut_match_set_name_s  #109 (line in Coconut source)
                if isIntString(s):  #109 (line in Coconut source)

                    return Num(Int(int(s)))  #109 (line in Coconut source)
                else:  #109 (line in Coconut source)
                    _coconut_match_check_0 = False  #109 (line in Coconut source)

        if not _coconut_match_check_0:  #110 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #110 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("s" in _coconut_match_kwargs)):  #110 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("s")  #110 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_1  #110 (line in Coconut source)
                if not _coconut_match_kwargs:  #110 (line in Coconut source)
                    _coconut_match_check_0 = True  #110 (line in Coconut source)
            if _coconut_match_check_0:  #110 (line in Coconut source)
                s = _coconut_match_set_name_s  #110 (line in Coconut source)
                if isNumString(True, s):  #110 (line in Coconut source)

                    return Num(Dbl(float(s)))  #110 (line in Coconut source)
                else:  #110 (line in Coconut source)
                    _coconut_match_check_0 = False  #110 (line in Coconut source)

        if not _coconut_match_check_0:  #111 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #111 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("s" in _coconut_match_kwargs)):  #111 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("s")  #111 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_2  #111 (line in Coconut source)
                if not _coconut_match_kwargs:  #111 (line in Coconut source)
                    _coconut_match_check_0 = True  #111 (line in Coconut source)
            if _coconut_match_check_0:  #111 (line in Coconut source)
                s = _coconut_match_set_name_s  #111 (line in Coconut source)

                return Str(s)  #111 (line in Coconut source)



        if _coconut_match_check_0 is False:  #106 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _string_num', _coconut_match_args, _coconut_match_kwargs)  #106 (line in Coconut source)




if TYPE_CHECKING:  #114 (line in Coconut source)
    @_coconut_tco  #114 (line in Coconut source)
    def numericValue(graph_id: GraphID) -> Maybe[int]:  #114 (line in Coconut source)
        """
    numericValue :: GraphID -> Maybe Int
    -- the number that it is, or that it starts with, rounded
    """  #114 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #114 (line in Coconut source)
            if _coconut.isinstance(graph_id, Str):  #114 (line in Coconut source)
                pass  #114 (line in Coconut source)
            elif _coconut.isinstance(graph_id, Num):  #114 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = graph_id[0]  #114 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(Int, 1)[0] or Int) or _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(Dbl, 1)[0] or Dbl):  #114 (line in Coconut source)
                    pass  #114 (line in Coconut source)
                else:  #114 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_0)  #114 (line in Coconut source)
            else:  #114 (line in Coconut source)
                _coconut.match_must_be_total(graph_id)  #114 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Int, 'Int', 1)  # type: _coconut_matched_fields  #120 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Dbl, 'Dbl', 1)  # type: _coconut_matched_fields  #121 (line in Coconut source)
        if _coconut.isinstance(graph_id, Num) and _coconut.isinstance(graph_id.number, Int) and _coconut.bool():  #120 (line in Coconut source)
            i = _coconut.data_fields_tuple(_coconut.fields_of(Int)(graph_id.number))[0]  #120 (line in Coconut source)
            return Just(i)  #120 (line in Coconut source)
        if _coconut.isinstance(graph_id, Num) and _coconut.isinstance(graph_id.number, Dbl) and _coconut.bool():  #121 (line in Coconut source)
            x = _coconut.data_fields_tuple(_coconut.fields_of(Dbl)(graph_id.number))[0]  #121 (line in Coconut source)
            return Just(round(x))  #121 (line in Coconut source)
        if _coconut.isinstance(graph_id, Str):  #122 (line in Coconut source)
            s = graph_id.text  #122 (line in Coconut source)
            _coconut_case_match_to_0 = _re.match(r"[-+]?\d+(\.\d+)?(e[-+]?\d+)?", s, _re.IGNORECASE)  #123 (line in Coconut source)
            _coconut_case_match_check_0 = False  # type: _coconut.bool  #124 (line in Coconut source)
            if TYPE_CHECKING:  #124 (line in Coconut source)
                _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #124 (line in Coconut source)
            if _coconut_case_match_to_0 is None:  #124 (line in Coconut source)
                _coconut_case_match_check_0 = True  #124 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #124 (line in Coconut source)
                return Nothing()  #124 (line in Coconut source)
            if TYPE_CHECKING:  #125 (line in Coconut source)
                found = _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #125 (line in Coconut source)
                assert _coconut_case_match_to_0 is not None  #125 (line in Coconut source)
            found = _coconut_case_match_to_0  #125 (line in Coconut source)
            return Just(round(float(found.group())))  #125 (line in Coconut source)


        # Attributes of everything that comes after them:


        raise _coconut.NotImplementedError  #114 (line in Coconut source)
else:  #114 (line in Coconut source)
    @_coconut_tco  #114 (line in Coconut source)
    @_coconut_match_params('1 graph_id', {"graph_id": 'GraphID', "return": 'Maybe[int]'})  #114 (line in Coconut source)
    def numericValue(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #114 (line in Coconut source)
        """
    numericValue :: GraphID -> Maybe Int
    -- the number that it is, or that it starts with, rounded
    """  #114 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #114 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #114 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #114 (line in Coconut source)
        if not _coconut_match_check_1:  #120 (line in Coconut source)
            if not TYPE_CHECKING:  #120 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[0], Num)) if _coconut_match_args_len == 1 else False  #120 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #120 (line in Coconut source)
                if _coconut_match_args_len == 1:  #120 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[0]  #120 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_3, Num)):  #120 (line in Coconut source)
                        _coconut_match_temp_4 = _coconut_match_data_fields(_coconut_match_temp_3, Num, 'Num', 1)  #120 (line in Coconut source)
                        if _coconut_match_temp_4 is not None:  #120 (line in Coconut source)
                            _coconut_match_temp_5 = _coconut_match_temp_4[0]  #120 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_5, Int if TYPE_CHECKING or _coconut_type(Int) is _coconut_type else _coconut_checkable(Int)):  #120 (line in Coconut source)
                                _coconut_match_temp_6 = _coconut_match_fields(_coconut_match_temp_5, Int, 'Int', 1)  # type: _coconut_matched_fields  #120 (line in Coconut source)
                                if _coconut_match_temp_6 is not None:  #120 (line in Coconut source)
                                    _coconut_match_set_name_i = _coconut_match_temp_6[0]  #120 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #120 (line in Coconut source)
                                        _coconut_match_check_1 = True  #120 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_6 is None:  #120 (line in Coconut source)
                                    _coconut_match_check_1 = None  #120 (line in Coconut source)
                                    _coconut_match_left_out_0 = (_coconut_match_temp_5, Int, 'Int', 1, ())  #120 (line in Coconut source)
                if _coconut_match_check_1:  #120 (line in Coconut source)
                    i = _coconut_match_set_name_i  #120 (line in Coconut source)

                    return _coconut_tail_call_of(Just)(i)  #120 (line in Coconut source)

        if not _coconut_match_check_1:  #121 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #121 (line in Coconut source)
                if _coconut_match_args_len == 1:  #121 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[0]  #121 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_7, Num)):  #121 (line in Coconut source)
                        _coconut_match_temp_8 = _coconut_match_data_fields(_coconut_match_temp_7, Num, 'Num', 1)  #121 (line in Coconut source)
                        if _coconut_match_temp_8 is not None:  #121 (line in Coconut source)
                            _coconut_match_temp_9 = _coconut_match_temp_8[0]  #121 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_9, Dbl if TYPE_CHECKING or _coconut_type(Dbl) is _coconut_type else _coconut_checkable(Dbl)):  #121 (line in Coconut source)
                                _coconut_match_temp_10 = _coconut_match_fields(_coconut_match_temp_9, Dbl, 'Dbl', 1)  # type: _coconut_matched_fields  #121 (line in Coconut source)
                                if _coconut_match_temp_10 is not None:  #121 (line in Coconut source)
                                    _coconut_match_set_name_x = _coconut_match_temp_10[0]  #121 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #121 (line in Coconut source)
                                        _coconut_match_check_1 = True  #121 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_10 is None:  #121 (line in Coconut source)
                                    _coconut_match_check_1 = None  #121 (line in Coconut source)
                                    _coconut_match_left_out_0 = (_coconut_match_temp_9, Dbl, 'Dbl', 1, ())  #121 (line in Coconut source)
                if _coconut_match_check_1:  #121 (line in Coconut source)
                    x = _coconut_match_set_name_x  #121 (line in Coconut source)

                    return _coconut_tail_call_of(Just)(round(x))  #121 (line in Coconut source)

        if not _coconut_match_check_1:  #122 (line in Coconut source)
            if _coconut_match_args_len == 1:  #122 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0]  #122 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_11, Str):  #122 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_data_fields(_coconut_match_temp_11, Str, 'Str', 1)  #122 (line in Coconut source)
                    if _coconut_match_temp_12 is not None:  #122 (line in Coconut source)
                        _coconut_match_set_name_s = _coconut_match_temp_12[0]  #122 (line in Coconut source)
                        if not _coconut_match_kwargs:  #122 (line in Coconut source)
                            _coconut_match_check_1 = True  #122 (line in Coconut source)
            if _coconut_match_check_1:  #122 (line in Coconut source)
                s = _coconut_match_set_name_s  #122 (line in Coconut source)

                _coconut_case_match_to_0 = _re.match(r"[-+]?\d+(\.\d+)?(e[-+]?\d+)?", s, _re.IGNORECASE)  #123 (line in Coconut source)
                _coconut_case_match_check_0 = False  # type: _coconut.bool  #124 (line in Coconut source)
                if TYPE_CHECKING:  #124 (line in Coconut source)
                    _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #124 (line in Coconut source)
                if _coconut_case_match_to_0 is None:  #124 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #124 (line in Coconut source)
                if _coconut_case_match_check_0 is True:  #124 (line in Coconut source)
                    return _coconut_tail_call_of(Nothing)()  #124 (line in Coconut source)
                if TYPE_CHECKING:  #125 (line in Coconut source)
                    found = _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #125 (line in Coconut source)
                    assert _coconut_case_match_to_0 is not None  #125 (line in Coconut source)
                found = _coconut_case_match_to_0  #125 (line in Coconut source)
                return _coconut_tail_call_of(Just)(round(float(found.group())))  #125 (line in Coconut source)






        if not _coconut_match_check_1:  #114 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def numericValue', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_0)  #114 (line in Coconut source)




@deriving(Ord, Read)  #131 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('GlobalAttributes'))  #132 (line in Coconut source)
class _coconut_union_GlobalAttributes(_coconut.union_base):  #132 (line in Coconut source)
    """
    data GlobalAttributes = GraphAttrs {attrs :: Attributes}
                          | NodeAttrs {attrs :: Attributes} | EdgeAttrs {attrs :: Attributes}
    """  #136 (line in Coconut source)
    __slots__ = ()  #132 (line in Coconut source)
    if TYPE_CHECKING:  #132 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[GraphAttrs], _coconut.typing.Type[NodeAttrs], _coconut.typing.Type[EdgeAttrs]], ...]]'  #132 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_GlobalAttributes]]'  #132 (line in Coconut source)
    else:  #132 (line in Coconut source)
        _coconut_union_variants = ('GraphAttrs', 'NodeAttrs', 'EdgeAttrs')  #132 (line in Coconut source)

    @_coconut_tco  #142 (line in Coconut source)
    def __unqtDot__(self: GlobalAttributes) -> DotCode:  # pyright: ignore[reportGeneralTypeIssues]  #142 (line in Coconut source)
        return _coconut_tail_call_of(_attributed)(  #143 (line in Coconut source)
            True,  #144 (line in Coconut source)
            text(_GLOBALS[type(self)]),  #145 (line in Coconut source)
            _attribute_type(self),  #146 (line in Coconut source)
            _attribute_list(tuple.__getitem__(self, 0)))  #147 (line in Coconut source)


    @staticmethod  #150 (line in Coconut source)
    @_coconut_tco  #151 (line in Coconut source)
    def __unqtListToDot__(statements: _coconut.typing.Sequence[GlobalAttributes]) -> DotCode:  #151 (line in Coconut source)
        return _coconut_tail_call_of(vcat)(map(unqtDot, statements))  #152 (line in Coconut source)


    @staticmethod  #154 (line in Coconut source)
    @_coconut_tco  #155 (line in Coconut source)
    def __listToDot__(  #155 (line in Coconut source)
        statements: _coconut.typing.Sequence[GlobalAttributes]  #156 (line in Coconut source)
        ) -> DotCode:  #157 (line in Coconut source)
        return _coconut_tail_call_of(unqtListToDot)(statements)  #157 (line in Coconut source)


    @staticmethod  #159 (line in Coconut source)
    @_coconut_tco  #160 (line in Coconut source)
    def __parseUnqt__() -> Parse[GlobalAttributes]:  #160 (line in Coconut source)
        return _coconut_tail_call_of(_parse_global.onFail)(parse(Attribute).__fmap__(_as_global))  #161 (line in Coconut source)


    @staticmethod  #163 (line in Coconut source)
    @_coconut_tco  #164 (line in Coconut source)
    def __parse__() -> Parse[GlobalAttributes]:  #164 (line in Coconut source)
        return _coconut_tail_call_of(parseUnqt(GlobalAttributes).adjustErr)(  #165 (line in Coconut source)
            (_coconut_left_section(_coconut.operator.add, "Not a valid listing of global attributes\n\t")))  #166 (line in Coconut source)


    @staticmethod  #169 (line in Coconut source)
    @_coconut_tco  #170 (line in Coconut source)
    def __parseUnqtList__() -> Parse[T.List[GlobalAttributes]]:  #170 (line in Coconut source)
        return _coconut_tail_call_of(parseStatements)(parseUnqt(GlobalAttributes))  #171 (line in Coconut source)


    @staticmethod  #173 (line in Coconut source)
    @_coconut_tco  #174 (line in Coconut source)
    def __parseList__() -> Parse[T.List[GlobalAttributes]]:  #174 (line in Coconut source)
        return _coconut_tail_call_of(parseUnqtList)(GlobalAttributes)  #175 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #132 (line in Coconut source)
class GraphAttrs(_coconut_union_GlobalAttributes, _coconut.NamedTuple("GraphAttrs", [("attrs", '_coconut.typing.Sequence[Attribute]')]), _coconut.union_variant):  #137 (line in Coconut source)
    __slots__ = ()  #137 (line in Coconut source)
    _coconut_is_data = True  #137 (line in Coconut source)
    __match_args__ = ('attrs',)  #137 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #137 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #137 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #137 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #137 (line in Coconut source)
    def __eq__(self, other):  #137 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #137 (line in Coconut source)
    def __hash__(self):  #137 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #137 (line in Coconut source)
    if not TYPE_CHECKING:  #137 (line in Coconut source)
        attrs: _coconut.typing.Sequence[Attribute]  #137 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #137 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #137 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #137 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #137 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #137 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (attrs,) = _coconut.data_field_getters(1)  #137 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #137 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('attrs',))  #137 (line in Coconut source)
class NodeAttrs(_coconut_union_GlobalAttributes, _coconut.NamedTuple("NodeAttrs", [("attrs", '_coconut.typing.Sequence[Attribute]')]), _coconut.union_variant):  #138 (line in Coconut source)
    __slots__ = ()  #138 (line in Coconut source)
    _coconut_is_data = True  #138 (line in Coconut source)
    __match_args__ = ('attrs',)  #138 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #138 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #138 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #138 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #138 (line in Coconut source)
    def __eq__(self, other):  #138 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #138 (line in Coconut source)
    def __hash__(self):  #138 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #138 (line in Coconut source)
    if not TYPE_CHECKING:  #138 (line in Coconut source)
        attrs: _coconut.typing.Sequence[Attribute]  #138 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #138 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #138 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #138 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #138 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #138 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (attrs,) = _coconut.data_field_getters(1)  #138 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #138 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('attrs',))  #138 (line in Coconut source)
class EdgeAttrs(_coconut_union_GlobalAttributes, _coconut.NamedTuple("EdgeAttrs", [("attrs", '_coconut.typing.Sequence[Attribute]')]), _coconut.union_variant):  #139 (line in Coconut source)
    __slots__ = ()  #139 (line in Coconut source)
    _coconut_is_data = True  #139 (line in Coconut source)
    __match_args__ = ('attrs',)  #139 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #139 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #139 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #139 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #139 (line in Coconut source)
    def __eq__(self, other):  #139 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #139 (line in Coconut source)
    def __hash__(self):  #139 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #139 (line in Coconut source)
    if not TYPE_CHECKING:  #139 (line in Coconut source)
        attrs: _coconut.typing.Sequence[Attribute]  #139 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #139 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #139 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #139 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #139 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #139 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (attrs,) = _coconut.data_field_getters(1)  #139 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #139 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('attrs',))  #139 (line in Coconut source)

if TYPE_CHECKING:  #132 (line in Coconut source)
    GlobalAttributes: _coconut.typing.TypeAlias = GraphAttrs | NodeAttrs | EdgeAttrs  #132 (line in Coconut source)
else:  #132 (line in Coconut source)
    _coconut_union_GlobalAttributes.__union_variants__ = (GraphAttrs, NodeAttrs, EdgeAttrs)  #132 (line in Coconut source)
    _coconut_union_GlobalAttributes.__union__ = _coconut_union_GlobalAttributes  #132 (line in Coconut source)
    GlobalAttributes = _coconut_union_GlobalAttributes  #132 (line in Coconut source)

_GLOBALS: T.Mapping[type, str] = {  #178 (line in Coconut source)
    GraphAttrs: "graph",  #179 (line in Coconut source)
    NodeAttrs: "node",  #180 (line in Coconut source)
    EdgeAttrs: "edge"}  #181 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #178 (line in Coconut source)


if TYPE_CHECKING:  #185 (line in Coconut source)
    @_coconut_tco  #185 (line in Coconut source)
    def _attribute_type(globs: GlobalAttributes) -> _coconut.typing.Optional[AttributeType]:  #185 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #185 (line in Coconut source)
            if _coconut.isinstance(globs, GraphAttrs) or _coconut.isinstance(globs, NodeAttrs) or _coconut.isinstance(globs, EdgeAttrs):  #185 (line in Coconut source)
                pass  #185 (line in Coconut source)
            else:  #185 (line in Coconut source)
                _coconut.match_must_be_total(globs)  #185 (line in Coconut source)
        if _coconut.isinstance(globs, GraphAttrs):  #187 (line in Coconut source)
            return None  #187 (line in Coconut source)
        if _coconut.isinstance(globs, NodeAttrs):  #188 (line in Coconut source)
            return NodeAttribute()  #188 (line in Coconut source)
        if _coconut.isinstance(globs, EdgeAttrs):  #189 (line in Coconut source)
            return EdgeAttribute()  #189 (line in Coconut source)


        raise _coconut.NotImplementedError  #185 (line in Coconut source)
else:  #185 (line in Coconut source)
    @_coconut_tco  #185 (line in Coconut source)
    @_coconut_match_params('1 globs', {"globs": 'GlobalAttributes', "return": '_coconut.typing.Optional[AttributeType]'})  #185 (line in Coconut source)
    def _attribute_type(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #185 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #185 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #185 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #185 (line in Coconut source)
        if not _coconut_match_check_2:  #187 (line in Coconut source)
            if _coconut_match_args_len == 1:  #187 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[0]  #187 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_13, GraphAttrs):  #187 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_data_fields(_coconut_match_temp_13, GraphAttrs, 'GraphAttrs', 1)  #187 (line in Coconut source)
                    if _coconut_match_temp_14 is not None:  #187 (line in Coconut source)
                        if not _coconut_match_kwargs:  #187 (line in Coconut source)
                            _coconut_match_check_2 = True  #187 (line in Coconut source)
            if _coconut_match_check_2:  #187 (line in Coconut source)

                return None  #187 (line in Coconut source)

        if not _coconut_match_check_2:  #188 (line in Coconut source)
            if _coconut_match_args_len == 1:  #188 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0]  #188 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_15, NodeAttrs):  #188 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_data_fields(_coconut_match_temp_15, NodeAttrs, 'NodeAttrs', 1)  #188 (line in Coconut source)
                    if _coconut_match_temp_16 is not None:  #188 (line in Coconut source)
                        if not _coconut_match_kwargs:  #188 (line in Coconut source)
                            _coconut_match_check_2 = True  #188 (line in Coconut source)
            if _coconut_match_check_2:  #188 (line in Coconut source)

                return _coconut_tail_call_of(NodeAttribute)()  #188 (line in Coconut source)

        if not _coconut_match_check_2:  #189 (line in Coconut source)
            if _coconut_match_args_len == 1:  #189 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[0]  #189 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_17, EdgeAttrs):  #189 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_data_fields(_coconut_match_temp_17, EdgeAttrs, 'EdgeAttrs', 1)  #189 (line in Coconut source)
                    if _coconut_match_temp_18 is not None:  #189 (line in Coconut source)
                        if not _coconut_match_kwargs:  #189 (line in Coconut source)
                            _coconut_match_check_2 = True  #189 (line in Coconut source)
            if _coconut_match_check_2:  #189 (line in Coconut source)

                return _coconut_tail_call_of(EdgeAttribute)()  #189 (line in Coconut source)



        if _coconut_match_check_2 is False:  #185 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _attribute_type', _coconut_match_args, _coconut_match_kwargs)  #185 (line in Coconut source)




@do  #192 (line in Coconut source)
@_coconut_lazy_annotated  #193 (line in Coconut source)
async def _parse_attrs_of(  #193 (line in Coconut source)
    con: _coconut.typing.Callable[[_coconut.typing.Sequence[Attribute]], GlobalAttributes]  #194 (line in Coconut source)
    ) -> Parse[GlobalAttributes]:  #195 (line in Coconut source)
    old = await getsGS(((lambda _coconut_obj: _coconut_obj.attributeType) if TYPE_CHECKING else _coconut.operator.attrgetter("attributeType")))  #196 (line in Coconut source)
    tp = _attribute_type(con([]))  #197 (line in Coconut source)
    await setAttributeType(old if tp is None else tp)  #198 (line in Coconut source)
    attributes = await then(whitespace, parseList(Attribute))  #199 (line in Coconut source)
    await setAttributeType(old)  #200 (line in Coconut source)
    return Parse.__pure__(con(attributes))  #201 (line in Coconut source)



_parse_global: Parse[GlobalAttributes] = (  #204 (line in Coconut source)
    stringValue([(name, con) for con, name in _GLOBALS.items()]).__bind__(  #205 (line in Coconut source)
        _parse_attrs_of))  #206 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #204 (line in Coconut source)


if TYPE_CHECKING:  #211 (line in Coconut source)
    def _as_global(attribute: Attribute) -> GlobalAttributes:  #211 (line in Coconut source)
        """An attribute that's a statement by itself."""  #211 (line in Coconut source)

        if usedByGraphs(attribute) or usedByClusters(attribute):  #214 (line in Coconut source)
            _coconut_case_a_0 = attribute  #214 (line in Coconut source)
            return GraphAttrs([_coconut_case_a_0,])  #214 (line in Coconut source)
        _coconut_case_a_1 = _coconut_sentinel  #215 (line in Coconut source)
        if usedByNodes(_coconut_case_a_1):  #215 (line in Coconut source)
            return NodeAttrs([_coconut_case_a_1,])  #215 (line in Coconut source)
        _coconut_case_a_2 = _coconut_sentinel  #216 (line in Coconut source)
        return EdgeAttrs([_coconut_case_a_2,])  #216 (line in Coconut source)


else:  #211 (line in Coconut source)
    @_coconut_match_params('1 attribute', {"attribute": 'Attribute', "return": 'GlobalAttributes'})  #211 (line in Coconut source)
    def _as_global(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #211 (line in Coconut source)
        """An attribute that's a statement by itself."""  #211 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #211 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #211 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #211 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #211 (line in Coconut source)
        if not _coconut_match_check_3:  #214 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #214 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("a" in _coconut_match_kwargs)):  #214 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("a")  #214 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_match_temp_19  #214 (line in Coconut source)
                if not _coconut_match_kwargs:  #214 (line in Coconut source)
                    _coconut_match_check_3 = True  #214 (line in Coconut source)
            if _coconut_match_check_3:  #214 (line in Coconut source)
                a = _coconut_match_set_name_a  #214 (line in Coconut source)
                if usedByGraphs(a) or usedByClusters(a):  #214 (line in Coconut source)

                    return GraphAttrs([a,])  #214 (line in Coconut source)
                else:  #214 (line in Coconut source)
                    _coconut_match_check_3 = False  #214 (line in Coconut source)

        if not _coconut_match_check_3:  #215 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #215 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("a" in _coconut_match_kwargs)):  #215 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("a")  #215 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_match_temp_20  #215 (line in Coconut source)
                if not _coconut_match_kwargs:  #215 (line in Coconut source)
                    _coconut_match_check_3 = True  #215 (line in Coconut source)
            if _coconut_match_check_3:  #215 (line in Coconut source)
                a = _coconut_match_set_name_a  #215 (line in Coconut source)
                if usedByNodes(a):  #215 (line in Coconut source)

                    return NodeAttrs([a,])  #215 (line in Coconut source)
                else:  #215 (line in Coconut source)
                    _coconut_match_check_3 = False  #215 (line in Coconut source)

        if not _coconut_match_check_3:  #216 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #216 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("a" in _coconut_match_kwargs)):  #216 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("a")  #216 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_match_temp_21  #216 (line in Coconut source)
                if not _coconut_match_kwargs:  #216 (line in Coconut source)
                    _coconut_match_check_3 = True  #216 (line in Coconut source)
            if _coconut_match_check_3:  #216 (line in Coconut source)
                a = _coconut_match_set_name_a  #216 (line in Coconut source)

                return EdgeAttrs([a,])  #216 (line in Coconut source)



        if _coconut_match_check_3 is False:  #211 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _as_global', _coconut_match_args, _coconut_match_kwargs)  #211 (line in Coconut source)




def partitionGlobal(  #219 (line in Coconut source)
    statements: _coconut.typing.Iterable[GlobalAttributes]) -> (  #220 (line in Coconut source)
    _coconut.typing.Tuple[T.List[Attribute], T.List[Attribute], T.List[Attribute]]):  #221 (line in Coconut source)
    """
    partitionGlobal :: [GlobalAttributes] -> (Attributes, Attributes, Attributes)
    -- those of graphs, of nodes, and of edges
    """  #225 (line in Coconut source)
    _coconut_where_kinds_0 = collectby(type, statements, value_func=((lambda _coconut_obj: _coconut_obj.attrs) if TYPE_CHECKING else _coconut.operator.attrgetter("attrs")))  #227 (line in Coconut source)
    _coconut_where_of_kind_0 = lambda con: (list)((flatten)(_coconut_where_kinds_0[con]))  #228 (line in Coconut source)


    return (_coconut_where_of_kind_0(GraphAttrs), _coconut_where_of_kind_0(NodeAttrs), _coconut_where_of_kind_0(EdgeAttrs))  #226 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(partitionGlobal)  #219 (line in Coconut source)


def unPartitionGlobal(  #231 (line in Coconut source)
    graphs: _coconut.typing.Sequence[Attribute],  #232 (line in Coconut source)
    nodes: _coconut.typing.Sequence[Attribute],  #233 (line in Coconut source)
    edges: _coconut.typing.Sequence[Attribute]  #234 (line in Coconut source)
    ) -> T.List[GlobalAttributes]:  #235 (line in Coconut source)
    """
    unPartitionGlobal :: (Attributes, Attributes, Attributes) -> [GlobalAttributes]
    """  #238 (line in Coconut source)
    return [GraphAttrs(graphs), NodeAttrs(nodes), EdgeAttrs(edges)]  #239 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unPartitionGlobal)  #231 (line in Coconut source)


@_coconut_tco  #242 (line in Coconut source)
def withGlob(  #242 (line in Coconut source)
    func: _coconut.typing.Callable[[_coconut.typing.Sequence[Attribute]], _coconut.typing.Sequence[Attribute]],  #243 (line in Coconut source)
    globs: GlobalAttributes  #244 (line in Coconut source)
    ) -> GlobalAttributes:  #245 (line in Coconut source)
    """
    withGlob :: (Attributes -> Attributes) -> GlobalAttributes -> GlobalAttributes
    """  #248 (line in Coconut source)
    return _coconut_tail_call_of(type(globs))(func(globs.attrs))  # type: ignore  #249 (line in Coconut source)


# Nodes and edges:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withGlob)  #242 (line in Coconut source)


_coconut_typevar_N_0 = _coconut.typing.TypeVar("_coconut_typevar_N_0", infer_variance=True)  #256 (line in Coconut source)
_coconut_typevar_M_0 = _coconut.typing.TypeVar("_coconut_typevar_M_0", infer_variance=True)  #261 (line in Coconut source)
if TYPE_CHECKING:  #256 (line in Coconut source)
    class _coconut_data_fields_DotNode(_coconut.typing.Tuple['_coconut_typevar_N_0', '_coconut.typing.Sequence[Attribute]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_N_0]):  #256 (line in Coconut source)
        __match_args__ = ('nodeID', 'nodeAttributes')  #256 (line in Coconut source)
        def __new__(cls, nodeID: '_coconut_typevar_N_0', nodeAttributes: '_coconut.typing.Sequence[Attribute]'):  #256 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #256 (line in Coconut source)
        @_coconut.property  #256 (line in Coconut source)
        def nodeID(self) -> '_coconut_typevar_N_0':  #256 (line in Coconut source)
            raise _coconut.NotImplementedError()  #256 (line in Coconut source)
        @_coconut.property  #256 (line in Coconut source)
        def nodeAttributes(self) -> '_coconut.typing.Sequence[Attribute]':  #256 (line in Coconut source)
            raise _coconut.NotImplementedError()  #256 (line in Coconut source)
else:  #256 (line in Coconut source)
    class _coconut_data_fields_DotNode(_coconut.NamedTuple("DotNode", [("nodeID", '_coconut_typevar_N_0'), ("nodeAttributes", '_coconut.typing.Sequence[Attribute]')]), _coconut.typing.Generic[_coconut_typevar_N_0]):  #256 (line in Coconut source)
        __slots__ = ()  #256 (line in Coconut source)
@deriving(Ord, Read)  #255 (line in Coconut source)
class DotNode(_coconut_data_fields_DotNode[_coconut_typevar_N_0], _coconut.typing.Generic[_coconut_typevar_N_0]):  #256 (line in Coconut source)
    """
    data DotNode n = DotNode {nodeID :: n, nodeAttributes :: Attributes}
    """  #259 (line in Coconut source)

    __slots__ = ()  #256 (line in Coconut source)
    _coconut_is_data = True  #256 (line in Coconut source)
    __match_args__ = ('nodeID', 'nodeAttributes')  #256 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #256 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #256 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #256 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #256 (line in Coconut source)
    def __eq__(self, other):  #256 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #256 (line in Coconut source)
    def __hash__(self):  #256 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #256 (line in Coconut source)
    if not TYPE_CHECKING:  #256 (line in Coconut source)
        nodeID: _coconut_typevar_N_0  #256 (line in Coconut source)
        nodeAttributes: _coconut.typing.Sequence[Attribute]  #256 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #256 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #256 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #256 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #256 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #256 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #256 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (nodeID, nodeAttributes,) = _coconut.data_field_getters(2)  #256 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #256 (line in Coconut source)
    def __new__(cls, nodeID: _coconut_typevar_N_0, nodeAttributes: _coconut.typing.Sequence[Attribute]=noItems):  #256 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (nodeID, nodeAttributes))  #256 (line in Coconut source)
    if not TYPE_CHECKING:  #256 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0]}  #256 (line in Coconut source)
        _field_defaults = {"nodeAttributes": __new__.__defaults__[0]}  #256 (line in Coconut source)

    @_coconut_tco  #261 (line in Coconut source)
    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_N_0], _coconut_typevar_M_0]) -> DotNode[_coconut_typevar_M_0]:  #261 (line in Coconut source)
        return _coconut_tail_call_of(DotNode)(func(self.nodeID), self.nodeAttributes)  #262 (line in Coconut source)


    @_coconut_tco  #264 (line in Coconut source)
    def __unqtDot__(self) -> DotCode:  #264 (line in Coconut source)
        return _coconut_tail_call_of(_attributed)(  #265 (line in Coconut source)
            False,  #266 (line in Coconut source)
            toDot(self.nodeID),  #267 (line in Coconut source)
            NodeAttribute(),  #268 (line in Coconut source)
            _attributes_if_any(self.nodeAttributes))  #269 (line in Coconut source)


    @staticmethod  #272 (line in Coconut source)
    @_coconut_tco  #273 (line in Coconut source)
    def __unqtListToDot__(nodes: _coconut.typing.Sequence[DotNode[T.Any]]) -> DotCode:  #273 (line in Coconut source)
        return _coconut_tail_call_of(vcat)(map(unqtDot, nodes))  #273 (line in Coconut source)


    @staticmethod  #275 (line in Coconut source)
    @_coconut_tco  #276 (line in Coconut source)
    def __listToDot__(nodes: _coconut.typing.Sequence[DotNode[T.Any]]) -> DotCode:  #276 (line in Coconut source)
        return _coconut_tail_call_of(unqtListToDot)(nodes)  #276 (line in Coconut source)


    @staticmethod  #278 (line in Coconut source)
    @_coconut_tco  #279 (line in Coconut source)
    def __parseUnqt__(tp: TypeForm[T.Any]=str) -> Parse[DotNode[T.Any]]:  #279 (line in Coconut source)
        return _coconut_tail_call_of(_parse_attributed)(  #280 (line in Coconut source)
            NodeAttribute(),  #281 (line in Coconut source)
            ((discard)(parse(tp), _not_an_edge)).__fmap__(lambda n: lambda attrs: DotNode(n, attrs)))  #282 (line in Coconut source)


    @staticmethod  #285 (line in Coconut source)
    @_coconut_tco  #286 (line in Coconut source)
    def __parse__(tp: TypeForm[T.Any]=str) -> Parse[DotNode[T.Any]]:  #286 (line in Coconut source)
        return _coconut_tail_call_of(DotNode.__parseUnqt__)(tp)  #287 (line in Coconut source)


    @staticmethod  #289 (line in Coconut source)
    @_coconut_tco  #290 (line in Coconut source)
    def __parseUnqtList__(tp: TypeForm[T.Any]=str) -> Parse[T.List[DotNode[T.Any]]]:  #290 (line in Coconut source)
        return _coconut_tail_call_of(parseStatements)(DotNode.__parseUnqt__(tp))  #291 (line in Coconut source)


    @staticmethod  #293 (line in Coconut source)
    @_coconut_tco  #294 (line in Coconut source)
    def __parseList__(tp: TypeForm[T.Any]=str) -> Parse[T.List[DotNode[T.Any]]]:  #294 (line in Coconut source)
        return _coconut_tail_call_of(DotNode.__parseUnqtList__)(tp)  #295 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('nodeID', 'nodeAttributes'))  #295 (line in Coconut source)

_not_an_edge: Parse[str] = matching(r"(?!\s*(?:->|--)|:)", "a node, and not an edge")  #298 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #298 (line in Coconut source)


_coconut_typevar_N_1 = _coconut.typing.TypeVar("_coconut_typevar_N_1", infer_variance=True)  #302 (line in Coconut source)
_coconut_typevar_M_1 = _coconut.typing.TypeVar("_coconut_typevar_M_1", infer_variance=True)  #307 (line in Coconut source)
if TYPE_CHECKING:  #302 (line in Coconut source)
    class _coconut_data_fields_DotEdge(_coconut.typing.Tuple['_coconut_typevar_N_1', '_coconut_typevar_N_1', '_coconut.typing.Sequence[Attribute]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_N_1]):  #302 (line in Coconut source)
        __match_args__ = ('fromNode', 'toNode', 'edgeAttributes')  #302 (line in Coconut source)
        def __new__(cls, fromNode: '_coconut_typevar_N_1', toNode: '_coconut_typevar_N_1', edgeAttributes: '_coconut.typing.Sequence[Attribute]'):  #302 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #302 (line in Coconut source)
        @_coconut.property  #302 (line in Coconut source)
        def fromNode(self) -> '_coconut_typevar_N_1':  #302 (line in Coconut source)
            raise _coconut.NotImplementedError()  #302 (line in Coconut source)
        @_coconut.property  #302 (line in Coconut source)
        def toNode(self) -> '_coconut_typevar_N_1':  #302 (line in Coconut source)
            raise _coconut.NotImplementedError()  #302 (line in Coconut source)
        @_coconut.property  #302 (line in Coconut source)
        def edgeAttributes(self) -> '_coconut.typing.Sequence[Attribute]':  #302 (line in Coconut source)
            raise _coconut.NotImplementedError()  #302 (line in Coconut source)
else:  #302 (line in Coconut source)
    class _coconut_data_fields_DotEdge(_coconut.NamedTuple("DotEdge", [("fromNode", '_coconut_typevar_N_1'), ("toNode", '_coconut_typevar_N_1'), ("edgeAttributes", '_coconut.typing.Sequence[Attribute]')]), _coconut.typing.Generic[_coconut_typevar_N_1]):  #302 (line in Coconut source)
        __slots__ = ()  #302 (line in Coconut source)
@deriving(Ord, Read)  #301 (line in Coconut source)
class DotEdge(_coconut_data_fields_DotEdge[_coconut_typevar_N_1], _coconut.typing.Generic[_coconut_typevar_N_1]):  #302 (line in Coconut source)
    """
    data DotEdge n = DotEdge {fromNode, toNode :: n, edgeAttributes :: Attributes}
    """  #305 (line in Coconut source)

    __slots__ = ()  #302 (line in Coconut source)
    _coconut_is_data = True  #302 (line in Coconut source)
    __match_args__ = ('fromNode', 'toNode', 'edgeAttributes')  #302 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #302 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #302 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #302 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #302 (line in Coconut source)
    def __eq__(self, other):  #302 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #302 (line in Coconut source)
    def __hash__(self):  #302 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #302 (line in Coconut source)
    if not TYPE_CHECKING:  #302 (line in Coconut source)
        fromNode: _coconut_typevar_N_1  #302 (line in Coconut source)
        toNode: _coconut_typevar_N_1  #302 (line in Coconut source)
        edgeAttributes: _coconut.typing.Sequence[Attribute]  #302 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #302 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #302 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #302 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #302 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #302 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #302 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (fromNode, toNode, edgeAttributes,) = _coconut.data_field_getters(3)  #302 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #302 (line in Coconut source)
    def __new__(cls, fromNode: _coconut_typevar_N_1, toNode: _coconut_typevar_N_1, edgeAttributes: _coconut.typing.Sequence[Attribute]=noItems):  #302 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (fromNode, toNode, edgeAttributes))  #302 (line in Coconut source)
    if not TYPE_CHECKING:  #302 (line in Coconut source)
        _coconut_data_defaults = {2: __new__.__defaults__[0]}  #302 (line in Coconut source)
        _field_defaults = {"edgeAttributes": __new__.__defaults__[0]}  #302 (line in Coconut source)

    @_coconut_tco  #307 (line in Coconut source)
    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_N_1], _coconut_typevar_M_1]) -> DotEdge[_coconut_typevar_M_1]:  #307 (line in Coconut source)
        return _coconut_tail_call_of(DotEdge)(func(self.fromNode), func(self.toNode), self.edgeAttributes)  #308 (line in Coconut source)


    @_coconut_tco  #310 (line in Coconut source)
    def __unqtDot__(self) -> DotCode:  #310 (line in Coconut source)
        return _coconut_tail_call_of(_attributed)(  #311 (line in Coconut source)
            False,  #312 (line in Coconut source)
            hsep([toDot(self.fromNode), _arrow, toDot(self.toNode)]),  #313 (line in Coconut source)
            EdgeAttribute(),  #314 (line in Coconut source)
            _attributes_if_any(self.edgeAttributes))  #315 (line in Coconut source)


    @staticmethod  #318 (line in Coconut source)
    @_coconut_tco  #319 (line in Coconut source)
    def __unqtListToDot__(edges: _coconut.typing.Sequence[DotEdge[T.Any]]) -> DotCode:  #319 (line in Coconut source)
        return _coconut_tail_call_of(vcat)(map(unqtDot, edges))  #319 (line in Coconut source)


    @staticmethod  #321 (line in Coconut source)
    @_coconut_tco  #322 (line in Coconut source)
    def __listToDot__(edges: _coconut.typing.Sequence[DotEdge[T.Any]]) -> DotCode:  #322 (line in Coconut source)
        return _coconut_tail_call_of(unqtListToDot)(edges)  #322 (line in Coconut source)


    @staticmethod  #324 (line in Coconut source)
    @_coconut_tco  #325 (line in Coconut source)
    def __parseUnqt__(tp: TypeForm[T.Any]=str) -> Parse[DotEdge[T.Any]]:  #325 (line in Coconut source)
        return _coconut_tail_call_of(_parse_attributed)(  #326 (line in Coconut source)
            EdgeAttribute(),  #327 (line in Coconut source)
            both(_edge_between, (discard)(_edge_node(tp), _edge_type), _edge_node(tp)))  #328 (line in Coconut source)


    @staticmethod  #331 (line in Coconut source)
    @_coconut_tco  #332 (line in Coconut source)
    def __parse__(tp: TypeForm[T.Any]=str) -> Parse[DotEdge[T.Any]]:  #332 (line in Coconut source)
        return _coconut_tail_call_of(DotEdge.__parseUnqt__)(tp)  #333 (line in Coconut source)


    @staticmethod  #335 (line in Coconut source)
    @_coconut_tco  #336 (line in Coconut source)
    def __parseUnqtList__(tp: TypeForm[T.Any]=str) -> Parse[T.List[DotEdge[T.Any]]]:  #336 (line in Coconut source)
        return _coconut_tail_call_of(parseStatements(parseEdgeLine(tp)).__fmap__)(lambda edges: (list)((flatten)(edges)))  #337 (line in Coconut source)


    @staticmethod  #339 (line in Coconut source)
    @_coconut_tco  #340 (line in Coconut source)
    def __parseList__(tp: TypeForm[T.Any]=str) -> Parse[T.List[DotEdge[T.Any]]]:  #340 (line in Coconut source)
        return _coconut_tail_call_of(DotEdge.__parseUnqtList__)(tp)  #341 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('fromNode', 'toNode', 'edgeAttributes'))  #341 (line in Coconut source)

@do  #344 (line in Coconut source)
@_coconut_lazy_annotated  #345 (line in Coconut source)
async def _print_arrow() -> DotCode:  #345 (line in Coconut source)
    directed = await getDirectedness  #346 (line in Coconut source)
    return text("->" if directed else "--")  #347 (line in Coconut source)



_arrow: DotCode = _print_arrow()  #350 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #350 (line in Coconut source)

_edge_type: Parse[bool] = wrapWhitespace(  #352 (line in Coconut source)
    stringRep(True, "->").onFail(stringRep(False, "--")))  #353 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #352 (line in Coconut source)

if TYPE_CHECKING:  #356 (line in Coconut source)
    _EdgeNode = _coconut.TypeAliasType("_EdgeNode", '(_coconut.typing.Tuple[T.Any, Maybe[PortPos]])')  # type: _coconut.typing.TypeAlias  #356 (line in Coconut source)
else:  #356 (line in Coconut source)
    _EdgeNode = _coconut_type_alias('_EdgeNode', '(_coconut.typing.Tuple[T.Any, Maybe[PortPos]])', _coconut.globals())  #356 (line in Coconut source)



@_coconut_tco  #359 (line in Coconut source)
def _edge_node(tp: TypeForm[T.Any]) -> Parse[_EdgeNode]:  #359 (line in Coconut source)
    """A node, and where the edge starts or ends on it."""  #360 (line in Coconut source)
    return _coconut_tail_call_of(both)(  #361 (line in Coconut source)
        lambda node, port: (node, port),  #362 (line in Coconut source)
        parse(tp),  #363 (line in Coconut source)
        optional(then(character(":"), parseEdgeBasedPP())))  #364 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_edge_node)  #359 (line in Coconut source)


@_coconut_tco  #368 (line in Coconut source)
def _edge_nodes(tp: TypeForm[T.Any]) -> Parse[T.List[_EdgeNode]]:  #368 (line in Coconut source)
    """The nodes at one end of a statement of edges."""  #369 (line in Coconut source)
    return _coconut_tail_call_of(parseBraced(wrapWhitespace(parseStatements(_edge_node(tp)))).onFail)(  #370 (line in Coconut source)
        sepBy1(_edge_node(tp), wrapWhitespace(parseComma)))  #371 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_edge_nodes)  #368 (line in Coconut source)


def _edge_between(start: _EdgeNode, end: _EdgeNode) -> _coconut.typing.Callable[[_coconut.typing.Sequence[Attribute]], DotEdge[T.Any]]:  #375 (line in Coconut source)
    _coconut_where_ports_0 = [  #377 (line in Coconut source)
        con(port.x)  #378 (line in Coconut source)
        for con, port in ((TailPort, start[1]), (HeadPort, end[1]))  #379 (line in Coconut source)
        if (isinstance)(port, Just)]  #380 (line in Coconut source)


    return (lambda attributes: DotEdge(start[0], end[0], [*_coconut_where_ports_0, *attributes]))  #376 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_edge_between)  #375 (line in Coconut source)


@_coconut_tco  #384 (line in Coconut source)
def parseEdgeLine(tp: TypeForm[T.Any]) -> Parse[T.List[DotEdge[T.Any]]]:  #384 (line in Coconut source)
    """
    parseEdgeLine :: ParseDot n => Parse [DotEdge n]
    -- a statement like a -> {b c} -> d, which is many edges
    """  #388 (line in Coconut source)
    return _coconut_tail_call_of(_parse_attributed)(  #389 (line in Coconut source)
        EdgeAttribute(),  #390 (line in Coconut source)
        both(_all_edges, _edge_nodes(tp), many1(then(_edge_type, _edge_nodes(tp)))))  #391 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseEdgeLine)  #384 (line in Coconut source)


def _all_edges(  #395 (line in Coconut source)
    first: _coconut.typing.Sequence[_EdgeNode],  #396 (line in Coconut source)
    others: _coconut.typing.Sequence[_coconut.typing.Sequence[_EdgeNode]]) -> _coconut.typing.Callable[[_coconut.typing.Sequence[Attribute]], T.List[DotEdge[T.Any]]]:  #397 (line in Coconut source)
    _coconut_where_edges_0 = [  #400 (line in Coconut source)
        _edge_between(start, end)  #401 (line in Coconut source)
        for starts, ends in zip([first, *others], others)  #402 (line in Coconut source)
        for start in starts  #403 (line in Coconut source)
        for end in ends]  #404 (line in Coconut source)


    # Statements with attributes:


    return (lambda attributes: [edge(attributes) for edge in _coconut_where_edges_0])  #399 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_all_edges)  #395 (line in Coconut source)


@_coconut_tco  #411 (line in Coconut source)
def _attribute_list(attributes: _coconut.typing.Sequence[Attribute]) -> DotCode:  #411 (line in Coconut source)
    if attributes:  #412 (line in Coconut source)
        return _coconut_tail_call_of(unqtListToDot)(attributes)  #412 (line in Coconut source)
    return _coconut_tail_call_of(text)("[]")  #412 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_attribute_list)  #411 (line in Coconut source)


@_coconut_tco  #415 (line in Coconut source)
def _attributes_if_any(attributes: _coconut.typing.Sequence[Attribute]) -> DotCode:  #415 (line in Coconut source)
    if attributes:  #416 (line in Coconut source)
        return _coconut_tail_call_of(unqtListToDot)(attributes)  #416 (line in Coconut source)
    return emptyCode  #416 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_attributes_if_any)  #415 (line in Coconut source)


@_coconut_tco  #419 (line in Coconut source)
def _attributed(  #419 (line in Coconut source)
    is_global: bool,  #420 (line in Coconut source)
    head: DotCode,  #421 (line in Coconut source)
    tp: _coconut.typing.Optional[AttributeType],  #422 (line in Coconut source)
    attributes: DotCode  #423 (line in Coconut source)
    ) -> DotCode:  #424 (line in Coconut source)
    """
    A statement with attributes, after which only global ones keep the color
    scheme that they set.
    """  #428 (line in Coconut source)
    statement = hcat([hsep([head, attributes]), text(";")])  #429 (line in Coconut source)

    def printed(gs: GraphvizState) -> (_coconut.typing.Tuple[T.Any, GraphvizState]):  #431 (line in Coconut source)
        inside = gs if tp is None else gs._replace(attributeType=tp)  #432 (line in Coconut source)
        doc, after = statement.getDotCode(inside)  #433 (line in Coconut source)
        kept = after if is_global else (withColorSchemeOf)(after, inside)  #434 (line in Coconut source)
        return (doc, kept._replace(attributeType=gs.attributeType))  #435 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(printed, None, lambda: {"GraphvizState": lambda: GraphvizState, "_coconut": lambda: _coconut, "T": lambda: T})  #431 (line in Coconut source)


    return _coconut_tail_call_of(DotCodeM)(printed)  #437 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_attributed)  #419 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #441 (line in Coconut source)

@do  #440 (line in Coconut source)
@_coconut_lazy_annotated  #441 (line in Coconut source)
async def _parse_attributed(  #441 (line in Coconut source)
    tp: AttributeType,  #442 (line in Coconut source)
    p: Parse[_coconut.typing.Callable[[_coconut.typing.Sequence[Attribute]], _coconut_typevar_A_0]]  #443 (line in Coconut source)
    ) -> Parse[_coconut_typevar_A_0]:  #444 (line in Coconut source)
    before = await getsGS(ident)  #445 (line in Coconut source)
    await setAttributeType(tp)  #446 (line in Coconut source)
    func = await p  #447 (line in Coconut source)
    attributes = await tryParseList_(then(whitespace, parseList(Attribute)))  #448 (line in Coconut source)
    await modifyGS(  #449 (line in Coconut source)
        lambda after: ((withColorSchemeOf)(after, before._replace(attributeType=tp)))._replace(  #450 (line in Coconut source)
            attributeType=before.attributeType))  #451 (line in Coconut source)
    return Parse.__pure__(func(attributes))  #454 (line in Coconut source)


# Graphs and subgraphs:



@do  #460 (line in Coconut source)
@_coconut_lazy_annotated  #461 (line in Coconut source)
async def printGraphID(strict: bool, directed: bool, name: Maybe[GraphID]) -> DotCode:  #461 (line in Coconut source)
    """
    printGraphID :: (a -> Bool) -> (a -> Bool) -> (a -> Maybe GraphID) -> a -> DotCode
    """  #464 (line in Coconut source)
    await setDirectedness(directed)  #465 (line in Coconut source)
    return hsep([  #466 (line in Coconut source)
        text("strict") if strict else emptyCode,  #467 (line in Coconut source)
        text("digraph" if directed else "graph"),  #468 (line in Coconut source)
        _print_name(name)])  #469 (line in Coconut source)



if TYPE_CHECKING:  #473 (line in Coconut source)
    @_coconut_tco  #473 (line in Coconut source)
    def _print_name(name: Maybe[GraphID]) -> DotCode:  #473 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #473 (line in Coconut source)
            if _coconut.isinstance(name, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(name, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #473 (line in Coconut source)
                pass  #473 (line in Coconut source)
            else:  #473 (line in Coconut source)
                _coconut.match_must_be_total(name)  #473 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #475 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #476 (line in Coconut source)
        if _coconut.isinstance(name, Just):  #475 (line in Coconut source)
            x = _coconut.data_fields_tuple(_coconut.fields_of(Just)(name))[0]  #475 (line in Coconut source)
            return toDot(x)  #475 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #476 (line in Coconut source)
        if _coconut.is_instance(name, _coconut_case_instance_0):  #476 (line in Coconut source)
            return emptyCode  #476 (line in Coconut source)


        raise _coconut.NotImplementedError  #473 (line in Coconut source)
else:  #473 (line in Coconut source)
    @_coconut_tco  #473 (line in Coconut source)
    @_coconut_match_params('1 name', {"name": 'Maybe[GraphID]', "return": 'DotCode'})  #473 (line in Coconut source)
    def _print_name(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #473 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #473 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #473 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #473 (line in Coconut source)
        if not _coconut_match_check_4:  #475 (line in Coconut source)
            if _coconut_match_args_len == 1:  #475 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[0]  #475 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_22, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #475 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_fields(_coconut_match_temp_22, Just, 'Just', 1)  # type: _coconut_matched_fields  #475 (line in Coconut source)
                    if _coconut_match_temp_23 is not None:  #475 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_23[0]  #475 (line in Coconut source)
                        if not _coconut_match_kwargs:  #475 (line in Coconut source)
                            _coconut_match_check_4 = True  #475 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_23 is None:  #475 (line in Coconut source)
                        _coconut_match_check_4 = None  #475 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_22, Just, 'Just', 1, ())  #475 (line in Coconut source)
            if _coconut_match_check_4:  #475 (line in Coconut source)
                x = _coconut_match_set_name_x  #475 (line in Coconut source)

                return _coconut_tail_call_of(toDot)(x)  #475 (line in Coconut source)

        if not _coconut_match_check_4:  #476 (line in Coconut source)
            if _coconut_match_args_len == 1:  #476 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[0]  #476 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_24, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #476 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_fields(_coconut_match_temp_24, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #476 (line in Coconut source)
                    if _coconut_match_temp_25 is not None:  #476 (line in Coconut source)
                        if not _coconut_match_kwargs:  #476 (line in Coconut source)
                            _coconut_match_check_4 = True  #476 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_25 is None:  #476 (line in Coconut source)
                        _coconut_match_check_4 = None  #476 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_24, Nothing, 'Nothing', 0, ())  #476 (line in Coconut source)
            if _coconut_match_check_4:  #476 (line in Coconut source)

                return emptyCode  #476 (line in Coconut source)



        if not _coconut_match_check_4:  #473 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _print_name', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_4 is None and _coconut_match_left_out_1)  #473 (line in Coconut source)




@do  #479 (line in Coconut source)
@_coconut_lazy_annotated  #480 (line in Coconut source)
async def parseGraphID() -> Parse[(_coconut.typing.Tuple[bool, bool, Maybe[GraphID]])]:  #480 (line in Coconut source)
    """
    parseGraphID :: (Bool -> Bool -> Maybe GraphID -> a) -> Parse a
    -- whether the graph is strict and directed, and its name
    """  #484 (line in Coconut source)
    await whitespace  #485 (line in Coconut source)
    strict = await optional(parseAndSpace(string("strict")))  #486 (line in Coconut source)
    directed = await parseAndSpace(stringValue([("digraph", True), ("graph", False)]))  #487 (line in Coconut source)
    await setDirectedness(directed)  #488 (line in Coconut source)
    name = await optional(parseAndSpace(parse(GraphID)))  #489 (line in Coconut source)
    return Parse.__pure__((strict != nothing, directed, name))  #490 (line in Coconut source)



@do  #493 (line in Coconut source)
@_coconut_lazy_annotated  #494 (line in Coconut source)
async def printStmtBased(  #494 (line in Coconut source)
    tp: AttributeType,  #495 (line in Coconut source)
    head: DotCode,  #496 (line in Coconut source)
    statements: DotCode  #497 (line in Coconut source)
    ) -> DotCode:  #498 (line in Coconut source)
    """
    printStmtBased :: (a -> DotCode) -> (a -> AttributeType) -> (a -> stmts) -> (stmts -> DotCode) -> a -> DotCode
    -- statements in braces, which change nothing for what comes after them
    """  #502 (line in Coconut source)
    before = await getsGS(ident)  #503 (line in Coconut source)
    await setAttributeType(tp)  #504 (line in Coconut source)
    doc = await vcat([hsep([head, text("{")]), indent(4, statements), text("}")])  #505 (line in Coconut source)
    await modifyGS(lambda _: before)  #506 (line in Coconut source)
    return DotCodeM.__pure__(doc)  #507 (line in Coconut source)



_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #510 (line in Coconut source)

@_coconut_tco  #513 (line in Coconut source)
def parseBracesBased(tp: AttributeType, p: Parse[_coconut_typevar_A_1]) -> Parse[_coconut_typevar_A_1]:  #510 (line in Coconut source)
    """
    parseBracesBased :: AttributeType -> Parse a -> Parse a
    """  #513 (line in Coconut source)
    return _coconut_tail_call_of(_parse_braces(tp, p).adjustErr)((_coconut_left_section(_coconut.operator.add, "Not a valid value wrapped in braces.\n\t")))  #514 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseBracesBased)  #510 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #518 (line in Coconut source)

@do  #517 (line in Coconut source)
@_coconut_lazy_annotated  #518 (line in Coconut source)
async def _parse_braces(tp: AttributeType, p: Parse[_coconut_typevar_A_2]) -> Parse[_coconut_typevar_A_2]:  #518 (line in Coconut source)
    before = await getsGS(ident)  #519 (line in Coconut source)
    await setAttributeType(tp)  #520 (line in Coconut source)
    x = await then(whitespace, parseBraced(wrapWhitespace(p)))  #521 (line in Coconut source)
    await modifyGS(lambda _: before)  #522 (line in Coconut source)
    return Parse.__pure__(x)  #523 (line in Coconut source)



@_coconut_tco  #526 (line in Coconut source)
def printSubGraphID(is_cluster: bool, name: Maybe[GraphID]) -> DotCode:  #526 (line in Coconut source)
    """
    printSubGraphID :: (a -> (Bool, Maybe GraphID)) -> a -> DotCode
    -- clusters are the subgraphs whose names begin with "cluster"
    """  #530 (line in Coconut source)
    return _coconut_tail_call_of(hsep)([text("subgraph"), _cluster_name(name) if is_cluster else _print_name(name)])  #531 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(printSubGraphID)  #526 (line in Coconut source)


if TYPE_CHECKING:  #534 (line in Coconut source)
    @_coconut_tco  #534 (line in Coconut source)
    def _cluster_name(name: Maybe[GraphID]) -> DotCode:  #534 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_3() -> None:  #534 (line in Coconut source)
            if _coconut.isinstance(name, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing) or _coconut.isinstance(name, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #534 (line in Coconut source)
                pass  #534 (line in Coconut source)
            else:  #534 (line in Coconut source)
                _coconut.match_must_be_total(name)  #534 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #536 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #537 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #538 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #536 (line in Coconut source)
        if _coconut.is_instance(name, _coconut_case_instance_1):  #536 (line in Coconut source)
            return text("cluster")  #536 (line in Coconut source)
        if _coconut.isinstance(name, Just) and _coconut.bool():  #537 (line in Coconut source)
            _coconut_case_item_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(name))[0]  #537 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, Str)  #537 (line in Coconut source)
            s = _coconut_case_item_0.text  #537 (line in Coconut source)
            return toDot("cluster_" + s)  #537 (line in Coconut source)
        if _coconut.isinstance(name, Just):  #538 (line in Coconut source)
            _coconut_case_name_0 = _coconut_sentinel  #538 (line in Coconut source)
            return toDot("cluster_" + renderDot(unqtDot(_coconut_case_name_0)))  #538 (line in Coconut source)


        raise _coconut.NotImplementedError  #534 (line in Coconut source)
else:  #534 (line in Coconut source)
    @_coconut_tco  #534 (line in Coconut source)
    @_coconut_match_params('1 name', {"name": 'Maybe[GraphID]', "return": 'DotCode'})  #534 (line in Coconut source)
    def _cluster_name(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #534 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #534 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #534 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #534 (line in Coconut source)
        if not TYPE_CHECKING:  #534 (line in Coconut source)
            _coconut_match_temp_26 = _coconut_sentinel  #534 (line in Coconut source)
        if not _coconut_match_check_5:  #536 (line in Coconut source)
            if _coconut_match_args_len == 1:  #536 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[0]  #536 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_27, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #536 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_fields(_coconut_match_temp_27, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #536 (line in Coconut source)
                    if _coconut_match_temp_28 is not None:  #536 (line in Coconut source)
                        if not _coconut_match_kwargs:  #536 (line in Coconut source)
                            _coconut_match_check_5 = True  #536 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_28 is None:  #536 (line in Coconut source)
                        _coconut_match_check_5 = None  #536 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_27, Nothing, 'Nothing', 0, ())  #536 (line in Coconut source)
            if _coconut_match_check_5:  #536 (line in Coconut source)

                return _coconut_tail_call_of(text)("cluster")  #536 (line in Coconut source)

        if not _coconut_match_check_5:  #537 (line in Coconut source)
            if not TYPE_CHECKING:  #537 (line in Coconut source)
                _coconut_case_fact_1 = (_coconut.isinstance(_coconut_match_args[0], Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))) if _coconut_match_args_len == 1 else False  #537 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1:  #537 (line in Coconut source)
                if _coconut_match_args_len == 1:  #537 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_args[0]  #537 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_29, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #537 (line in Coconut source)
                        _coconut_match_temp_26 = _coconut_match_fields(_coconut_match_temp_29, Just, 'Just', 1)  # type: _coconut_matched_fields  #537 (line in Coconut source)
                        if _coconut_match_temp_26 is not None:  #537 (line in Coconut source)
                            _coconut_match_temp_30 = _coconut_match_temp_26[0]  #537 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_30, Str):  #537 (line in Coconut source)
                                _coconut_match_temp_31 = _coconut_match_data_fields(_coconut_match_temp_30, Str, 'Str', 1)  #537 (line in Coconut source)
                                if _coconut_match_temp_31 is not None:  #537 (line in Coconut source)
                                    _coconut_match_set_name_s = _coconut_match_temp_31[0]  #537 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #537 (line in Coconut source)
                                        _coconut_match_check_5 = True  #537 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_26 is None:  #537 (line in Coconut source)
                            _coconut_match_check_5 = None  #537 (line in Coconut source)
                            _coconut_match_left_out_2 = (_coconut_match_temp_29, Just, 'Just', 1, ())  #537 (line in Coconut source)
                if _coconut_match_check_5:  #537 (line in Coconut source)
                    s = _coconut_match_set_name_s  #537 (line in Coconut source)

                    return _coconut_tail_call_of(toDot)("cluster_" + s)  #537 (line in Coconut source)

        if not _coconut_match_check_5:  #538 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1:  #538 (line in Coconut source)
                if _coconut_match_args_len == 1:  #538 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_args[0]  #538 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_32, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #538 (line in Coconut source)
                        _coconut_match_temp_33 = _coconut_match_fields(_coconut_match_temp_32, Just, 'Just', 1) if TYPE_CHECKING or _coconut_match_temp_26 is not _coconut_match_temp_32 else _coconut_match_temp_32  # type: _coconut_matched_fields  #538 (line in Coconut source)
                        if _coconut_match_temp_33 is not None:  #538 (line in Coconut source)
                            _coconut_match_set_name_name = _coconut_match_temp_33[0]  #538 (line in Coconut source)
                            if not _coconut_match_kwargs:  #538 (line in Coconut source)
                                _coconut_match_check_5 = True  #538 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_33 is None:  #538 (line in Coconut source)
                            _coconut_match_check_5 = None  #538 (line in Coconut source)
                            _coconut_match_left_out_2 = (_coconut_match_temp_32, Just, 'Just', 1, ())  #538 (line in Coconut source)
                if _coconut_match_check_5:  #538 (line in Coconut source)
                    name = _coconut_match_set_name_name  #538 (line in Coconut source)

                    return _coconut_tail_call_of(toDot)("cluster_" + renderDot(unqtDot(name)))  #538 (line in Coconut source)



        if not _coconut_match_check_5:  #534 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _cluster_name', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_5 is None and _coconut_match_left_out_2)  #534 (line in Coconut source)




@_coconut_tco  #541 (line in Coconut source)
def subGraphType(is_cluster: bool) -> AttributeType:  #541 (line in Coconut source)
    if is_cluster:  #542 (line in Coconut source)
        return _coconut_tail_call_of(ClusterAttribute)()  #542 (line in Coconut source)
    return _coconut_tail_call_of(SubGraphAttribute)()  #542 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(subGraphType)  #541 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #545 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #545 (line in Coconut source)

@_coconut_tco  #552 (line in Coconut source)
def parseSubGraph(  #545 (line in Coconut source)
    make: _coconut.typing.Callable[[bool, Maybe[GraphID], _coconut_typevar_A_3], _coconut_typevar_B_0],  #546 (line in Coconut source)
    statements: Parse[_coconut_typevar_A_3]  #547 (line in Coconut source)
    ) -> Parse[_coconut_typevar_B_0]:  #548 (line in Coconut source)
    """
    parseSubGraph :: (Bool -> Maybe GraphID -> stmt -> c) -> Parse stmt -> Parse c
    -- the word subgraph is optional if it doesn't have a name
    """  #552 (line in Coconut source)
    return _coconut_tail_call_of(then(string("subgraph"), then(whitespace1, _parse_cluster_id)).__bind__(  #553 (line in Coconut source)
        lambda found:  #554 (line in Coconut source)
        parseBracesBased(subGraphType(found[0]), statements).__fmap__(  #555 (line in Coconut source)
            lambda stmts: make(*found, stmts))  #556 (line in Coconut source)
        ).onFail)(  #558 (line in Coconut source)
        parseBracesBased(SubGraphAttribute(), statements).__fmap__(  #559 (line in Coconut source)
            lambda stmts: make(False, nothing, stmts)))  #560 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseSubGraph)  #545 (line in Coconut source)


if TYPE_CHECKING:  #565 (line in Coconut source)
    def _is_cluster_id(name: GraphID) -> (_coconut.typing.Tuple[bool, Maybe[GraphID]]):  #565 (line in Coconut source)
        """Whether a subgraph's name makes it a cluster, and its name without that."""  #565 (line in Coconut source)

        if _coconut.isinstance(name, Str):  #568 (line in Coconut source)
            _coconut_case_s_0 = name.text  #568 (line in Coconut source)
            if _coconut_case_s_0.lower().startswith("cluster"):  #568 (line in Coconut source)
                _coconut_where_rest_0 = _coconut_case_s_0[len("cluster"):].removeprefix("_")  #570 (line in Coconut source)
                return (True, Just(_string_num(_coconut_where_rest_0)) if _coconut_where_rest_0 else nothing)  #569 (line in Coconut source)

        if _coconut.isinstance(name, Str) and name.text == "":  #571 (line in Coconut source)
            return (False, nothing)  #571 (line in Coconut source)
        if _coconut.isinstance(name, Str):  #572 (line in Coconut source)
            _coconut_case_s_1 = name.text  #572 (line in Coconut source)
            return (False, Just(_string_num(_coconut_case_s_1)))  #572 (line in Coconut source)
        return (False, Just(name))  #573 (line in Coconut source)


else:  #565 (line in Coconut source)
    @_coconut_match_params('0 name', {"name": 'GraphID', "return": '(_coconut.typing.Tuple[bool, Maybe[GraphID]])'})  #565 (line in Coconut source)
    def _is_cluster_id(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #565 (line in Coconut source)
        """Whether a subgraph's name makes it a cluster, and its name without that."""  #565 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #565 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #565 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #565 (line in Coconut source)
        if not _coconut_match_check_6:  #568 (line in Coconut source)
            if not TYPE_CHECKING:  #568 (line in Coconut source)
                _coconut_case_fact_2 = (_coconut.isinstance(_coconut_match_args[0], Str)) if _coconut_match_args_len == 1 else False  #568 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_2:  #568 (line in Coconut source)
                if _coconut_match_args_len == 1:  #568 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_match_args[0]  #568 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_34, Str)):  #568 (line in Coconut source)
                        _coconut_match_temp_35 = _coconut_match_data_fields(_coconut_match_temp_34, Str, 'Str', 1)  #568 (line in Coconut source)
                        if _coconut_match_temp_35 is not None:  #568 (line in Coconut source)
                            _coconut_match_set_name_s = _coconut_match_temp_35[0]  #568 (line in Coconut source)
                            if not _coconut_match_kwargs:  #568 (line in Coconut source)
                                _coconut_match_check_6 = True  #568 (line in Coconut source)
                if _coconut_match_check_6:  #568 (line in Coconut source)
                    s = _coconut_match_set_name_s  #568 (line in Coconut source)
                    if s.lower().startswith("cluster"):  #568 (line in Coconut source)

                        _coconut_where_rest_0 = s[len("cluster"):].removeprefix("_")  #570 (line in Coconut source)
                        return (True, Just(_string_num(_coconut_where_rest_0)) if _coconut_where_rest_0 else nothing)  #569 (line in Coconut source)

                    else:  #568 (line in Coconut source)
                        _coconut_match_check_6 = False  #568 (line in Coconut source)
                        if not TYPE_CHECKING:  #568 (line in Coconut source)
                            _coconut_case_fact_2 = (_coconut.isinstance(_coconut_match_args[0], Str)) if _coconut_match_args_len == 1 else False  #568 (line in Coconut source)

        if not _coconut_match_check_6:  #571 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_2:  #571 (line in Coconut source)
                if _coconut_match_args_len == 1:  #571 (line in Coconut source)
                    _coconut_match_temp_36 = _coconut_match_args[0]  #571 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_36, Str)):  #571 (line in Coconut source)
                        _coconut_match_temp_37 = _coconut_match_data_fields(_coconut_match_temp_36, Str, 'Str', 1)  #571 (line in Coconut source)
                        if (_coconut_match_temp_37 is not None) and (_coconut_match_temp_37[0] == ""):  #571 (line in Coconut source)
                            if not _coconut_match_kwargs:  #571 (line in Coconut source)
                                _coconut_match_check_6 = True  #571 (line in Coconut source)
                if _coconut_match_check_6:  #571 (line in Coconut source)

                    return (False, nothing)  #571 (line in Coconut source)

        if not _coconut_match_check_6:  #572 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_2:  #572 (line in Coconut source)
                if _coconut_match_args_len == 1:  #572 (line in Coconut source)
                    _coconut_match_temp_38 = _coconut_match_args[0]  #572 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_38, Str)):  #572 (line in Coconut source)
                        _coconut_match_temp_39 = _coconut_match_data_fields(_coconut_match_temp_38, Str, 'Str', 1)  #572 (line in Coconut source)
                        if _coconut_match_temp_39 is not None:  #572 (line in Coconut source)
                            _coconut_match_set_name_s = _coconut_match_temp_39[0]  #572 (line in Coconut source)
                            if not _coconut_match_kwargs:  #572 (line in Coconut source)
                                _coconut_match_check_6 = True  #572 (line in Coconut source)
                if _coconut_match_check_6:  #572 (line in Coconut source)
                    s = _coconut_match_set_name_s  #572 (line in Coconut source)

                    return (False, Just(_string_num(s)))  #572 (line in Coconut source)

        if not _coconut_match_check_6:  #573 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("name" in _coconut_match_kwargs)):  #573 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("name")  #573 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_temp_40  #573 (line in Coconut source)
                if not _coconut_match_kwargs:  #573 (line in Coconut source)
                    _coconut_match_check_6 = True  #573 (line in Coconut source)
            if _coconut_match_check_6:  #573 (line in Coconut source)
                name = _coconut_match_set_name_name  #573 (line in Coconut source)

                return (False, Just(name))  #573 (line in Coconut source)



        if _coconut_match_check_6 is False:  #565 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _is_cluster_id', _coconut_match_args, _coconut_match_kwargs)  #565 (line in Coconut source)




_parse_cluster_id: Parse[(_coconut.typing.Tuple[bool, Maybe[GraphID]])] = (  #576 (line in Coconut source)
    parseAndSpace(parse(GraphID))  #577 (line in Coconut source)
    .__fmap__(_is_cluster_id)  #578 (line in Coconut source)
    .onFail(Parse.__pure__((False, nothing))))  #579 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #576 (line in Coconut source)

_statement_end: Parse[T.Any] = then(  #582 (line in Coconut source)
    matching(r"\s*(?:;|\r\n|\n|\r)|\s+", "the end of a statement"),  #583 (line in Coconut source)
    newline_)  #584 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #582 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #588 (line in Coconut source)

@_coconut_tco  #592 (line in Coconut source)
def parseStatements(p: Parse[_coconut_typevar_A_4]) -> Parse[T.List[_coconut_typevar_A_4]]:  #588 (line in Coconut source)
    """
    parseStatements :: Parse a -> Parse [a]
    -- statements with semicolons, new lines, or only spaces after them
    """  #592 (line in Coconut source)
    return _coconut_tail_call_of((discard))(sepBy(then(whitespace, p), _statement_end), optional(_statement_end))  #593 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseStatements)  #588 (line in Coconut source)


__all__ = [  #596 (line in Coconut source)
    "GraphID",  #597 (line in Coconut source)
    "Str",  #598 (line in Coconut source)
    "Num",  #599 (line in Coconut source)
    "numericValue",  #600 (line in Coconut source)
    "GlobalAttributes",  #601 (line in Coconut source)
    "GraphAttrs",  #602 (line in Coconut source)
    "NodeAttrs",  #603 (line in Coconut source)
    "EdgeAttrs",  #604 (line in Coconut source)
    "partitionGlobal",  #605 (line in Coconut source)
    "unPartitionGlobal",  #606 (line in Coconut source)
    "withGlob",  #607 (line in Coconut source)
    "DotNode",  #608 (line in Coconut source)
    "DotEdge",  #609 (line in Coconut source)
    "parseEdgeLine",  #610 (line in Coconut source)
    "printGraphID",  #611 (line in Coconut source)
    "parseGraphID",  #612 (line in Coconut source)
    "printStmtBased",  #613 (line in Coconut source)
    "parseBracesBased",  #614 (line in Coconut source)
    "printSubGraphID",  #615 (line in Coconut source)
    "subGraphType",  #616 (line in Coconut source)
    "parseSubGraph",  #617 (line in Coconut source)
    "parseStatements"]  #618 (line in Coconut source)
