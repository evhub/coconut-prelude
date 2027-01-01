#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x8a446753

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../prelude-source/Yesod/Test/CssQuery.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Yesod.Test.CssQuery: the CSS selectors that say where to look in a page.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__))))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-2])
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



from prelude.base.deriving import Ord  #5 (line in Coconut source)
from prelude.base.deriving import Read  #5 (line in Coconut source)
from prelude.base.deriving import deriving  #5 (line in Coconut source)
from prelude.base.operators import _coconut_op_U3c_U24_U3e  #6 (line in Coconut source)
from prelude.base.operators import _coconut_op_U3c_U2a  #6 (line in Coconut source)
from prelude.base.operators import _coconut_op_U2a_U3e  #6 (line in Coconut source)
from prelude.base.operators import _coconut_op_U3c_U2a_U3e  #6 (line in Coconut source)
from prelude.base.types import Either  #7 (line in Coconut source)
from prelude.Data.Attoparsec.Text import Parser  #8 (line in Coconut source)
from prelude.Data.Attoparsec.Text import char  #8 (line in Coconut source)
from prelude.Data.Attoparsec.Text import choice  #8 (line in Coconut source)
from prelude.Data.Attoparsec.Text import endOfInput  #8 (line in Coconut source)
from prelude.Data.Attoparsec.Text import many1  #8 (line in Coconut source)
from prelude.Data.Attoparsec.Text import many_  #8 (line in Coconut source)
from prelude.Data.Attoparsec.Text import option  #8 (line in Coconut source)
from prelude.Data.Attoparsec.Text import parseOnly  #8 (line in Coconut source)
from prelude.Data.Attoparsec.Text import satisfy  #8 (line in Coconut source)
from prelude.Data.Attoparsec.Text import sepBy  #8 (line in Coconut source)
from prelude.Data.Attoparsec.Text import string  #8 (line in Coconut source)
from prelude.Data.Attoparsec.Text import takeWhile  #8 (line in Coconut source)
from prelude.Data.Char import isAlpha  #22 (line in Coconut source)
from prelude.Data.Char import isAlphaNum  #22 (line in Coconut source)
from prelude.util import curried  #23 (line in Coconut source)


@deriving(Ord, Read)  #26 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('Selector'))  #27 (line in Coconut source)
class _coconut_union_Selector(_coconut.union_base):  #27 (line in Coconut source)
    """
    data Selector
        = ById Text | ByClass Text | ByTagName Text | ByAttrExists Text
        | ByAttrEquals Text Text | ByAttrContains Text Text
        | ByAttrStarts Text Text | ByAttrEnds Text Text
    """  #33 (line in Coconut source)
    __slots__ = ()  #27 (line in Coconut source)
    if TYPE_CHECKING:  #27 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[ById], _coconut.typing.Type[ByClass], _coconut.typing.Type[ByTagName], _coconut.typing.Type[ByAttrExists], _coconut.typing.Type[ByAttrEquals], _coconut.typing.Type[ByAttrContains], _coconut.typing.Type[ByAttrStarts], _coconut.typing.Type[ByAttrEnds]], ...]]'  #27 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Selector]]'  #27 (line in Coconut source)
    else:  #27 (line in Coconut source)
        _coconut_union_variants = ('ById', 'ByClass', 'ByTagName', 'ByAttrExists', 'ByAttrEquals', 'ByAttrContains', 'ByAttrStarts', 'ByAttrEnds')  #27 (line in Coconut source)
class ById(_coconut_union_Selector, _coconut.NamedTuple("ById", [("name", 'str')]), _coconut.union_variant):  #34 (line in Coconut source)
    __slots__ = ()  #34 (line in Coconut source)
    _coconut_is_data = True  #34 (line in Coconut source)
    __match_args__ = ('name',)  #34 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #34 (line in Coconut source)
    def __eq__(self, other):  #34 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #34 (line in Coconut source)
    def __hash__(self):  #34 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #34 (line in Coconut source)
    if not TYPE_CHECKING:  #34 (line in Coconut source)
        name: str  #34 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #34 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #34 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #34 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #34 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #34 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name,) = _coconut.data_field_getters(1)  #34 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #34 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name',))  #34 (line in Coconut source)
class ByClass(_coconut_union_Selector, _coconut.NamedTuple("ByClass", [("name", 'str')]), _coconut.union_variant):  #35 (line in Coconut source)
    __slots__ = ()  #35 (line in Coconut source)
    _coconut_is_data = True  #35 (line in Coconut source)
    __match_args__ = ('name',)  #35 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #35 (line in Coconut source)
    def __eq__(self, other):  #35 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #35 (line in Coconut source)
    def __hash__(self):  #35 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #35 (line in Coconut source)
    if not TYPE_CHECKING:  #35 (line in Coconut source)
        name: str  #35 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #35 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #35 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #35 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #35 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #35 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name,) = _coconut.data_field_getters(1)  #35 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #35 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name',))  #35 (line in Coconut source)
class ByTagName(_coconut_union_Selector, _coconut.NamedTuple("ByTagName", [("name", 'str')]), _coconut.union_variant):  #36 (line in Coconut source)
    __slots__ = ()  #36 (line in Coconut source)
    _coconut_is_data = True  #36 (line in Coconut source)
    __match_args__ = ('name',)  #36 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #36 (line in Coconut source)
    def __eq__(self, other):  #36 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #36 (line in Coconut source)
    def __hash__(self):  #36 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #36 (line in Coconut source)
    if not TYPE_CHECKING:  #36 (line in Coconut source)
        name: str  #36 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #36 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #36 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #36 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #36 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #36 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name,) = _coconut.data_field_getters(1)  #36 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #36 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name',))  #36 (line in Coconut source)
class ByAttrExists(_coconut_union_Selector, _coconut.NamedTuple("ByAttrExists", [("name", 'str')]), _coconut.union_variant):  #37 (line in Coconut source)
    __slots__ = ()  #37 (line in Coconut source)
    _coconut_is_data = True  #37 (line in Coconut source)
    __match_args__ = ('name',)  #37 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #37 (line in Coconut source)
    def __eq__(self, other):  #37 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #37 (line in Coconut source)
    def __hash__(self):  #37 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #37 (line in Coconut source)
    if not TYPE_CHECKING:  #37 (line in Coconut source)
        name: str  #37 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #37 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #37 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #37 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #37 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #37 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name,) = _coconut.data_field_getters(1)  #37 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #37 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name',))  #37 (line in Coconut source)
class ByAttrEquals(_coconut_union_Selector, _coconut.NamedTuple("ByAttrEquals", [("name", 'str'), ("value", 'str')]), _coconut.union_variant):  #38 (line in Coconut source)
    __slots__ = ()  #38 (line in Coconut source)
    _coconut_is_data = True  #38 (line in Coconut source)
    __match_args__ = ('name', 'value')  #38 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #38 (line in Coconut source)
    def __eq__(self, other):  #38 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #38 (line in Coconut source)
    def __hash__(self):  #38 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #38 (line in Coconut source)
    if not TYPE_CHECKING:  #38 (line in Coconut source)
        name: str  #38 (line in Coconut source)
        value: str  #38 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #38 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #38 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #38 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #38 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #38 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, value,) = _coconut.data_field_getters(2)  #38 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #38 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'value'))  #38 (line in Coconut source)
class ByAttrContains(_coconut_union_Selector, _coconut.NamedTuple("ByAttrContains", [("name", 'str'), ("value", 'str')]), _coconut.union_variant):  #39 (line in Coconut source)
    __slots__ = ()  #39 (line in Coconut source)
    _coconut_is_data = True  #39 (line in Coconut source)
    __match_args__ = ('name', 'value')  #39 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #39 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #39 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #39 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #39 (line in Coconut source)
    def __eq__(self, other):  #39 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #39 (line in Coconut source)
    def __hash__(self):  #39 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #39 (line in Coconut source)
    if not TYPE_CHECKING:  #39 (line in Coconut source)
        name: str  #39 (line in Coconut source)
        value: str  #39 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #39 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #39 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #39 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #39 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #39 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, value,) = _coconut.data_field_getters(2)  #39 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #39 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'value'))  #39 (line in Coconut source)
class ByAttrStarts(_coconut_union_Selector, _coconut.NamedTuple("ByAttrStarts", [("name", 'str'), ("value", 'str')]), _coconut.union_variant):  #40 (line in Coconut source)
    __slots__ = ()  #40 (line in Coconut source)
    _coconut_is_data = True  #40 (line in Coconut source)
    __match_args__ = ('name', 'value')  #40 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #40 (line in Coconut source)
    def __eq__(self, other):  #40 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #40 (line in Coconut source)
    def __hash__(self):  #40 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #40 (line in Coconut source)
    if not TYPE_CHECKING:  #40 (line in Coconut source)
        name: str  #40 (line in Coconut source)
        value: str  #40 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #40 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #40 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #40 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #40 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #40 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, value,) = _coconut.data_field_getters(2)  #40 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #40 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'value'))  #40 (line in Coconut source)
class ByAttrEnds(_coconut_union_Selector, _coconut.NamedTuple("ByAttrEnds", [("name", 'str'), ("value", 'str')]), _coconut.union_variant):  #41 (line in Coconut source)
    __slots__ = ()  #41 (line in Coconut source)
    _coconut_is_data = True  #41 (line in Coconut source)
    __match_args__ = ('name', 'value')  #41 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #41 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #41 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #41 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #41 (line in Coconut source)
    def __eq__(self, other):  #41 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #41 (line in Coconut source)
    def __hash__(self):  #41 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #41 (line in Coconut source)
    if not TYPE_CHECKING:  #41 (line in Coconut source)
        name: str  #41 (line in Coconut source)
        value: str  #41 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #41 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #41 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #41 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #41 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #41 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, value,) = _coconut.data_field_getters(2)  #41 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #41 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'value'))  #41 (line in Coconut source)


if TYPE_CHECKING:  #27 (line in Coconut source)
    Selector: _coconut.typing.TypeAlias = ById | ByClass | ByTagName | ByAttrExists | ByAttrEquals | ByAttrContains | ByAttrStarts | ByAttrEnds  #27 (line in Coconut source)
else:  #27 (line in Coconut source)
    _coconut_union_Selector.__union_variants__ = (ById, ByClass, ByTagName, ByAttrExists, ByAttrEquals, ByAttrContains, ByAttrStarts, ByAttrEnds)  #27 (line in Coconut source)
    _coconut_union_Selector.__union__ = _coconut_union_Selector  #27 (line in Coconut source)
    Selector = _coconut_union_Selector  #27 (line in Coconut source)

@deriving(Ord, Read)  #44 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('SelectorGroup'))  #45 (line in Coconut source)
class _coconut_union_SelectorGroup(_coconut.union_base):  #45 (line in Coconut source)
    """
    data SelectorGroup = DirectChildren [Selector] | DeepChildren [Selector]
    -- what an element has to be, and whether it's right inside the one before
    """  #49 (line in Coconut source)
    __slots__ = ()  #45 (line in Coconut source)
    if TYPE_CHECKING:  #45 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[DirectChildren], _coconut.typing.Type[DeepChildren]], ...]]'  #45 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_SelectorGroup]]'  #45 (line in Coconut source)
    else:  #45 (line in Coconut source)
        _coconut_union_variants = ('DirectChildren', 'DeepChildren')  #45 (line in Coconut source)
class DirectChildren(_coconut_union_SelectorGroup, _coconut.NamedTuple("DirectChildren", [("selectors", '_coconut.typing.Sequence[Selector]')]), _coconut.union_variant):  #50 (line in Coconut source)
    __slots__ = ()  #50 (line in Coconut source)
    _coconut_is_data = True  #50 (line in Coconut source)
    __match_args__ = ('selectors',)  #50 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #50 (line in Coconut source)
    def __eq__(self, other):  #50 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #50 (line in Coconut source)
    def __hash__(self):  #50 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #50 (line in Coconut source)
    if not TYPE_CHECKING:  #50 (line in Coconut source)
        selectors: _coconut.typing.Sequence[Selector]  #50 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #50 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #50 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #50 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #50 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #50 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (selectors,) = _coconut.data_field_getters(1)  #50 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #50 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('selectors',))  #50 (line in Coconut source)
class DeepChildren(_coconut_union_SelectorGroup, _coconut.NamedTuple("DeepChildren", [("selectors", '_coconut.typing.Sequence[Selector]')]), _coconut.union_variant):  #51 (line in Coconut source)
    __slots__ = ()  #51 (line in Coconut source)
    _coconut_is_data = True  #51 (line in Coconut source)
    __match_args__ = ('selectors',)  #51 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #51 (line in Coconut source)
    def __eq__(self, other):  #51 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #51 (line in Coconut source)
    def __hash__(self):  #51 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #51 (line in Coconut source)
    if not TYPE_CHECKING:  #51 (line in Coconut source)
        selectors: _coconut.typing.Sequence[Selector]  #51 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #51 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #51 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #51 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #51 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #51 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (selectors,) = _coconut.data_field_getters(1)  #51 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #51 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('selectors',))  #51 (line in Coconut source)


if TYPE_CHECKING:  #45 (line in Coconut source)
    SelectorGroup: _coconut.typing.TypeAlias = DirectChildren | DeepChildren  #45 (line in Coconut source)
else:  #45 (line in Coconut source)
    _coconut_union_SelectorGroup.__union_variants__ = (DirectChildren, DeepChildren)  #45 (line in Coconut source)
    _coconut_union_SelectorGroup.__union__ = _coconut_union_SelectorGroup  #45 (line in Coconut source)
    SelectorGroup = _coconut_union_SelectorGroup  #45 (line in Coconut source)

@_coconut_tco  #54 (line in Coconut source)
def parseQuery(query: str) -> Either[str, _coconut.typing.Sequence[_coconut.typing.Sequence[SelectorGroup]]]:  #54 (line in Coconut source)
    """
    parseQuery :: Text -> Either String [[SelectorGroup]]
    -- such as "#main > p.note a[href^=http]", or several with commas between
    --  them. Anything else, such as :hover, is an error (Haskell ignores it,
    --  and everything after it).
    """  #60 (line in Coconut source)
    return _coconut_tail_call_of(parseOnly)((_coconut_op_U3c_U2a)(_query, endOfInput), query)  #61 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseQuery)  #54 (line in Coconut source)


_spaces = many_(char(" "))  #64 (line in Coconut source)

_ident: Parser[str] = ((_coconut_op_U3c_U2a_U3e)((_coconut_op_U3c_U2a_U3e)((_coconut_op_U3c_U24_U3e)(  #66 (line in Coconut source)
    curried(lambda minus, first, rest: minus + first + rest),  #67 (line in Coconut source)
    option("", string("-"))),  #68 (line in Coconut source)
    satisfy(lambda c: isAlpha(c) or c == "_")),  #69 (line in Coconut source)
    takeWhile(lambda c: isAlphaNum(c) or c in "_-")))  #70 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #66 (line in Coconut source)

_value: Parser[str] = choice([(_coconut_op_U3c_U2a)((_coconut_op_U2a_U3e)(  #73 (line in Coconut source)
    string('"'), takeWhile(_coconut_complex_partial(_coconut.operator.ne, {1: '"'}, 2, ()))), string('"')), (_coconut_op_U3c_U2a)((_coconut_op_U2a_U3e)(  #74 (line in Coconut source)
    string("'"), takeWhile(_coconut_complex_partial(_coconut.operator.ne, {1: "'"}, 2, ()))), string("'")),  #75 (line in Coconut source)
    takeWhile(_coconut_complex_partial(_coconut.operator.ne, {1: "]"}, 2, ()))])  #76 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #73 (line in Coconut source)


@_coconut_tco  #80 (line in Coconut source)
def _with_value(  #80 (line in Coconut source)
    operator_: str,  #81 (line in Coconut source)
    constructor: _coconut.typing.Callable[[str, str], Selector]  #82 (line in Coconut source)
    ) -> Parser[Selector]:  #83 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_op_U3c_U2a_U3e))((_coconut_op_U3c_U24_U3e)(curried(constructor), _ident), ((_coconut_op_U2a_U3e)(string(operator_), _value)))  #84 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_value)  #80 (line in Coconut source)


_selector: Parser[Selector] = choice([(_coconut_op_U3c_U24_U3e)(  #87 (line in Coconut source)
    ById, ((_coconut_op_U2a_U3e)(char("#"), _ident))), (_coconut_op_U3c_U24_U3e)(  #88 (line in Coconut source)
    ByClass, ((_coconut_op_U2a_U3e)(char("."), _ident))), (_coconut_op_U3c_U24_U3e)(  #89 (line in Coconut source)
    ByTagName, _ident), (_coconut_op_U3c_U2a)((_coconut_op_U2a_U3e)(  #90 (line in Coconut source)
    char("["), choice([  #91 (line in Coconut source)
        _with_value("=", ByAttrEquals),  #92 (line in Coconut source)
        _with_value("*=", ByAttrContains),  #93 (line in Coconut source)
        _with_value("^=", ByAttrStarts),  #94 (line in Coconut source)
        _with_value("$=", ByAttrEnds), (_coconut_op_U3c_U24_U3e)(  #95 (line in Coconut source)
        ByAttrExists, _ident)])),  #96 (line in Coconut source)
    char("]"))])  #97 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #87 (line in Coconut source)

_group: Parser[SelectorGroup] = (_coconut_op_U3c_U2a)(choice([(_coconut_op_U3c_U24_U3e)(  #100 (line in Coconut source)
    DirectChildren, ((_coconut_op_U2a_U3e)((_coconut_op_U2a_U3e)(string("> "), _spaces), many1(_selector)))), (_coconut_op_U3c_U24_U3e)(  #101 (line in Coconut source)
    DeepChildren, many1(_selector))]),  #102 (line in Coconut source)
    _spaces)  #103 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #100 (line in Coconut source)

_query: Parser[_coconut.typing.Sequence[_coconut.typing.Sequence[SelectorGroup]]] = ((_coconut_op_U2a_U3e)(  #105 (line in Coconut source)
    _spaces, sepBy(many_(_group), (_coconut_op_U2a_U3e)(char(","), _spaces))))  #106 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #105 (line in Coconut source)


__all__ = [  #110 (line in Coconut source)
    "SelectorGroup",  #111 (line in Coconut source)
    "DirectChildren",  #112 (line in Coconut source)
    "DeepChildren",  #113 (line in Coconut source)
    "Selector",  #114 (line in Coconut source)
    "ById",  #115 (line in Coconut source)
    "ByClass",  #116 (line in Coconut source)
    "ByTagName",  #117 (line in Coconut source)
    "ByAttrExists",  #118 (line in Coconut source)
    "ByAttrEquals",  #119 (line in Coconut source)
    "ByAttrContains",  #120 (line in Coconut source)
    "ByAttrStarts",  #121 (line in Coconut source)
    "ByAttrEnds",  #122 (line in Coconut source)
    "parseQuery"]  #123 (line in Coconut source)
