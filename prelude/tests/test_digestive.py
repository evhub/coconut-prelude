#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x9ba1a5aa

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../prelude-source/tests/test_digestive.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests of Text.Digestive, most of them from the digestive-functors package's own."""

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
if TYPE_CHECKING:
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
else:
    from __coconut__ import *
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



if TYPE_CHECKING:  #3 (line in Coconut source)
    import typing as T  #3 (line in Coconut source)
else:  #3 (line in Coconut source)
    try:  #3 (line in Coconut source)
        T = _coconut.typing  #3 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #3 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #3 (line in Coconut source)

from prelude import Just  #5 (line in Coconut source)
from prelude import Maybe  #5 (line in Coconut source)
from prelude import Unit  #5 (line in Coconut source)
from prelude import bind  #5 (line in Coconut source)
from prelude import fmap  #5 (line in Coconut source)
from prelude import liftA2  #5 (line in Coconut source)
from prelude import maybe  #5 (line in Coconut source)
from prelude import nothing  #5 (line in Coconut source)
from prelude import pure  #5 (line in Coconut source)
from prelude import seqM  #5 (line in Coconut source)
from prelude import show  #5 (line in Coconut source)
from prelude import unIO  #5 (line in Coconut source)
from prelude.base.do_notation import do  #8 (line in Coconut source)
from prelude.base.operators import _coconut_op_U3e_U3d_U3e  #9 (line in Coconut source)
from prelude.Control.Monad.Reader import asks  #10 (line in Coconut source)
from prelude.Control.Monad.Reader import runReader  #10 (line in Coconut source)
from prelude.Data.Functor.Identity import runIdentity  #11 (line in Coconut source)
from prelude.Data.Time.Calendar import fromGregorian  #12 (line in Coconut source)
from prelude.Data.Time.Clock import UTCTime  #13 (line in Coconut source)
from prelude.Data.Time.Clock import secondsToDiffTime  #14 (line in Coconut source)
from prelude.Data.Time.LocalTime import LocalTime  #15 (line in Coconut source)
from prelude.Data.Time.LocalTime import TimeOfDay  #15 (line in Coconut source)
from prelude.Data.Time.LocalTime import hoursToTimeZone  #15 (line in Coconut source)
from prelude.Lucid import multiple_  #16 (line in Coconut source)
from prelude.Lucid import renderText  #16 (line in Coconut source)
from prelude.Lucid import strong_  #16 (line in Coconut source)
from prelude.Test.Hspec.Core.Formatters import silent  #17 (line in Coconut source)
from prelude.Test.Hspec.Core.Runner import defaultConfig  #18 (line in Coconut source)
from prelude.Test.Hspec.Core.Runner import runSpec  #18 (line in Coconut source)
from prelude.Test.Hspec.Wai import shouldRespondWith  #19 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Text.Digestive")  # NOQA (all of it is tested)  #20 (line in Coconut source)
from prelude.Text.Digestive import *  # NOQA (all of it is tested)  #20 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (all of it is tested)  #20 (line in Coconut source)
from prelude.Text.Digestive import _coconut_op_U7e_U3e  #21 (line in Coconut source)
from prelude.Text.Digestive.Form.Encoding import MultiPart  #22 (line in Coconut source)
from prelude.Text.Digestive.Form.Encoding import UrlEncoded  #22 (line in Coconut source)
from prelude.Text.Digestive.Lucid.Html5 import childErrorList  #23 (line in Coconut source)
from prelude.Text.Digestive.Lucid.Html5 import errorList  #23 (line in Coconut source)
from prelude.Text.Digestive.Lucid.Html5 import form  #23 (line in Coconut source)
from prelude.Text.Digestive.Lucid.Html5 import inputCheckbox  #23 (line in Coconut source)
from prelude.Text.Digestive.Lucid.Html5 import inputFile  #23 (line in Coconut source)
from prelude.Text.Digestive.Lucid.Html5 import inputHidden  #23 (line in Coconut source)
from prelude.Text.Digestive.Lucid.Html5 import inputPassword  #23 (line in Coconut source)
from prelude.Text.Digestive.Lucid.Html5 import inputRadio  #23 (line in Coconut source)
from prelude.Text.Digestive.Lucid.Html5 import inputSelect  #23 (line in Coconut source)
from prelude.Text.Digestive.Lucid.Html5 import inputSelectGroup  #23 (line in Coconut source)
from prelude.Text.Digestive.Lucid.Html5 import inputSelectWith  #23 (line in Coconut source)
from prelude.Text.Digestive.Lucid.Html5 import inputSubmit  #23 (line in Coconut source)
from prelude.Text.Digestive.Lucid.Html5 import inputText  #23 (line in Coconut source)
from prelude.Text.Digestive.Lucid.Html5 import inputTextArea  #23 (line in Coconut source)
from prelude.Text.Digestive.Lucid.Html5 import inputWithType  #23 (line in Coconut source)
from prelude.Text.Digestive.Lucid.Html5 import label  #23 (line in Coconut source)
from prelude.Text.Digestive.Scotty import runForm  #41 (line in Coconut source)
from prelude.Text.Read import readMaybe  #42 (line in Coconut source)
from prelude.tests.helpers import raised  #43 (line in Coconut source)
import prelude.Test.Hspec as H  #44 (line in Coconut source)
import prelude.Test.Hspec.Wai as W  #45 (line in Coconut source)
import prelude.Web.Scotty as S  #46 (line in Coconut source)


class _coconut_union_Type(_coconut.union_base):  #49 (line in Coconut source)
    __slots__ = ()  #49 (line in Coconut source)
    if TYPE_CHECKING:  #49 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Water], _coconut.typing.Type[Fire], _coconut.typing.Type[Leaf], _coconut.typing.Type[Rock]], ...]]'  #49 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Type]]'  #49 (line in Coconut source)
    else:  #49 (line in Coconut source)
        _coconut_union_variants = ('Water', 'Fire', 'Leaf', 'Rock')  #49 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Type = _coconut.class_named(_coconut_py_str('Type'))(_coconut_union_Type)  #49 (line in Coconut source)
class Water(_coconut_union_Type, _coconut.collections.namedtuple("Water", ()), _coconut.union_variant):  #50 (line in Coconut source)
    __slots__ = ()  #50 (line in Coconut source)
    _coconut_is_data = True  #50 (line in Coconut source)
    __match_args__ = ()  #50 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #50 (line in Coconut source)
    def __eq__(self, other):  #50 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #50 (line in Coconut source)
    def __hash__(self):  #50 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #50 (line in Coconut source)
    if not TYPE_CHECKING:  #50 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #50 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #50 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #50 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #50 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #50 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #50 (line in Coconut source)

class Fire(_coconut_union_Type, _coconut.collections.namedtuple("Fire", ()), _coconut.union_variant):  #51 (line in Coconut source)
    __slots__ = ()  #51 (line in Coconut source)
    _coconut_is_data = True  #51 (line in Coconut source)
    __match_args__ = ()  #51 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #51 (line in Coconut source)
    def __eq__(self, other):  #51 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #51 (line in Coconut source)
    def __hash__(self):  #51 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #51 (line in Coconut source)
    if not TYPE_CHECKING:  #51 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #51 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #51 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #51 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #51 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #51 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #51 (line in Coconut source)

class Leaf(_coconut_union_Type, _coconut.collections.namedtuple("Leaf", ()), _coconut.union_variant):  #52 (line in Coconut source)
    __slots__ = ()  #52 (line in Coconut source)
    _coconut_is_data = True  #52 (line in Coconut source)
    __match_args__ = ()  #52 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #52 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #52 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #52 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #52 (line in Coconut source)
    def __eq__(self, other):  #52 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #52 (line in Coconut source)
    def __hash__(self):  #52 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #52 (line in Coconut source)
    if not TYPE_CHECKING:  #52 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #52 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #52 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #52 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #52 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #52 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #52 (line in Coconut source)

class Rock(_coconut_union_Type, _coconut.collections.namedtuple("Rock", ()), _coconut.union_variant):  #53 (line in Coconut source)
    __slots__ = ()  #53 (line in Coconut source)
    _coconut_is_data = True  #53 (line in Coconut source)
    __match_args__ = ()  #53 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #53 (line in Coconut source)
    def __eq__(self, other):  #53 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #53 (line in Coconut source)
    def __hash__(self):  #53 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #53 (line in Coconut source)
    if not TYPE_CHECKING:  #53 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #53 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #53 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #53 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #53 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #53 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #53 (line in Coconut source)



if TYPE_CHECKING:  #49 (line in Coconut source)
    Type: _coconut.typing.TypeAlias = Water | Fire | Leaf | Rock  #49 (line in Coconut source)
else:  #49 (line in Coconut source)
    _coconut_union_Type.__union_variants__ = (Water, Fire, Leaf, Rock)  #49 (line in Coconut source)
    _coconut_union_Type.__union__ = _coconut_union_Type  #49 (line in Coconut source)
    Type = _coconut_union_Type  #49 (line in Coconut source)

class Pokemon(_coconut.NamedTuple("Pokemon", [("name", 'str'), ("level", 'Maybe[int]'), ("type", 'Type'), ("weakness", 'T.List[Type]'), ("rare", 'bool')])):  #56 (line in Coconut source)
    __slots__ = ()  #56 (line in Coconut source)
    _coconut_is_data = True  #56 (line in Coconut source)
    __match_args__ = ('name', 'level', 'type', 'weakness', 'rare')  #56 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #56 (line in Coconut source)
    def __eq__(self, other):  #56 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #56 (line in Coconut source)
    def __hash__(self):  #56 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #56 (line in Coconut source)
    if not TYPE_CHECKING:  #56 (line in Coconut source)
        name: str  #56 (line in Coconut source)
        level: Maybe[int]  #56 (line in Coconut source)
        type: Type  #56 (line in Coconut source)
        weakness: T.List[Type]  #56 (line in Coconut source)
        rare: bool  #56 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #56 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #56 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #56 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #56 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #56 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, level, type, weakness, rare,) = _coconut.data_field_getters(5)  #56 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #56 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'level', 'type', 'weakness', 'rare'))  #56 (line in Coconut source)


class Caught(_coconut.NamedTuple("Caught", [("pokemon", 'Pokemon'), ("ball", 'str')])):  #65 (line in Coconut source)
    __slots__ = ()  #65 (line in Coconut source)
    _coconut_is_data = True  #65 (line in Coconut source)
    __match_args__ = ('pokemon', 'ball')  #65 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #65 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #65 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #65 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #65 (line in Coconut source)
    def __eq__(self, other):  #65 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #65 (line in Coconut source)
    def __hash__(self):  #65 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #65 (line in Coconut source)
    if not TYPE_CHECKING:  #65 (line in Coconut source)
        pokemon: Pokemon  #65 (line in Coconut source)
        ball: str  #65 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #65 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #65 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #65 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #65 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #65 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (pokemon, ball,) = _coconut.data_field_getters(2)  #65 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #65 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('pokemon', 'ball'))  #65 (line in Coconut source)

class Product(_coconut.NamedTuple("Product", [("id", 'str'), ("name", 'str')])):  #67 (line in Coconut source)
    __slots__ = ()  #67 (line in Coconut source)
    _coconut_is_data = True  #67 (line in Coconut source)
    __match_args__ = ('id', 'name')  #67 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #67 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #67 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #67 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #67 (line in Coconut source)
    def __eq__(self, other):  #67 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #67 (line in Coconut source)
    def __hash__(self):  #67 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #67 (line in Coconut source)
    if not TYPE_CHECKING:  #67 (line in Coconut source)
        id: str  #67 (line in Coconut source)
        name: str  #67 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #67 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #67 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #67 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #67 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #67 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (id, name,) = _coconut.data_field_getters(2)  #67 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #67 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('id', 'name'))  #67 (line in Coconut source)

class Order(_coconut.NamedTuple("Order", [("product", 'Product'), ("quantity", 'int')])):  #69 (line in Coconut source)
    __slots__ = ()  #69 (line in Coconut source)
    _coconut_is_data = True  #69 (line in Coconut source)
    __match_args__ = ('product', 'quantity')  #69 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #69 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #69 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #69 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #69 (line in Coconut source)
    def __eq__(self, other):  #69 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #69 (line in Coconut source)
    def __hash__(self):  #69 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #69 (line in Coconut source)
    if not TYPE_CHECKING:  #69 (line in Coconut source)
        product: Product  #69 (line in Coconut source)
        quantity: int  #69 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #69 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #69 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #69 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #69 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #69 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (product, quantity,) = _coconut.data_field_getters(2)  #69 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #69 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('product', 'quantity'))  #69 (line in Coconut source)


TYPES = [(Water(), "Water"), (Fire(), "Fire"), (Leaf(), "Leaf"), (Rock(), "Rock")]  #72 (line in Coconut source)


@_coconut_tco  #75 (line in Coconut source)
def is_pokemon(name: str) -> Result[str, str]:  #75 (line in Coconut source)
    if name in ("dog", "cat"):  #76 (line in Coconut source)
        return _coconut_tail_call_of(Error)(f"{name} is not a pokemon!")  #76 (line in Coconut source)
    return _coconut_tail_call_of(Success)(name)  #76 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(is_pokemon)  #75 (line in Coconut source)


levelForm: Form[str, Maybe[int]] = (  #79 (line in Coconut source)
    (checkM)("This pokemon will not obey you!", lambda n: (  #82 (line in Coconut source)
        asks(lambda top: maybe(True, _coconut_complex_partial((_coconut.operator.le), {1: top}, 2, ()), n))),  #83 (line in Coconut source)
    (check)("Level should be at least 1", lambda n: maybe(True, (_coconut_complex_partial(_coconut.operator.gt, {1: 1}, 2, ())), n),  #81 (line in Coconut source)
    optionalStringRead(int, "Cannot parse level"))))  #80 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #79 (line in Coconut source)

pokemonForm: Form[str, Pokemon] = record(  #87 (line in Coconut source)
    Pokemon,  #88 (line in Coconut source)
    name=validate(is_pokemon, text()),  #89 (line in Coconut source)
    level=levelForm,  #90 (line in Coconut source)
    type=choice(TYPES),  #91 (line in Coconut source)
    weakness=choiceMultiple(TYPES),  #92 (line in Coconut source)
    rare=bool_())  #93 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #87 (line in Coconut source)

catchForm: Form[str, Caught] = check(  #96 (line in Coconut source)
    "You need a better ball",  #97 (line in Coconut source)
    lambda x: not x.pokemon.rare or x.ball in ("Ultra", "Master"),  #98 (line in Coconut source)
    record(  #99 (line in Coconut source)
        Caught,  #100 (line in Coconut source)
        pokemon=pokemonForm,  #101 (line in Coconut source)
        ball=choice([(b, b) for b in ("Poke", "Great", "Ultra", "Master")])))  #102 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #96 (line in Coconut source)

SECTOR9 = Product("s9_ao", "Sector 9 Agent Orange")  #106 (line in Coconut source)
EARTHWING = Product("ew_br", "Earthwing Belly Racer")  #107 (line in Coconut source)
COMET = Product("cm_gs", "Comet Grease Shark")  #108 (line in Coconut source)


@_coconut_tco  #111 (line in Coconut source)
def productForm(default: Maybe[Product]) -> Form[str, Product]:  #111 (line in Coconut source)
    return _coconut_tail_call_of(monadic)(  #112 (line in Coconut source)
        asks(  #113 (line in Coconut source)
            lambda products: choiceWith(  #114 (line in Coconut source)
                [(p.id, (p, p.name)) for p in T.cast(T.List[Product], products)], default)))  #115 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(productForm)  #111 (line in Coconut source)


@_coconut_tco  #121 (line in Coconut source)
def orderForm(default: Maybe[Order]) -> Form[str, Order]:  #121 (line in Coconut source)
    return _coconut_tail_call_of(record)(  #121 (line in Coconut source)
        Order,  #122 (line in Coconut source)
        product=productForm(fmap(((lambda _coconut_obj: _coconut_obj.product) if TYPE_CHECKING else _coconut.operator.attrgetter("product")), default)),  #123 (line in Coconut source)
        quantity=stringRead(int, "Can't parse", fmap(((lambda _coconut_obj: _coconut_obj.quantity) if TYPE_CHECKING else _coconut.operator.attrgetter("quantity")), default)))  #124 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(orderForm)  #121 (line in Coconut source)


@_coconut_tco  #128 (line in Coconut source)
def ordersForm(default: Maybe[(_coconut.typing.Tuple[str, T.List[Order]])]) -> Form[str, (_coconut.typing.Tuple[str, T.List[Order]])]:  #128 (line in Coconut source)
    return _coconut_tail_call_of(liftA2)((_coconut_comma_op),  #129 (line in Coconut source)
        disable((_coconut_op_U7e_U3e)("name", text(fmap(_coconut.operator.itemgetter((0)), default)))),  #131 (line in Coconut source)
        ((_coconut_op_U7e_U3e)("orders", listOf(orderForm, fmap(_coconut.operator.itemgetter((1)), default)))).__fmap__(ident))  #132 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ordersForm)  #128 (line in Coconut source)


def env(sent: _coconut.typing.Sequence[T.Any]) -> T.Any:  #136 (line in Coconut source)
    """What's sent for a form."""  #137 (line in Coconut source)
    return lambda _: pure(lambda path: pure([  #138 (line in Coconut source)
        TextInput(x) if (isinstance)(x, str) else x  #139 (line in Coconut source)
        for k, x in sent if k == fromPath(path)]))  #140 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(env)  #136 (line in Coconut source)


@_coconut_tco  #144 (line in Coconut source)
def training(m: T.Any) -> T.Any:  #144 (line in Coconut source)
    return _coconut_tail_call_of(runReader)(m, 20)  #144 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(training)  #144 (line in Coconut source)


@_coconut_tco  #146 (line in Coconut source)
def shopping(m: T.Any) -> T.Any:  #146 (line in Coconut source)
    return _coconut_tail_call_of(runReader)(m, [SECTOR9, EARTHWING, COMET])  #146 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(shopping)  #146 (line in Coconut source)


@_coconut_tco  #148 (line in Coconut source)
def plainly(m: T.Any) -> T.Any:  #148 (line in Coconut source)
    return _coconut_tail_call_of(runIdentity)(m)  #148 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(plainly)  #148 (line in Coconut source)


@_coconut_tco  #151 (line in Coconut source)
def posting(run: _coconut.typing.Callable[[T.Any], T.Any], a_form: Form, *sent: T.Any) -> T.Any:  #151 (line in Coconut source)
    return _coconut_tail_call_of(run)(postForm("f", a_form, env(sent)))  #152 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(posting)  #151 (line in Coconut source)


def selection(choices: T.Any) -> T.Any:  #155 (line in Coconut source)
    return [(name, shown) for name, shown, chosen in choices if chosen][0]  #156 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(selection)  #155 (line in Coconut source)


CHARMANDER = Pokemon("charmander", Just(5), Fire(), [Water(), Rock()], False)  #159 (line in Coconut source)


def test_post() -> None:  #162 (line in Coconut source)
    sent = [("f.name", "charmander"), ("f.level", "5"), ("f.type", "type.1"),  #163 (line in Coconut source)
            ("f.weakness", "0"), ("f.weakness", "weakness.3")]  #164 (line in Coconut source)
    assert posting(training, pokemonForm, *sent)[1] == Just(CHARMANDER)  #165 (line in Coconut source)
    assert posting(  #166 (line in Coconut source)
        training, pokemonForm, *[(k, x) for k, x in sent if k != "f.level"]  #167 (line in Coconut source)
        )[1] == Just(CHARMANDER._replace(level=nothing))  #168 (line in Coconut source)
    assert posting(training, pokemonForm, *sent, ("f.rare", "on"))[1] == Just(  #169 (line in Coconut source)
        CHARMANDER._replace(rare=True))  #170 (line in Coconut source)
    nested = [("f.pokemon" + k[1:], x) for k, x in sent]  #172 (line in Coconut source)
    assert posting(training, catchForm, *nested, ("f.ball", "ball.2"))[1] == Just(  #173 (line in Coconut source)
        Caught(CHARMANDER, "Ultra"))  #174 (line in Coconut source)
    view, caught = posting(training, catchForm, *nested, ("f.pokemon.rare", "on"))  #176 (line in Coconut source)
    assert (caught, errors("", view)) == (nothing, ["You need a better ball",])  #177 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_post)  #162 (line in Coconut source)


def test_errors() -> None:  #180 (line in Coconut source)
    @_coconut_tco  #181 (line in Coconut source)
    def errors_of(*sent: T.Any) -> T.Any:  #181 (line in Coconut source)
        return _coconut_tail_call_of(childErrors)(  #181 (line in Coconut source)
            "", posting(training, pokemonForm, *sent)[0])  #182 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(errors_of, None, lambda: {"T": lambda: T})  #181 (line in Coconut source)


    assert errors_of(("f.name", "x"), ("f.level", "9000")) == [  #185 (line in Coconut source)
        "This pokemon will not obey you!",]  #186 (line in Coconut source)
    assert errors_of(("f.name", "dog")) == ["dog is not a pokemon!",]  #188 (line in Coconut source)
    assert errors_of(("f.name", "dog"), ("f.level", "0")) == [  #189 (line in Coconut source)
        "dog is not a pokemon!", "Level should be at least 1"]  #190 (line in Coconut source)
    view = posting(  #192 (line in Coconut source)
        training, catchForm, ("f.pokemon.level", "hah."), ("f.pokemon.type", "type.2")  #193 (line in Coconut source)
        )[0]  #194 (line in Coconut source)
    inside = subView("pokemon", view)  #195 (line in Coconut source)
    assert errors("level", inside) == childErrors("", inside) == ["Cannot parse level",]  #196 (line in Coconut source)
    assert errors("", inside) == []  #197 (line in Coconut source)
    assert selection(fieldInputChoice("type", inside)) == ("2", "Leaf")  #198 (line in Coconut source)
    assert fieldInputText("level", inside) == "hah."  #199 (line in Coconut source)
    assert (errors)("pokemon.level", fmap(str.upper, view)) == ["CANNOT PARSE LEVEL",]  #200 (line in Coconut source)
    assert (selection)((fieldInputChoice)("pokemon.type", fmap(str.upper, view))) == (  #201 (line in Coconut source)
        "2",  #202 (line in Coconut source)
        "LEAF")  #203 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_errors)  #180 (line in Coconut source)


def test_validation() -> None:  #207 (line in Coconut source)
    integer = lambda s: maybe(Error(["not an integer",]), Success, readMaybe(s, int))  #208 (line in Coconut source)
    even = lambda n: Success(n) if n % 2 == 0 else Error("odd")  #209 (line in Coconut source)
    above = lambda least, n: Success(n) if n > least else Error("too small")  #210 (line in Coconut source)
    both = (_coconut_op_U7e_U3e)("n", validate((_coconut_op_U3e_U3d_U3e)(integer, _coconut_partial(conditions, [even, _coconut_partial(above, 10)])), text()))  #211 (line in Coconut source)
    assert [  #212 (line in Coconut source)
        childErrors("", posting(plainly, both, ("f.n", s))[0])  #213 (line in Coconut source)
        for s in ("x", "9", "11", "12")  #214 (line in Coconut source)
        ] == [[["not an integer",],], [["odd", "too small"],], [["odd",],], []]  #215 (line in Coconut source)
    optional = (_coconut_op_U7e_U3e)("n", validateOptional(integer, optionalString()))  #216 (line in Coconut source)
    assert [posting(plainly, optional, ("f.n", s))[1] for s in ("", "8", "x")] == [  #217 (line in Coconut source)
        Just(nothing), Just(Just(8)), nothing]  #218 (line in Coconut source)
    assert posting(plainly, (_coconut_op_U7e_U3e)("n", stringRead(float, "no")), ("f.n", "4.323"))[1] == Just(  #220 (line in Coconut source)
        4.323)  #221 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_validation)  #207 (line in Coconut source)


def test_views() -> None:  #225 (line in Coconut source)
    view = training(getForm("f", catchForm))  #226 (line in Coconut source)
    assert [v.viewContext for v in subViews(view)] == [("pokemon",), ("ball",)]  #227 (line in Coconut source)
    assert len(subViews(subView("pokemon", view))) == 5  #228 (line in Coconut source)
    assert absoluteRef("level", subView("pokemon", view)) == "f.pokemon.level"  #229 (line in Coconut source)
    pokemon = training(getForm("f", pokemonForm))  #230 (line in Coconut source)
    assert [  #231 (line in Coconut source)
        (isinstance)(raised(lambda: use(ref, pokemon)), Exception)  #232 (line in Coconut source)
        for use, ref in [(fieldInputText, "type"), (fieldInputChoice, "rare"),  #233 (line in Coconut source)
                         (fieldInputBool, "name"), (fieldInputFile, "name"), (fieldInputText, "nope")]  #234 (line in Coconut source)
        ] == [True,] * 5  #235 (line in Coconut source)
    missing = subView("nope", view)  #236 (line in Coconut source)
    assert errors("", missing) == []  #237 (line in Coconut source)
    assert raised(lambda: subViews(missing)) is not None  #238 (line in Coconut source)
    assert ("pokemon", "name") in debugViewPaths(view)  #239 (line in Coconut source)
    assert "Get" in show(view)  #240 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_views)  #225 (line in Coconut source)


def test_monadic_forms() -> None:  #243 (line in Coconut source)
    assert posting(  #244 (line in Coconut source)
        shopping, orderForm(nothing), ("f.product", "cm_gs"), ("f.quantity", "2")  #245 (line in Coconut source)
        )[1] == Just(Order(COMET, 2))  #246 (line in Coconut source)
    view = shopping(getForm("f", orderForm(Just(Order(EARTHWING, 10)))))  #247 (line in Coconut source)
    assert selection(fieldInputChoice("product", view)) == (  #248 (line in Coconut source)
        "ew_br",  #249 (line in Coconut source)
        "Earthwing Belly Racer")  #250 (line in Coconut source)
    assert fieldInputText("quantity", view) == "10"  #252 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_monadic_forms)  #243 (line in Coconut source)


def test_lists() -> None:  #255 (line in Coconut source)
    view, orders = posting(  #256 (line in Coconut source)
        shopping,  #257 (line in Coconut source)
        ordersForm(nothing),  #258 (line in Coconut source)
        ("f.name", "Jasper"),  #259 (line in Coconut source)
        ("f.orders.indices", "0,10,x"),  #260 (line in Coconut source)
        ("f.orders.0.product", "cm_gs"),  #261 (line in Coconut source)
        ("f.orders.0.quantity", "2"),  #262 (line in Coconut source)
        ("f.orders.10.product", "f.orders.10.product.s9_ao"),  #263 (line in Coconut source)
        ("f.orders.10.quantity", "1"))  #264 (line in Coconut source)
    assert orders == Just(("Jasper", [Order(COMET, 2), Order(SECTOR9, 1)]))  #266 (line in Coconut source)
    items = listSubViews("orders", view)  #267 (line in Coconut source)
    assert [fieldInputText("quantity", v) for v in items] == ["2", "1"]  #268 (line in Coconut source)
    assert absoluteRef("quantity", items[1]) == "f.orders.10.quantity"  #269 (line in Coconut source)

    default = shopping(  #271 (line in Coconut source)
        getForm("f", ordersForm(Just(("Jasper", [Order(COMET, 2), Order(SECTOR9, 3)])))))  #272 (line in Coconut source)
    assert [  #274 (line in Coconut source)
        selection(fieldInputChoice("product", v))[0]  #275 (line in Coconut source)
        for v in listSubViews("orders", default)  #276 (line in Coconut source)
        ] == ["cm_gs", "s9_ao"]  #277 (line in Coconut source)
    assert fieldInputText("quantity", makeListSubView("orders", 7, default)) == ""  #278 (line in Coconut source)
    assert (viewDisabled("name", default), viewDisabled("orders", default)) == (  #279 (line in Coconut source)
        True,  #280 (line in Coconut source)
        False)  #281 (line in Coconut source)
    assert viewDisabled("a", plainly(getForm("f", (_coconut_op_U7e_U3e)("a", disable(text())))))  #283 (line in Coconut source)

    wrong = posting(  #285 (line in Coconut source)
        shopping,  #286 (line in Coconut source)
        ordersForm(nothing),  #287 (line in Coconut source)
        ("f.orders.indices", "0,1"),  #288 (line in Coconut source)
        ("f.orders.1.quantity", "x")  #289 (line in Coconut source)
        )[0]  #290 (line in Coconut source)
    assert wrong.viewErrors == [  #291 (line in Coconut source)
        (("orders", "0", "quantity"), "Can't parse"),  #292 (line in Coconut source)
        (("orders", "1", "quantity"), "Can't parse")]  #293 (line in Coconut source)
    assert posting(  #295 (line in Coconut source)
        shopping, ordersForm(nothing), ("f.name", "J"), ("f.orders.indices", "")  #296 (line in Coconut source)
        )[1] == Just(("J", []))  #297 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_lists)  #255 (line in Coconut source)


def test_choices() -> None:  #300 (line in Coconut source)
    groups = [("warm", [("r", "Red"), ("o", "Orange")]), ("cold", [("b", "Blue"),])]  #301 (line in Coconut source)
    grouped = (_coconut_op_U7e_U3e)("c", groupedChoice(groups, Just("b")))  #302 (line in Coconut source)
    view = plainly(getForm("f", grouped))  #303 (line in Coconut source)
    assert fieldInputChoiceGroup("c", view) == [  #304 (line in Coconut source)
        ("warm", [("0", "Red", False), ("1", "Orange", False)]),  #305 (line in Coconut source)
        ("cold", [("2", "Blue", True),])]  #306 (line in Coconut source)
    assert [posting(plainly, grouped, ("f.c", s))[1] for s in ("f.c.1", "2", "9")] == [  #308 (line in Coconut source)
        Just("o"), Just("b"), Just("b")]  #309 (line in Coconut source)
    several = (_coconut_op_U7e_U3e)("c", groupedChoiceMultiple(groups, Just(["o", "b", "x"])))  #311 (line in Coconut source)
    assert [chosen for _, _, chosen in fieldInputChoice("c", plainly(getForm("f", several)))] == [  #312 (line in Coconut source)
        False, True, True]  #313 (line in Coconut source)
    assert posting(plainly, several)[1] == Just([])  #315 (line in Coconut source)
    assert posting(plainly, several, ("f.c", "2"), ("f.c", "0"))[1] == Just(["b", "r"])  #316 (line in Coconut source)
    assert raised(lambda: choice([])) is not None  #317 (line in Coconut source)
    # names with dots, and one that another ends with
    dotted = (_coconut_op_U7e_U3e)("c", choiceWith([("b", (1, "")), ("a.b", (2, "")), ("c", (3, ""))]))  #319 (line in Coconut source)
    assert [posting(plainly, dotted, ("f.c", s))[1] for s in ("f.c.b", "f.c.a.b", "a.b", "c")] == [  #320 (line in Coconut source)
        Just(1), Just(2), Just(2), Just(3)]  #321 (line in Coconut source)
    by_position = [choice_, choiceMultiple_, groupedChoice_, groupedChoiceMultiple_]  #323 (line in Coconut source)
    assert [  #324 (line in Coconut source)
        posting(plainly, (_coconut_op_U7e_U3e)("c", f(xs, Just(i))), ("f.c", "1"))[1]  #325 (line in Coconut source)
        for f, xs, i in zip(  #326 (line in Coconut source)
            by_position, [groups[0][1],] * 2 + [groups,] * 2, [1, [1,], 1, [1,]])  #327 (line in Coconut source)
        ] == [Just("o"), Just(["o",]), Just("o"), Just(["o",])]  #329 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_choices)  #300 (line in Coconut source)


def test_files() -> None:  #332 (line in Coconut source)
    upload = record(lambda name, photo: (name, photo), name=text(), photo=file)  #333 (line in Coconut source)
    view, found = posting(  #334 (line in Coconut source)
        plainly, upload, ("f.name", "a"), ("f.photo", FileInput("a.png")))  #335 (line in Coconut source)
    assert found == Just(("a", Just("a.png")))  #337 (line in Coconut source)
    assert fieldInputFile("photo", view) == ["a.png",]  #338 (line in Coconut source)
    assert viewEncType(view) == MultiPart()  #339 (line in Coconut source)
    assert (  #340 (line in Coconut source)
        viewEncType(plainly(getForm("f", (_coconut_op_U7e_U3e)("xs", listOf(lambda _: fileMultiple)))))  #341 (line in Coconut source)
        == MultiPart())  #342 (line in Coconut source)
    assert viewEncType(training(getForm("f", catchForm))) == UrlEncoded()  #344 (line in Coconut source)
    assert (  #345 (line in Coconut source)
        posting(  #346 (line in Coconut source)
            plainly, (_coconut_op_U7e_U3e)(  #347 (line in Coconut source)
            "xs", fileMultiple),  #348 (line in Coconut source)
            ("f.xs", FileInput("a")),  #349 (line in Coconut source)
            ("f.xs", FileInput("b"))  #350 (line in Coconut source)
        )[1]  #351 (line in Coconut source)
        == Just(["a", "b"]))  #352 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_files)  #332 (line in Coconut source)


def test_times() -> None:  #356 (line in Coconut source)
    day, tod = fromGregorian(2026, 12, 31), TimeOfDay(23, 5, 0)  #357 (line in Coconut source)
    local = localTimeFormlet("%F", "%H:%M")  #358 (line in Coconut source)
    sent = [("f.date", "2026-12-31"), ("f.time", "23:05")]  #359 (line in Coconut source)
    assert posting(plainly, local, *sent)[1] == Just(LocalTime(day, tod))  #360 (line in Coconut source)
    assert childErrors("", posting(plainly, local, ("f.date", "2026-12-32"), ("f.time", "1"))[0]) == [  #361 (line in Coconut source)
        "invalid date", "invalid time"]  #362 (line in Coconut source)
    assert childErrors("", posting(plainly, (_coconut_op_U7e_U3e)("d", dateFormlet("%F")), ("f.d", "1" * 50))[0]) == [  #364 (line in Coconut source)
        "Not a valid date/time string",]  #365 (line in Coconut source)
    zoned = _coconut_partial(utcTimeFormlet, "%F", "%H:%M", hoursToTimeZone(2))  #367 (line in Coconut source)
    at = posting(plainly, zoned(), *sent)[1]  #368 (line in Coconut source)
    assert at == Just(UTCTime(day, secondsToDiffTime(21 * 3600 + 300)))  #369 (line in Coconut source)
    view = plainly(getForm("f", zoned(at)))  #370 (line in Coconut source)
    assert [fieldInputText(ref, view) for ref in ("date", "time")] == [  #371 (line in Coconut source)
        "2026-12-31",  #372 (line in Coconut source)
        "23:05"]  #373 (line in Coconut source)
    optional = optionalUtcTimeFormlet("%F", "%H:%M", hoursToTimeZone(2))  #375 (line in Coconut source)
    assert [  #376 (line in Coconut source)
        posting(plainly, optional, *xs)[1] for xs in (sent, sent[:1], [("f.date", "x"),])  #377 (line in Coconut source)
        ] == [Just(at), Just(nothing), nothing]  #378 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_times)  #356 (line in Coconut source)


def test_refs() -> None:  #381 (line in Coconut source)
    assert makeRef("a.b é") == "df-612e6220c3a9"  #382 (line in Coconut source)
    assert list(_coconut_iter_getitem(makeRefs, _coconut.slice(None, 3))) == ["0", "1", "2"]  #383 (line in Coconut source)
    assert (toPath("a..b."), fromPath(("a", "b"))) == (("a", "b"), "a.b")  #384 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_refs)  #381 (line in Coconut source)


def test_result() -> None:  #387 (line in Coconut source)
    assert Success((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))).__ap__(Success(1)) == Success(2)  #388 (line in Coconut source)
    assert Error("a").__ap__(Error("b")) == Error("ab")  #389 (line in Coconut source)
    assert resultMapError(len, Error("abc")) == Error(3)  #390 (line in Coconut source)
    assert (bind)(Success(1), (lambda x: Success(x + 1))) == Success(2)  #391 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_result)  #387 (line in Coconut source)


class Signup(_coconut.NamedTuple("Signup", [("name", 'str'), ("bio", 'str'), ("color", 'str'), ("terms", 'bool'), ("secret", 'str')])):  #394 (line in Coconut source)
    __slots__ = ()  #394 (line in Coconut source)
    _coconut_is_data = True  #394 (line in Coconut source)
    __match_args__ = ('name', 'bio', 'color', 'terms', 'secret')  #394 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #394 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #394 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #394 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #394 (line in Coconut source)
    def __eq__(self, other):  #394 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #394 (line in Coconut source)
    def __hash__(self):  #394 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #394 (line in Coconut source)
    if not TYPE_CHECKING:  #394 (line in Coconut source)
        name: str  #394 (line in Coconut source)
        bio: str  #394 (line in Coconut source)
        color: str  #394 (line in Coconut source)
        terms: bool  #394 (line in Coconut source)
        secret: str  #394 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #394 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #394 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #394 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #394 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #394 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, bio, color, terms, secret,) = _coconut.data_field_getters(5)  #394 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #394 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'bio', 'color', 'terms', 'secret'))  #394 (line in Coconut source)

signupForm: Form[T.Any, Signup] = record(  #396 (line in Coconut source)
    Signup,  #397 (line in Coconut source)
    name=(check)(strong_("Who?"), bool, text()),  #398 (line in Coconut source)
    bio=text(Just("<script>")),  #399 (line in Coconut source)
    color=choice([("r", "Red & hot"), ("b", "Blue")], Just("b")),  #400 (line in Coconut source)
    terms=bool_(Just(True)),  #401 (line in Coconut source)
    secret=text(Just("s")))  #402 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #396 (line in Coconut source)


def test_lucid() -> None:  #406 (line in Coconut source)
    view = plainly(getForm("f", signupForm))  #407 (line in Coconut source)
    rendered = lambda html: renderText(html)  #408 (line in Coconut source)
    assert rendered(form(view, "/go", inputText("name", view))) == (  #409 (line in Coconut source)
        '<form method="POST" enctype="application/x-www-form-urlencoded" action="/go">'  #410 (line in Coconut source)
        + '<input type="text" id="f.name" name="f.name" value></form>')  #411 (line in Coconut source)
    assert rendered(inputTextArea(Just(2), nothing, "bio", view)) == (  #413 (line in Coconut source)
        '<textarea id="f.bio" name="f.bio" rows="2">&lt;script&gt;</textarea>')  #414 (line in Coconut source)
    assert rendered(inputSelect("color", view)) == (  #416 (line in Coconut source)
        '<select id="f.color" name="f.color"><option value="f.color.0">Red &amp; hot</option>'  #417 (line in Coconut source)
        + '<option value="f.color.1" selected="selected">Blue</option></select>')  #418 (line in Coconut source)
    assert rendered(inputRadio(True, "color", view)).endswith(  #420 (line in Coconut source)
        '<input type="radio" value="f.color.1" id="f.color.1" name="f.color" checked>'  #421 (line in Coconut source)
        + '<label for="f.color.1">Blue</label><br>')  #422 (line in Coconut source)
    assert rendered(inputCheckbox("terms", view)) == (  #424 (line in Coconut source)
        '<input type="checkbox" id="f.terms" name="f.terms" checked>')  #425 (line in Coconut source)
    assert [rendered(f("secret", view)) for f in (inputPassword, inputHidden, inputFile)] == [  #427 (line in Coconut source)
        '<input type="password" id="f.secret" name="f.secret" value="s">',  #428 (line in Coconut source)
        '<input type="hidden" id="f.secret" name="f.secret" value="s">',  #429 (line in Coconut source)
        '<input type="file" id="f.secret" name="f.secret">']  #430 (line in Coconut source)
    assert rendered(inputWithType("email", [multiple_(""),], "name", view)) == (  #432 (line in Coconut source)
        '<input type="email" id="f.name" name="f.name" value multiple>')  #433 (line in Coconut source)
    assert rendered(inputSubmit("Go")) == '<input type="submit" value="Go">'  #435 (line in Coconut source)
    assert rendered(label("name", view, "Name")) == '<label for="f.name">Name</label>'  #436 (line in Coconut source)
    assert rendered(errorList("name", view)) == ""  #437 (line in Coconut source)
    sent = posting(plainly, signupForm, ("f.name", ""))[0]  #438 (line in Coconut source)
    listed = (  #439 (line in Coconut source)
        '<ul class="digestive-functors-error-list"><li class="digestive-functors-error">'  #440 (line in Coconut source)
        + "<strong>Who?</strong></li></ul>")  #441 (line in Coconut source)
    assert (  #443 (line in Coconut source)
        rendered(errorList("name", sent)) == rendered(childErrorList("", sent)) == listed)  #444 (line in Coconut source)
    groups = plainly(getForm("f", (_coconut_op_U7e_U3e)("c", groupedChoice([("warm", [("r", "Red"),]),]))))  #446 (line in Coconut source)
    assert rendered(inputSelectGroup("c", groups)) == (  #447 (line in Coconut source)
        '<select id="f.c" name="f.c"><optgroup label="warm">'  #448 (line in Coconut source)
        + '<option value="f.c.0" selected="selected">Red</option></optgroup></select>')  #449 (line in Coconut source)
    many = plainly(getForm("f", (_coconut_op_U7e_U3e)("c", choiceMultiple([("r", "Red"),]))))  #451 (line in Coconut source)
    assert rendered(inputSelectWith([multiple_("multiple"),], "c", many)).startswith(  #452 (line in Coconut source)
        '<select id="f.c" name="f.c" multiple="multiple">')  #453 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_lucid)  #406 (line in Coconut source)


@do  #457 (line in Coconut source)
@_coconut_lazy_annotated  #458 (line in Coconut source)
async def _page() -> S.ActionM[Unit]:  #458 (line in Coconut source)
    view, found = await runForm("f", record(lambda name, photo: (name, photo), name=(  #459 (line in Coconut source)
        (check)("empty", bool, text()))  #460 (line in Coconut source)
        , photo=file))  #461 (line in Coconut source)
    return S.text(show((childErrors("", view), found)))  #462 (line in Coconut source)



def test_scotty() -> None:  #465 (line in Coconut source)
    app = S.scottyApp(seqM(S.get("/", _page()), S.post("/", _page())))  #466 (line in Coconut source)
    multipart = "\r\n".join([  #467 (line in Coconut source)
        "--x", 'Content-Disposition: form-data; name="f.name"', "", "Ann",  #468 (line in Coconut source)
        "--x", 'Content-Disposition: form-data; name="f.photo"; filename="a.png"',  #469 (line in Coconut source)
        "Content-Type: image/png", "", "...", "--x--", ""  #470 (line in Coconut source)
        ]).encode()  #471 (line in Coconut source)
    spec = W.with_(  #472 (line in Coconut source)
        app,  #473 (line in Coconut source)
        H.it("shows one", (shouldRespondWith)(W.get("/"), "([],Nothing)")),  #474 (line in Coconut source)
        H.it(  #475 (line in Coconut source)
            "checks one",  #476 (line in Coconut source)
            (shouldRespondWith)(  #479 (line in Coconut source)
            W.postHtmlForm(  #477 (line in Coconut source)
                "/", [("f.name", ""),]),  #478 (line in Coconut source)
            '(["empty"],Nothing)')),  #479 (line in Coconut source)
        H.it("takes files",  #481 (line in Coconut source)
        (shouldRespondWith)(  #483 (line in Coconut source)
        W.request(  #481 (line in Coconut source)
            "POST", "/", [("Content-Type", "multipart/form-data; boundary=x"),], multipart),  #482 (line in Coconut source)
        '([],Just ("Ann",Just "a.png"))')))  #483 (line in Coconut source)
    summary = unIO(runSpec(spec, defaultConfig._replace(configFormatter=Just(silent))))  #485 (line in Coconut source)
    assert (summary.summaryExamples, summary.summaryFailures) == (3, 0)  #486 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_scotty)  #465 (line in Coconut source)
