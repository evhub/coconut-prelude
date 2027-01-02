#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x1b9d8152

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../prelude-source/tests/test_hamlet.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

'''
Tests for Text.Hamlet (the shakespeare package's own, in Haskell).
'''

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-1])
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

if not TYPE_CHECKING and _coconut_sys.version_info < (3, 11):
    BaseExceptionGroup, ExceptionGroup = _coconut.BaseExceptionGroup, _coconut.ExceptionGroup


if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #5 (line in Coconut source)
from types import SimpleNamespace  #6 (line in Coconut source)
from urllib.parse import quote_plus  #7 (line in Coconut source)

import pytest  #9 (line in Coconut source)

from prelude.base.classes import mappend  #11 (line in Coconut source)
from prelude.base.io import unIO  #12 (line in Coconut source)
from prelude.base.operators import _coconut_op_U3e_U3e_U3e_U3d  #13 (line in Coconut source)
from prelude.base.types import Just  #14 (line in Coconut source)
from prelude.base.types import Left  #14 (line in Coconut source)
from prelude.base.types import Right  #14 (line in Coconut source)
from prelude.base.types import nothing  #14 (line in Coconut source)
from prelude.Text.Blaze.Html import Html  #15 (line in Coconut source)
from prelude.Text.Blaze.Html import preEscapedString  #15 (line in Coconut source)
from prelude.Text.Blaze.Html import string  #15 (line in Coconut source)
from prelude.Text.Blaze.Html.Renderer.Text import renderHtml  #16 (line in Coconut source)
from prelude.Text.Hamlet import HtmlUrl  #17 (line in Coconut source)
from prelude.Text.Hamlet import defaultHamletSettings  #17 (line in Coconut source)
from prelude.Text.Hamlet import hamlet  #17 (line in Coconut source)
from prelude.Text.Hamlet import hamletFile  #17 (line in Coconut source)
from prelude.Text.Hamlet import hamletFileReload  #17 (line in Coconut source)
from prelude.Text.Hamlet import ihamlet  #17 (line in Coconut source)
from prelude.Text.Hamlet import ihamletFile  #17 (line in Coconut source)
from prelude.Text.Hamlet import ihamletFileReload  #17 (line in Coconut source)
from prelude.Text.Hamlet import shamlet  #17 (line in Coconut source)
from prelude.Text.Hamlet import shamletFile  #17 (line in Coconut source)
from prelude.Text.Hamlet import toAttributes  #17 (line in Coconut source)
from prelude.Text.Hamlet import xhamlet  #17 (line in Coconut source)
from prelude.Text.Hamlet import xhamletFile  #17 (line in Coconut source)
from prelude.Text.Hamlet import xshamlet  #17 (line in Coconut source)
from prelude.Text.Hamlet.Parse import parseDoc  #33 (line in Coconut source)
import prelude.Text.Hamlet.RT as RT  #34 (line in Coconut source)
from prelude.Text.Hamlet.Runtime import parseHamletTemplate  #35 (line in Coconut source)
from prelude.Text.Hamlet.Runtime import readHamletTemplateFile  #35 (line in Coconut source)
from prelude.Text.Hamlet.Runtime import renderHamletTemplate  #35 (line in Coconut source)
from prelude.Text.Hamlet.Runtime import toHamletData  #35 (line in Coconut source)
from prelude.Text.Shakespeare.Base import DerefBranch  #41 (line in Coconut source)
from prelude.Text.Shakespeare.Base import DerefIdent  #41 (line in Coconut source)
from prelude.Text.Shakespeare.Base import DerefIntegral  #41 (line in Coconut source)
from prelude.Text.Shakespeare.Base import DerefString  #41 (line in Coconut source)
from prelude.Text.Shakespeare.Base import flattenDeref  #41 (line in Coconut source)
from prelude.Text.Shakespeare.Base import parseDeref  #41 (line in Coconut source)
from prelude.Text.Parsec import parse  #49 (line in Coconut source)
import prelude.Data.List as L  # NOQA (templates use it)  #50 (line in Coconut source)
from prelude.tests.helpers import raised  #51 (line in Coconut source)


class Home(_coconut.collections.namedtuple("Home", ())):  #54 (line in Coconut source)
    __slots__ = ()  #54 (line in Coconut source)
    _coconut_is_data = True  #54 (line in Coconut source)
    __match_args__ = ()  #54 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #54 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #54 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #54 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #54 (line in Coconut source)
    def __eq__(self, other):  #54 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #54 (line in Coconut source)
    def __hash__(self):  #54 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #54 (line in Coconut source)
    if not TYPE_CHECKING:  #54 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #54 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #54 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #54 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #54 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #54 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #54 (line in Coconut source)

class SubUrl(_coconut.collections.namedtuple("SubUrl", ())):  #55 (line in Coconut source)
    __slots__ = ()  #55 (line in Coconut source)
    _coconut_is_data = True  #55 (line in Coconut source)
    __match_args__ = ()  #55 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #55 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #55 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #55 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #55 (line in Coconut source)
    def __eq__(self, other):  #55 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #55 (line in Coconut source)
    def __hash__(self):  #55 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #55 (line in Coconut source)
    if not TYPE_CHECKING:  #55 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #55 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #55 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #55 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #55 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #55 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #55 (line in Coconut source)

class Sub(_coconut.NamedTuple("Sub", [("sub", 'SubUrl')])):  #56 (line in Coconut source)
    __slots__ = ()  #56 (line in Coconut source)
    _coconut_is_data = True  #56 (line in Coconut source)
    __match_args__ = ('sub',)  #56 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #56 (line in Coconut source)
    def __eq__(self, other):  #56 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #56 (line in Coconut source)
    def __hash__(self):  #56 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #56 (line in Coconut source)
    if not TYPE_CHECKING:  #56 (line in Coconut source)
        sub: SubUrl  #56 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #56 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #56 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #56 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #56 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #56 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (sub,) = _coconut.data_field_getters(1)  #56 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #56 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('sub',))  #56 (line in Coconut source)
class Pair(_coconut.NamedTuple("Pair", [("first", 'str'), ("second", 'int')])):  #57 (line in Coconut source)
    __slots__ = ()  #57 (line in Coconut source)
    _coconut_is_data = True  #57 (line in Coconut source)
    __match_args__ = ('first', 'second')  #57 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #57 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #57 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #57 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #57 (line in Coconut source)
    def __eq__(self, other):  #57 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #57 (line in Coconut source)
    def __hash__(self):  #57 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #57 (line in Coconut source)
    if not TYPE_CHECKING:  #57 (line in Coconut source)
        first: str  #57 (line in Coconut source)
        second: int  #57 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #57 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #57 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #57 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #57 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #57 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (first, second,) = _coconut.data_field_getters(2)  #57 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #57 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('first', 'second'))  #57 (line in Coconut source)
class ARecord(_coconut.NamedTuple("ARecord", [("field1", 'int'), ("field2", 'bool')])):  #58 (line in Coconut source)
    __slots__ = ()  #58 (line in Coconut source)
    _coconut_is_data = True  #58 (line in Coconut source)
    __match_args__ = ('field1', 'field2')  #58 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #58 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #58 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #58 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #58 (line in Coconut source)
    def __eq__(self, other):  #58 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #58 (line in Coconut source)
    def __hash__(self):  #58 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #58 (line in Coconut source)
    if not TYPE_CHECKING:  #58 (line in Coconut source)
        field1: int  #58 (line in Coconut source)
        field2: bool  #58 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #58 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #58 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #58 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #58 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #58 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (field1, field2,) = _coconut.data_field_getters(2)  #58 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #58 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('field1', 'field2'))  #58 (line in Coconut source)
class Hello(_coconut.collections.namedtuple("Hello", ())):  #59 (line in Coconut source)
    __slots__ = ()  #59 (line in Coconut source)
    _coconut_is_data = True  #59 (line in Coconut source)
    __match_args__ = ()  #59 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #59 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #59 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #59 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #59 (line in Coconut source)
    def __eq__(self, other):  #59 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #59 (line in Coconut source)
    def __hash__(self):  #59 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #59 (line in Coconut source)
    if not TYPE_CHECKING:  #59 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #59 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #59 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #59 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #59 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #59 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #59 (line in Coconut source)

class Goodbye(_coconut.collections.namedtuple("Goodbye", ())):  #60 (line in Coconut source)
    __slots__ = ()  #60 (line in Coconut source)
    _coconut_is_data = True  #60 (line in Coconut source)
    __match_args__ = ()  #60 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #60 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #60 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #60 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #60 (line in Coconut source)
    def __eq__(self, other):  #60 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #60 (line in Coconut source)
    def __hash__(self):  #60 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #60 (line in Coconut source)
    if not TYPE_CHECKING:  #60 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #60 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #60 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #60 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #60 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #60 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #60 (line in Coconut source)

class ExampleModal(_coconut.NamedTuple("ExampleModal", [("modalHeader", 'T.Any'), ("modalContent", 'T.Any')])):  #61 (line in Coconut source)
    __slots__ = ()  #61 (line in Coconut source)
    _coconut_is_data = True  #61 (line in Coconut source)
    __match_args__ = ('modalHeader', 'modalContent')  #61 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #61 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #61 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #61 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #61 (line in Coconut source)
    def __eq__(self, other):  #61 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #61 (line in Coconut source)
    def __hash__(self):  #61 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #61 (line in Coconut source)
    if not TYPE_CHECKING:  #61 (line in Coconut source)
        modalHeader: T.Any  #61 (line in Coconut source)
        modalContent: T.Any  #61 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #61 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #61 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #61 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #61 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #61 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (modalHeader, modalContent,) = _coconut.data_field_getters(2)  #61 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #61 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('modalHeader', 'modalContent'))  #61 (line in Coconut source)


def render(url: T.Any, query: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]) -> str:  #64 (line in Coconut source)
    _coconut_where_path_0 = "url" if url == Home() else "suburl"  #70 (line in Coconut source)


    return _coconut_where_path_0 + (  #65 (line in Coconut source)
        "?" + "&".join([f"{quote_plus(k)}={quote_plus(v)}" for k, v in query])  #66 (line in Coconut source)
        if query  #67 (line in Coconut source)
        else "")  #68 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(render)  #64 (line in Coconut source)


@_coconut_tco  #73 (line in Coconut source)
def translate(msg: T.Any) -> Html:  #73 (line in Coconut source)
    return _coconut_tail_call_of(preEscapedString)("Hola" if msg == Hello() else "Adios")  #74 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(translate)  #73 (line in Coconut source)


@_coconut_tco  #77 (line in Coconut source)
def shown(template: HtmlUrl[T.Any]) -> str:  #77 (line in Coconut source)
    return _coconut_tail_call_of(renderHtml)(template(render))  #77 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shown)  #77 (line in Coconut source)


class TheArg():  #80 (line in Coconut source)
    """What Haskell's tests call theArg."""  #81 (line in Coconut source)
    var = string("<var>")  #82 (line in Coconut source)
    url = Home()  #83 (line in Coconut source)
    embed = staticmethod(hamlet("embed"))  #84 (line in Coconut source)
    true = True  #85 (line in Coconut source)
    false = False  #86 (line in Coconut source)
    nothing = nothing  #87 (line in Coconut source)
    just = Just("just")  #88 (line in Coconut source)
    urlParams = (Home(), [("foo", "bar"), ("foo1", "bar1")])  #89 (line in Coconut source)

    @property  #91 (line in Coconut source)
    def getArg(self) -> T.Self:  #92 (line in Coconut source)
        return self  #92 (line in Coconut source)


    @property  #94 (line in Coconut source)
    def list(self) -> T.Any:  #95 (line in Coconut source)
        return [self, self, self]  #95 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #95 (line in Coconut source)

theArg = TheArg()  #98 (line in Coconut source)
HamletTestTypes = SimpleNamespace(ARecord=ARecord)  #99 (line in Coconut source)
_scope = globals()  #100 (line in Coconut source)


# Each has the expected result, the template, and the names that it uses:
CASES: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, str, T.Dict[str, T.Any]])] = [  #104 (line in Coconut source)
    ("", "", {}),  #105 (line in Coconut source)
    ("some static content", "some static content", {}), (  #106 (line in Coconut source)
        '<p class="foo"><div id="bar">baz</div></p>',  #108 (line in Coconut source)
        "\n$newline text\n<p .foo>\n  <#bar>baz\n", {}), (  #109 (line in Coconut source)
        '<p class="foo.bar"><div id="bar">baz</div></p>',  #113 (line in Coconut source)
        "\n$newline text\n<p class=foo.bar>\n  <#bar>baz\n", {}),  #114 (line in Coconut source)
    ("&lt;var&gt;", "#{var theArg}", {}),  #117 (line in Coconut source)
    ("&lt;var&gt;", "#{var (getArg (getArg (getArg theArg)))}", {}),  #118 (line in Coconut source)
    ("url", "@{url theArg}", {}),  #119 (line in Coconut source)
    ("url", "@{url (getArg (getArg (getArg theArg)))}", {}),  #120 (line in Coconut source)
    ("embed", "^{embed theArg}", {}),  #121 (line in Coconut source)
    ("embed", "^{embed (getArg (getArg (getArg theArg)))}", {}),  #122 (line in Coconut source)
    ("if", "\n$if true theArg\n    if\n", {}),  #123 (line in Coconut source)
    ("if", "\n$if true (getArg (getArg (getArg theArg)))\n    if\n", {}),  #124 (line in Coconut source)
    ("else", "\n$if false theArg\n    if\n$else\n    else\n", {}), (  #125 (line in Coconut source)
        "elseif",  #127 (line in Coconut source)
        "\n$if false theArg\n    if\n$elseif true theArg\n    elseif\n$else\n    else\n", {}), (  #128 (line in Coconut source)
        "elseif",  #132 (line in Coconut source)
        "\n$if false(getArg(getArg(getArg theArg)))\n    if\n"  #133 (line in Coconut source)
        + "$elseif true(getArg(getArg(getArg theArg)))\n    elseif\n$else\n    else\n", {}),  #134 (line in Coconut source)
    ("xxx", "\n$forall _x <- (theArg.list)\n    x\n", {}),  #137 (line in Coconut source)
    ("urlurlurl", "\n$forall x <-  (getArg(getArg theArg)).list\n    @{url x}\n", {}),  #138 (line in Coconut source)
    ("it's embedded", "\n$with n <- embed theArg\n    it's ^{n}ded\n", {}), (  #139 (line in Coconut source)
        "it's embedded",  #141 (line in Coconut source)
        "\n$with n <- embed theArg, m <- true theArg\n    $if m\n        it's ^{n}ded\n", {}),  #142 (line in Coconut source)
    ("it's  , something", "\n$with n <- \" , something\"\n    it's #{n}\n", {}), (  #145 (line in Coconut source)
        "it's  , something",  #147 (line in Coconut source)
        "\n$with n <- \" , something\", y <- n\n    it's #{y}\n", {}),  #148 (line in Coconut source)
    ("<script></script>\n", "<script>", {}),  #151 (line in Coconut source)
    ("<meta>\n", "<meta>", {}),  #152 (line in Coconut source)
    ("<input>\n", "<input>", {}),  #153 (line in Coconut source)
    ('<div class="foo bar"></div>\n', "<.foo.bar>", {}),  #154 (line in Coconut source)
    ("<meta 1 2 3>\n", "<meta 1 2 3>", {}),  #155 (line in Coconut source)
    ("", "\n$maybe _n <- nothing theArg\n    nothing\n", {"nothing": ((lambda _coconut_obj: _coconut_obj.nothing) if TYPE_CHECKING else _coconut.operator.attrgetter("nothing"))}), (  #156 (line in Coconut source)
        "nothing",  #158 (line in Coconut source)
        "\n$maybe _n <- theArg.nothing\n    something\n$nothing\n    nothing\n", {}),  #159 (line in Coconut source)
    ("it's just", "\n$maybe n <- just theArg\n    it's #{n}\n", {}),  #162 (line in Coconut source)
    ("url", "@{Home}", {}),  #163 (line in Coconut source)
    ("suburl", "@{Sub SubUrl}", {}), (  #164 (line in Coconut source)
        "<raw text>",  #166 (line in Coconut source)
        "#{preEscapedString text}",  #167 (line in Coconut source)
        {"text": "<raw text>"}),  #168 (line in Coconut source)
    ("url?foo=bar&amp;foo1=bar1", "@?{urlParams theArg}", {}), (  #170 (line in Coconut source)
        "#this is raw\n ",  #172 (line in Coconut source)
        "\n$newline never\n\\#this is raw\n\\\n\\ \n", {}),  #173 (line in Coconut source)
    ("$@^", "\\$@^", {}),  #176 (line in Coconut source)
    ("", "$if True", {}),  #177 (line in Coconut source)
    ("", "$maybe _x <- Nothing", {}),  #178 (line in Coconut source)
    ("", "$forall _x <- emptyList", {"emptyList": []}),  #179 (line in Coconut source)
    ("<select></select>\n", "<select :False:selected>", {}),  #180 (line in Coconut source)
    ("<select selected></select>\n", "<select :True:selected>", {}),  #181 (line in Coconut source)
    ('<meta var="foo:bar">\n', "<meta var=foo:bar>", {}),  #182 (line in Coconut source)
    ("<select selected></select>\n", "<select :true theArg:selected>", {}),  #183 (line in Coconut source)
    ("עִבְרִי", "עִבְרִי", {}), (  #184 (line in Coconut source)
        "url?foo=bar&amp;foo1=bar1",  #186 (line in Coconut source)
        "\n$maybe x <- Just urlParams\n    @?{x theArg}\n",  #187 (line in Coconut source)
        {"urlParams": ((lambda _coconut_obj: _coconut_obj.urlParams) if TYPE_CHECKING else _coconut.operator.attrgetter("urlParams"))}), (  #188 (line in Coconut source)
        "trailing space \ndollar sign #",  #191 (line in Coconut source)
        "\n$newline never\ntrailing space #\n\\\ndollar sign #\\\n", {}), (  #192 (line in Coconut source)
        '<span style="height:100%">foo</span>',  #196 (line in Coconut source)
        "\n$newline never\n<span style=height:100%>foo\n", {}), (  #197 (line in Coconut source)
        '<input type="submit" value="Submit response">',  #201 (line in Coconut source)
        '\n$newline never\n<input type=submit value="Submit response">\n', {}),  #202 (line in Coconut source)
    ('<div class="&lt;var&gt;"></div>\n', "<.#{var theArg}>", {}),  #205 (line in Coconut source)
    ('<div id="&lt;var&gt;"></div>\n', "<##{var theArg}>", {}),  #206 (line in Coconut source)
    ('<div f="&lt;var&gt;"></div>\n', "< f=#{var theArg}>", {}), (  #207 (line in Coconut source)
        "&lt;string&gt; <html>",  #209 (line in Coconut source)
        "#{str} #{html}",  #210 (line in Coconut source)
        {"str": "<string>", "html": preEscapedString("<html>")}), (  #211 (line in Coconut source)
        "<table><tbody><tr><td>1</td></tr><tr><td>2</td></tr></tbody></table>",  #214 (line in Coconut source)
        """
$newline never
<table>
  <tbody>
    $forall user <- users
        <tr>
         <td>#{user}
""",  #222 (line in Coconut source)
        {"users": ["1", "2"]}), (  #223 (line in Coconut source)
        '<select id="foo" name="foo"><option selected></option>'  #226 (line in Coconut source)
        + '<option value="true">Yes</option><option value="false">No</option></select>',  #227 (line in Coconut source)
        """
$newline never
<select #"#{name}" name=#{name}>
    <option :isBoolBlank val:selected>
    <option value=true :isBoolTrue val:selected>Yes
    <option value=false :isBoolFalse val:selected>No
""", {  #234 (line in Coconut source)
            "name": "foo",  #236 (line in Coconut source)
            "val": 5,  #237 (line in Coconut source)
            "isBoolBlank": lambda x: True,  #238 (line in Coconut source)
            "isBoolTrue": lambda x: False,  #239 (line in Coconut source)
            "isBoolFalse": lambda x: False}),  #240 (line in Coconut source)
    ("", "        ", {}),  #243 (line in Coconut source)
    ("eg: 5, $6, €7.01, £75", "#{foo}", {"foo": "eg: 5, $6, €7.01, £75"}),  #244 (line in Coconut source)
    ("xy", "#{(plus x) y}", {"plus": (_coconut.operator.add), "x": "x", "y": "y"}),  #245 (line in Coconut source)
    ("xxy", "#{plus (plus x x) y}", {"plus": (_coconut.operator.add), "x": "x", "y": "y"}), (  #246 (line in Coconut source)
        "123",  #248 (line in Coconut source)
        "\n$forall x <- (id id id id alist)\n    #{x}\n",  #249 (line in Coconut source)
        {"alist": ["1", "2", "3"], "id": ident}),  #250 (line in Coconut source)
    ("123", "#{show 123}", {}),  #252 (line in Coconut source)
    ("123.456", "#{show 123.456}", {}),  #253 (line in Coconut source)
    ("-123", "#{show -123}", {}),  #254 (line in Coconut source)
    ("-123.456", "#{show -123.456}", {}), (  #255 (line in Coconut source)
        "",  #257 (line in Coconut source)
        "\n$if   True   \n$elseif   False   \n$else   \n$maybe x <-   Nothing    \n"  #258 (line in Coconut source)
        + "$nothing  \n$forall   x     <-   empty       \n",  #259 (line in Coconut source)
        {"empty": []}),  #260 (line in Coconut source)
    ("foo", ' \n    $with (a,b) <- ("foo","bar")\n      #{a}\n   ', {}),  #262 (line in Coconut source)
    ("url", " \n    $with (a,b) <- (Home,Home)\n      @{a}\n   ", {}),  #263 (line in Coconut source)
    ("url", " \n    $with p <- (Home,[])\n      @?{p}\n   ", {}), (  #264 (line in Coconut source)
        "1 2 3 4 5 61 2 3 4 5 6",  #266 (line in Coconut source)
        """
    $with ((a,b),Just c, () ,True,d@[[e],[f,g]]) <- z
      $forall h <- d
        #{a} #{b} #{c} #{e} #{f} #{g}
    """,  #271 (line in Coconut source)
        {"z": ((1, 2), Just(3), (), True, [[4,], [5, 6]])}), (  #272 (line in Coconut source)
        "10",  #275 (line in Coconut source)
        "\n    $with ARecord { field1, field2 = True } <- z\n        #{field1}\n    ",  #276 (line in Coconut source)
        {"z": ARecord(10, True)}), (  #277 (line in Coconut source)
        "10 True",  #280 (line in Coconut source)
        "\n    $with ARecord {..} <- z\n        #{field1} #{field2}\n    ",  #281 (line in Coconut source)
        {"z": ARecord(10, True)}), (  #282 (line in Coconut source)
        "10",  #285 (line in Coconut source)
        "\n    $with ARecord {field2 = True, ..} <- z\n        #{field1}\n    ",  #286 (line in Coconut source)
        {"z": ARecord(10, True)}), (  #287 (line in Coconut source)
        "10\nTrue",  #290 (line in Coconut source)
        "\n    $case z\n      $of ARecord { field1, field2 = x }\n        #{field1}\n        #{x}\n    ",  #291 (line in Coconut source)
        {"z": ARecord(10, True)}),  #292 (line in Coconut source)
    ("", "$# this is a comment\n$# another comment\n$#a third one", {}),  #294 (line in Coconut source)
    ("<p>foo</p>\n", "\n<p>\n\n    foo\n\n\n", {}), (  #295 (line in Coconut source)
        '<p class="foo" height="100"><span id="bar" width="50">HELLO</span></p>',  #297 (line in Coconut source)
        '\n$newline never\n<p.foo height="100">\n    <span #bar width=50>HELLO\n', {}), (  #298 (line in Coconut source)
        "oof oof 3.14 -5",  #302 (line in Coconut source)
        "\n$newline never\n#{Data.List.reverse foo} #\n#{L.reverse foo} #\n#{show 3.14} #{show -5}",  #303 (line in Coconut source)
        {"foo": "foo"}),  #304 (line in Coconut source)
    ("#{@{^{", "#\\{@\\{^\\{", {}),  #306 (line in Coconut source)
    ("2", "#{ show $ fst $ snd val }", {"val": (1, (2, 3))}),  #307 (line in Coconut source)
    ("2", "#{ show $ fst $ snd $ val}", {"val": (1, (2, 3))}),  #308 (line in Coconut source)
    ("1", "#{ show $ const 1 2 }", {}),  #309 (line in Coconut source)
    ("///", "///", {}),  #310 (line in Coconut source)
    ("string", '#{"string"}', {}),  #311 (line in Coconut source)
    ("gnirts", '#{L.reverse $ id "string"}', {"id": ident}),  #312 (line in Coconut source)
    ("str&quot;ing", '#{"str\\"ing"}', {}),  #313 (line in Coconut source)
    ("str&lt;ing", '#{"str<ing"}', {}),  #314 (line in Coconut source)
    ("3", "#{show $ (+) 1 2}", {}),  #315 (line in Coconut source)
    ("6", "#{show $ sum $ (:) 1 ((:) 2 [3])}", {}),  #316 (line in Coconut source)
    ("5", "#{show $ (4 + 5) - (2 + 2)}", {}),  #317 (line in Coconut source)
    ("5", "#{show ((+) 1 1 + 3)}", {}), (  #318 (line in Coconut source)
        "<p>1</p><p>2 not ignored</p>",  #320 (line in Coconut source)
        "\n$newline never\n<p>1\n<!-- ignored comment -->\n<p>\n    2\n"  #321 (line in Coconut source)
        + "    <!-- ignored --> not ignored<!-- ignored -->\n", {}),  #322 (line in Coconut source)
    ("<!--# SSI -->", "<!--# SSI -->", {}), (  #325 (line in Coconut source)
        "justnothing",  #327 (line in Coconut source)
        """
$maybe user <- muser
    $maybe profile <- mprof
        First two are Just
        $maybe desc <- m3
            \\ and left us a description:
            <p>#{desc}
        $nothing
        and has left us no description.
    $nothing
        justnothing
$nothing
    <h1>No such Person exists.
   """,  #341 (line in Coconut source)
        {"muser": Just("User"), "mprof": nothing, "m3": nothing}), (  #342 (line in Coconut source)
        "5",  #345 (line in Coconut source)
        "\n            $maybe HamletTestTypes.ARecord x y <- Just $ ARecord 5 True\n                \\#{x}\n        ", {}), (  #346 (line in Coconut source)
        "5",  #350 (line in Coconut source)
        "\n            $maybe HamletTestTypes.ARecord {..} <- Just $ ARecord 5 True\n                \\#{field1}\n        ", {}),  #351 (line in Coconut source)
    ('<p class="current"></p>\n', "<p :False:.ignored :True:.current>", {}), (  #354 (line in Coconut source)
        '<p class="1 3 2 4"></p>\n',  #356 (line in Coconut source)
        "<p :True:.1 :True:class=2 :False:.a :False:class=b .3 class=4>", {}),  #357 (line in Coconut source)
    ('<p class="foo bar baz"></p>\n', "<p class=foo class=bar class=baz>", {}),  #360 (line in Coconut source)
    ("12345", "\n$forall x <- set\n  #{x}\n", {"set": {1, 2, 3, 4, 5}}), (  #361 (line in Coconut source)
        "<h1>url</h1>\n<p>EMBEDDED</p>\n",  #363 (line in Coconut source)
        "\n  <h1>@{Home}\n  ^{embed}\n  ",  #364 (line in Coconut source)
        {"embed": hamlet("<p>EMBEDDED")}), (  #365 (line in Coconut source)
        "<dl><dt>Michael</dt><dd>26</dd><dt>Miriam</dt><dd>25</dd></dl>",  #368 (line in Coconut source)
        "\n$newline never\n<dl>\n    $forall (name, age) <- people\n        <dt>#{name}\n        <dd>#{show age}\n",  #369 (line in Coconut source)
        {"people": [("Michael", 26), ("Miriam", 25)]}), (  #370 (line in Coconut source)
        "<ul><li>1</li><li>2</li><li>3</li></ul>",  #373 (line in Coconut source)
        "\n$newline never\n<ul>\n    $forall num <- [1, 2, 3]\n        <li>#{show num}\n", {}), (  #374 (line in Coconut source)
        "<ul><li>1</li><li>2</li><li>3</li></ul>",  #378 (line in Coconut source)
        """
$newline never
<ul>
    $case example
        $of (:) x xs
            <li>#{x}
            $forall y <- xs
                <li>#{y}
""",  #387 (line in Coconut source)
        {"example": [1, 2, 3]}), (  #388 (line in Coconut source)
        '<!DOCTYPE html>\n<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Strict//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-strict.dtd">\n',  #391 (line in Coconut source)
        "\n$newline never\n$doctype 5\n$doctype strict\n", {}), (  #392 (line in Coconut source)
        "<br><br><br><br>",  #396 (line in Coconut source)
        """
$newline never
$case nothing
    $of Just val
    $of Nothing
        <br>
$case justTrue
    $of Just val
        $if val
            <br>
    $of Nothing
$case (Just $ not False)
    $of Nothing
    $of Just val
        $if val
            <br>
$case Nothing
    $of Just val
    $of _
        <br>
""",  #417 (line in Coconut source)
        {"nothing": nothing, "justTrue": Just(True)}), (  #418 (line in Coconut source)
        "<br>\n<br>\n",  #421 (line in Coconut source)
        """
$newline always
$case url1
    $of Home
        <br>
    $of _
$case url2
    $of Sub sub
        $case sub
            $of SubUrl
                <br>
    $of Home
""",  #434 (line in Coconut source)
        {"url1": Home(), "url2": Sub(SubUrl())}), (  #435 (line in Coconut source)
        "<dl><dt>Michael</dt><dd>26</dd><dt>Miriam</dt><dd>25</dd></dl>",  #438 (line in Coconut source)
        "\n$newline text\n<dl>\n    $forall Pair name age <- people\n        <dt>#{name}\n        <dd>#{show age}\n",  #439 (line in Coconut source)
        {"people": [Pair("Michael", 26), Pair("Miriam", 25)]}), (  #440 (line in Coconut source)
        '<foo bar="baz" bin="bin">content</foo>\n',  #443 (line in Coconut source)
        "\n<foo bar=baz\n     bin=bin>content\n", {}), (  #444 (line in Coconut source)
        '<foo bar="baz" bin="&lt;&gt;&quot;&amp;">content</foo>\n',  #448 (line in Coconut source)
        "\n<foo *{attrs}>content\n",  #449 (line in Coconut source)
        {"attrs": [("bar", "baz"), ("bin", '<>"&')]}),  #450 (line in Coconut source)
    ('<foo bar="" baz bin=""></foo>\n', '<foo bar="" baz bin=>', {}), (  #452 (line in Coconut source)
        '<button data-bind="enable: someFunction() > 5">hello</button>\n',  #454 (line in Coconut source)
        '<button data-bind="enable: someFunction() > 5">hello', {}),  #455 (line in Coconut source)
    ("<!DOCTYPE html>\n", "<!DOCTYPE html>", {}), (  #458 (line in Coconut source)
        "<p>foo</p>\n<pre>bar\nbaz\nbin</pre>\n",  #460 (line in Coconut source)
        "\n$newline always\n<p>foo\n<pre>\n    bar\n    baz\n    bin\n", {}), (  #461 (line in Coconut source)
        "<p>foo</p><pre>barbazbin</pre>",  #465 (line in Coconut source)
        "\n$newline always\n<p>foo#\n<pre>#\n    bar#\n    baz#\n    bin#\n", {}), (  #466 (line in Coconut source)
        "<p>foo</p><pre>bar\nbaz\nbin</pre>",  #470 (line in Coconut source)
        "\n$newline never\n<p>foo\n<pre>\n    bar\n    \\\n    baz\n    \\\n    bin\n", {}), (  #471 (line in Coconut source)
        "<p>foo</p><pre>bar\nbaz\nbin</pre>",  #475 (line in Coconut source)
        "\n    $newline never\n    <p>foo\n    <pre>\n        bar\n        \\\n        baz\n        \\\n        bin\n", {}), (  #476 (line in Coconut source)
        "<p>Many</p>\n",  #480 (line in Coconut source)
        "\n$case num\n    $of 1\n        <p>1\n    $of 2\n        <p>2\n    $of _\n        <p>Many\n",  #481 (line in Coconut source)
        {"num": 3}),  #482 (line in Coconut source)
    ("<i>foo</i>\n", "<i :False:.not-present>foo", {}),  #484 (line in Coconut source)
    ("<i>foo</i>\n", "<i :False:.not-present :False:.also-not-here>foo", {}), (  #485 (line in Coconut source)
        '<i class="present">foo</i>\n',  #487 (line in Coconut source)
        "<i :False:.not-present :True:.present>foo", {}), (  #488 (line in Coconut source)
        "foo",  #492 (line in Coconut source)
        "\n                $if True && True\n                    foo\n                $else\n                    bar\n            ", {}), (  #493 (line in Coconut source)
        '<a href="[]">foo</a>\n<a href="[1,2]">bar</a>\n',  #497 (line in Coconut source)
        "\n                <a href=#{show []}>foo\n                <a href=#{show [1, 2]}>bar\n            ", {}), (  #498 (line in Coconut source)
        '<li ng-repeat="addr in msgForm.new.split(/\\\\s/)">{{addr}}</li>\n',  #502 (line in Coconut source)
        '<li ng-repeat="addr in msgForm.new.split(/\\\\s/)">{{addr}}', {}), (  #503 (line in Coconut source)
        "<div x-data=\"{\r\n  search: '',\r\n\r\n  get x() {\r\n    return i => 1\r\n  }\r\n}\"></div>",  #507 (line in Coconut source)
        "\r\n$newline never\r\n<div\r\n    x-data=\"{\r\n  search: '',\r\n\r\n  get x() {\r\n    return i => 1\r\n  }\r\n}\"\r\n>\r\n", {}),  #508 (line in Coconut source)
    ('<a id="logoutbutton" href="#"></a>\n', "<a #logoutbutton href=#>", {}),  #511 (line in Coconut source)
    ('<a id="logoutbutton" href="#"></a>\n', '<a #logoutbutton href="#">', {})]  #512 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #104 (line in Coconut source)


@pytest.mark.parametrize("i", range(len(CASES)))  #516 (line in Coconut source)
@_coconut_lazy_annotated  #517 (line in Coconut source)
def test_templates(i: int) -> None:  #517 (line in Coconut source)
    expected, template, names = CASES[i]  #518 (line in Coconut source)
    assert shown(hamlet(template, names, _scope)) == expected  #519 (line in Coconut source)



@_coconut_tco  #522 (line in Coconut source)
def container(clazz: str, x: HtmlUrl[T.Any]) -> HtmlUrl[T.Any]:  #522 (line in Coconut source)
    return _coconut_tail_call_of(hamlet)(  #523 (line in Coconut source)
        '\n$newline never\n<div class="container #{clazz}">\n    ^{x}\n',  #524 (line in Coconut source)
        clazz=clazz,  #525 (line in Coconut source)
        x=x)  #526 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(container)  #522 (line in Coconut source)


def test_component() -> None:  #530 (line in Coconut source)
    template = """
$newline never
$component container "alert"
  <p>Hello world
<p>outside
"""  #536 (line in Coconut source)
    assert shown(hamlet(template, container=container)) == (  #537 (line in Coconut source)
        '<div class="container alert"><p>Hello world</p></div><p>outside</p>')  #538 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_component)  #530 (line in Coconut source)


def _boxed(name: str) -> _coconut.typing.Callable[[HtmlUrl[T.Any]], HtmlUrl[T.Any]]:  #542 (line in Coconut source)
    return lambda content: hamlet(  #543 (line in Coconut source)
        '\n$newline never\n<div class="#{name}">\n    ^{content}\n',  #544 (line in Coconut source)
        name=name,  #545 (line in Coconut source)
        content=content)  #546 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_boxed)  #542 (line in Coconut source)


def test_component_with_a_binding() -> None:  #550 (line in Coconut source)
    @_coconut_tco  #551 (line in Coconut source)
    def modalWidget(body: T.Any) -> HtmlUrl[T.Any]:  #551 (line in Coconut source)
        return _coconut_tail_call_of(hamlet)(  #551 (line in Coconut source)
            '\n$newline never\n<div class="modal">\n    ^{body exampleModal}\n',  #552 (line in Coconut source)
            body=body,  #553 (line in Coconut source)
            exampleModal=ExampleModal(  #554 (line in Coconut source)
                _boxed("modal-header"), _boxed("modal-content")))  #555 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(modalWidget, None, lambda: {"T": lambda: T, "HtmlUrl": lambda: HtmlUrl})  #551 (line in Coconut source)


    template = """
$newline never
$component modal <- modalWidget
    $component modalHeader modal
      <h1>This is the title

    $component modalContent modal
      <p>This is the content
<p>outside
"""  #568 (line in Coconut source)
    assert shown(hamlet(template, modalWidget=modalWidget)) == (  #569 (line in Coconut source)
        '<div class="modal"><div class="modal-header"><h1>This is the title</h1></div>'  #570 (line in Coconut source)
        + '<div class="modal-content"><p>This is the content</p></div></div><p>outside</p>')  #571 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_component_with_a_binding)  #550 (line in Coconut source)


def test_xhtml() -> None:  #575 (line in Coconut source)
    assert shown(xhamlet("<meta>")) == "<meta/>\n"  #576 (line in Coconut source)
    assert renderHtml(shamlet("<br>")) == "<br>\n"  #577 (line in Coconut source)
    assert renderHtml(xshamlet("<br>")) == "<br/>\n"  #578 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_xhtml)  #575 (line in Coconut source)


def test_messages() -> None:  #581 (line in Coconut source)
    template = ihamlet(  #582 (line in Coconut source)
        "\n  <h1>_{Goodbye}\n  ^{embed}\n  @{Home}",  #583 (line in Coconut source)
        _scope,  #584 (line in Coconut source)
        embed=ihamlet("<p>EMBEDDED"))  #585 (line in Coconut source)
    assert renderHtml(template(translate, render)) == (  #587 (line in Coconut source)
        "<h1>Adios</h1>\n<p>EMBEDDED</p>\n\nurl")  #588 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_messages)  #581 (line in Coconut source)


def test_files(tmp_path: T.Any) -> None:  #592 (line in Coconut source)
    path = tmp_path / "a.hamlet"  #593 (line in Coconut source)
    path.write_bytes(b"#{foo}\n<br>\n")  #594 (line in Coconut source)
    assert shown(hamletFile(str(path), foo="foo")) == "foo\n<br>\n"  #595 (line in Coconut source)
    assert shown(xhamletFile(str(path), foo="foo")) == "foo\n<br/>\n"  #596 (line in Coconut source)
    assert renderHtml(shamletFile(str(path), foo="foo")) == "foo\n<br>\n"  #597 (line in Coconut source)
    reloading = hamletFileReload(str(path), foo="foo")  #598 (line in Coconut source)
    assert shown(reloading) == "foo\n<br>\n"  #599 (line in Coconut source)
    path.write_bytes(b"$forall _ <- [1, 2]\n  #{foo}\n")  #600 (line in Coconut source)
    assert shown(reloading) == "foofoo"  #601 (line in Coconut source)
    path.write_bytes(b"<h1>_{Hello}\n")  #602 (line in Coconut source)
    assert (  #603 (line in Coconut source)
        renderHtml(ihamletFile(str(path), _scope)(translate, render))  #604 (line in Coconut source)
        == "<h1>Hola</h1>\n")  #605 (line in Coconut source)
    assert renderHtml(ihamletFileReload(str(path), _scope)(translate, render)) == (  #607 (line in Coconut source)
        "<h1>Hola</h1>\n")  #608 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_files)  #592 (line in Coconut source)


WRONG: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])] = [  #612 (line in Coconut source)
    ("<p>\n  Text\n</p>\n", "A tag name may not contain a slash"),  #613 (line in Coconut source)
    ("$fi x", "Received a command I did not understand"),  #614 (line in Coconut source)
    ("$else", "Unexpected else"),  #615 (line in Coconut source)
    ("$of 2", "did you forget a $case?"),  #616 (line in Coconut source)
    ("$case 1\n  <p>", "Inside a $case there may only be $of"),  #617 (line in Coconut source)
    ("\t<p>", "Tabs are not allowed"),  #618 (line in Coconut source)
    ("$doctype 9", "Unknown doctype name: 9"),  #619 (line in Coconut source)
    ("#{x", "unexpected end of input")]  #620 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #612 (line in Coconut source)


@pytest.mark.parametrize("i", range(len(WRONG)))  #624 (line in Coconut source)
@_coconut_lazy_annotated  #625 (line in Coconut source)
def test_what_doesnt_parse(i: int) -> None:  #625 (line in Coconut source)
    template, message = WRONG[i]  #626 (line in Coconut source)
    _coconut_case_match_to_0 = parseDoc(defaultHamletSettings, template)  #627 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #628 (line in Coconut source)
    if TYPE_CHECKING:  #628 (line in Coconut source)
        _coconut_match_set_name_err = _coconut.unmatched  #628 (line in Coconut source)
        err = _coconut.unmatched  #628 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #628 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Left, 'Left', 1)  # type: _coconut_matched_fields  #628 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #628 (line in Coconut source)
            _coconut_match_set_name_err = _coconut_match_temp_0[0]  #628 (line in Coconut source)
            _coconut_case_match_check_0 = True  #628 (line in Coconut source)
    if _coconut_case_match_check_0:  #628 (line in Coconut source)
        err = _coconut_match_set_name_err  #628 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #628 (line in Coconut source)
        assert message in err, TYPE_CHECKING or _coconut_assert_msg('message in err', 'message', message, 'err', err)  #629 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #630 (line in Coconut source)
        assert False  #631 (line in Coconut source)
    assert message in str(raised(lambda: hamlet(template)))  #632 (line in Coconut source)



def test_mistakes() -> None:  #635 (line in Coconut source)
    assert "not in scope: oops" in str(raised(lambda: shamlet("#{oops}")))  #636 (line in Coconut source)
    assert "not in scope: oops" in str(raised(lambda: shamlet("#{oops 1}")))  #637 (line in Coconut source)
    assert "no URL renderer" in str(raised(lambda: shamlet("@{1}")))  #638 (line in Coconut source)
    assert "no message renderer" in str(raised(lambda: shown(hamlet("_{1}"))))  #639 (line in Coconut source)
    assert "Non-exhaustive patterns" in str(raised(lambda: shamlet("$case 1\n  $of 2")))  #640 (line in Coconut source)
    assert "Non-exhaustive patterns" in str(  #641 (line in Coconut source)
        raised(lambda: shamlet("$with Just x <- Nothing\n  a")))  #642 (line in Coconut source)
    assert "should have 2 arguments" in str(  #644 (line in Coconut source)
        raised(lambda: shamlet("$with Pair x <- p\n  a", _scope, p=Pair("a", 1))))  #645 (line in Coconut source)
    assert "$maybe needs a Maybe" in str(raised(lambda: shamlet("$maybe x <- 1\n  a")))  #647 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_mistakes)  #635 (line in Coconut source)


def test_expressions() -> None:  #650 (line in Coconut source)
    assert parse(parseDeref, "", 'f x "y" $ 3').x == DerefBranch(  #651 (line in Coconut source)
        DerefBranch(DerefBranch(DerefIdent("f"), DerefIdent("x")), DerefString("y")),  #652 (line in Coconut source)
        DerefIntegral(3))  #653 (line in Coconut source)
    assert parse(parseDeref, "", "c b a").__fmap__(flattenDeref) == Right(nothing)  #655 (line in Coconut source)
    assert parse(parseDeref, "", "c (b a)").__fmap__(flattenDeref) == Right(  #656 (line in Coconut source)
        Just(["a", "b", "c"]))  #657 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_expressions)  #650 (line in Coconut source)


def test_attributes() -> None:  #661 (line in Coconut source)
    assert toAttributes(("a", "b")) == [("a", "b"),]  #662 (line in Coconut source)
    assert toAttributes({"a": "b"}) == [("a", "b"),]  #663 (line in Coconut source)
    assert renderHtml(shamlet("<a *{x} *{y}>", x=("a", "b"), y=[])) == '<a a="b"></a>\n'  #664 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_attributes)  #661 (line in Coconut source)


def test_currying() -> None:  #667 (line in Coconut source)
    names = {"add": lambda x, y: x + y, "twice": lambda f: lambda x: f(f(x))}  #668 (line in Coconut source)
    assert renderHtml(shamlet("#{twice (add 1) 5}", names)) == "7"  #669 (line in Coconut source)
    assert (  #670 (line in Coconut source)
        renderHtml(  #671 (line in Coconut source)
            shamlet(  #672 (line in Coconut source)
                "#{fold' add 0 [1, 2, 3]}", names, fold_=lambda f, x, xs: reduce(f, xs, x)))  #673 (line in Coconut source)
        == "6")  #676 (line in Coconut source)
    assert renderHtml(shamlet("#{p.second} #{second p}", p=Pair("a", 1))) == "1 1"  #678 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_currying)  #667 (line in Coconut source)


def test_joining() -> None:  #681 (line in Coconut source)
    both = (mappend)(hamlet("a")(render), hamlet("<b>")(render))  #682 (line in Coconut source)
    assert renderHtml(both) == "a<b></b>\n"  #683 (line in Coconut source)


# Text.Hamlet.RT and Runtime:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_joining)  #681 (line in Coconut source)


@_coconut_tco  #689 (line in Coconut source)
def _run(template: str, names: T.Dict[str, T.Any]) -> str:  #689 (line in Coconut source)
    return _coconut_tail_call_of(renderHtml)(  #690 (line in Coconut source)
        unIO((_coconut_op_U3e_U3e_U3e_U3d)(  #691 (line in Coconut source)
            parseHamletTemplate(defaultHamletSettings, template),  #692 (line in Coconut source)
                (lambda t: renderHamletTemplate(  #693 (line in Coconut source)
                    t, {k: toHamletData(v) for k, v in names.items()})))))  #694 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run)  #689 (line in Coconut source)


def test_runtime(tmp_path: T.Any) -> None:  #701 (line in Coconut source)
    template = """
$newline never
<p>Hello, #{name}
$if hungry
    <p>Hungry
$else
    <p>Full
<ul>
    $forall food <- foods
        <li .food>#{food}
$maybe n <- nick
    <i>#{n}
$nothing
    none
^{footer}
"""  #717 (line in Coconut source)
    names = {  #718 (line in Coconut source)
        "name": "<Ann>",  #719 (line in Coconut source)
        "hungry": True,  #720 (line in Coconut source)
        "foods": ["Apples", "Bread"],  #721 (line in Coconut source)
        "nick": Just("An"),  #722 (line in Coconut source)
        "footer": preEscapedString("<hr>")}  #723 (line in Coconut source)
    expected = (  #725 (line in Coconut source)
        '<p>Hello, &lt;Ann&gt;</p><p>Hungry</p><ul><li class="food">Apples</li>'  #726 (line in Coconut source)
        + '<li class="food">Bread</li></ul><i>An</i><hr>')  #727 (line in Coconut source)
    assert _run(template, names) == expected  #729 (line in Coconut source)
    assert "<p>Full</p>" in _run(template, names | {"hungry": False})  #730 (line in Coconut source)
    assert "none<hr>" in _run(template, names | {"nick": nothing})  #731 (line in Coconut source)
    path = tmp_path / "a.hamlet"  #732 (line in Coconut source)
    path.write_text("<b>#{x}", encoding="utf-8")  #733 (line in Coconut source)
    read = unIO(readHamletTemplateFile(defaultHamletSettings, str(path)))  #734 (line in Coconut source)
    assert renderHtml(unIO(renderHamletTemplate(read, {"x": toHamletData("1")}))) == (  #735 (line in Coconut source)
        "<b>1</b>\n")  #736 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_runtime)  #701 (line in Coconut source)


def test_runtime_mistakes() -> None:  #740 (line in Coconut source)
    assert str(raised(lambda: _run("#{x}", {}))) == "x: not found"  #741 (line in Coconut source)
    assert "expected HDHtml" in str(raised(lambda: _run("#{x}", {"x": True})))  #742 (line in Coconut source)
    assert (isinstance)(raised(lambda: _run("$else", {})), RT.HamletParseException)  #743 (line in Coconut source)
    assert (isinstance)(raised(lambda: _run("#{x 1}", {})), RT.HamletUnsupportedDocException)  #744 (line in Coconut source)
    assert "DocWith" in str(raised(lambda: _run("$with x <- y\n  a", {})))  #745 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_runtime_mistakes)  #740 (line in Coconut source)


def test_runtime_with_urls() -> None:  #748 (line in Coconut source)
    template = RT.parseHamletRT(  #749 (line in Coconut source)
        defaultHamletSettings,  #750 (line in Coconut source)
        "$forall p <- people\n  #{p.name} @{p.url} @?{p.more}#{p}^{end}")  #751 (line in Coconut source)
    html = (_coconut_op_U3e_U3e_U3e_U3d)(template,  #753 (line in Coconut source)
        (lambda t: RT.renderHamletRT(  #754 (line in Coconut source)
            t, [(  #755 (line in Coconut source)
                    ["people",],  #758 (line in Coconut source)
                    RT.HDList([[  #759 (line in Coconut source)
                                ([], RT.HDHtml(string("!"))),  #762 (line in Coconut source)
                                (["name",], RT.HDHtml(string("Ann"))),  #763 (line in Coconut source)
                                (["url",], RT.HDUrl(Home())),  #764 (line in Coconut source)
                                (["more",], RT.HDUrlParams(Home(), [("a", "b"),]))],])),  #765 (line in Coconut source)
                (["end",], RT.HDTemplate(RT.HamletRT([RT.SDRaw("."),])))],  #770 (line in Coconut source)
            render)))  #772 (line in Coconut source)
    assert renderHtml(unIO(html)) == "Ann url url?a=b!."  #775 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_runtime_with_urls)  #748 (line in Coconut source)
