#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xdba02700

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../../prelude-source/Test/Tasty/Patterns/Parser.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Test.Tasty.Patterns.Parser: parsing patterns, in awk's syntax.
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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #5 (line in Coconut source)

from prelude.base.classes import alt  #7 (line in Coconut source)
from prelude.base.classes import asTypeOf  #7 (line in Coconut source)
from prelude.base.classes import bind  #7 (line in Coconut source)
from prelude.base.classes import pure  #7 (line in Coconut source)
from prelude.base.classes import fmap  #7 (line in Coconut source)
from prelude.base.types import Maybe  #8 (line in Coconut source)
from prelude.base.types import Just  #8 (line in Coconut source)
from prelude.base.types import nothing  #8 (line in Coconut source)
from prelude.Control.Monad.Combinators.Expr import makeExprParser  #9 (line in Coconut source)
from prelude.Control.Monad.Combinators.Expr import InfixL  #9 (line in Coconut source)
from prelude.Control.Monad.Combinators.Expr import InfixN  #9 (line in Coconut source)
from prelude.Control.Monad.Combinators.Expr import Prefix  #9 (line in Coconut source)
from prelude.Control.Monad.Combinators.Expr import Postfix  #9 (line in Coconut source)
from prelude.Control.Monad.Combinators.Expr import TernR  #9 (line in Coconut source)
from prelude.Control.Monad.Combinators.Expr import Operator  #9 (line in Coconut source)
from prelude.Text.ParserCombinators.ReadP import ReadP  #12 (line in Coconut source)
from prelude.Text.ParserCombinators.ReadP import between  #12 (line in Coconut source)
from prelude.Text.ParserCombinators.ReadP import char  #12 (line in Coconut source)
from prelude.Text.ParserCombinators.ReadP import choice  #12 (line in Coconut source)
from prelude.Text.ParserCombinators.ReadP import many  #12 (line in Coconut source)
from prelude.Text.ParserCombinators.ReadP import munch1  #12 (line in Coconut source)
from prelude.Text.ParserCombinators.ReadP import option  #12 (line in Coconut source)
from prelude.Text.ParserCombinators.ReadP import readP_to_S  #12 (line in Coconut source)
from prelude.Text.ParserCombinators.ReadP import satisfy  #12 (line in Coconut source)
from prelude.Text.ParserCombinators.ReadP import skipSpaces  #12 (line in Coconut source)
from prelude.Text.ParserCombinators.ReadP import string  #12 (line in Coconut source)
from prelude.Test.Tasty.Patterns.Types import Expr  #25 (line in Coconut source)
from prelude.Test.Tasty.Patterns.Types import IntLit  #25 (line in Coconut source)
from prelude.Test.Tasty.Patterns.Types import NF  #25 (line in Coconut source)
from prelude.Test.Tasty.Patterns.Types import Add  #25 (line in Coconut source)
from prelude.Test.Tasty.Patterns.Types import Sub  #25 (line in Coconut source)
from prelude.Test.Tasty.Patterns.Types import Neg  #25 (line in Coconut source)
from prelude.Test.Tasty.Patterns.Types import Not  #25 (line in Coconut source)
from prelude.Test.Tasty.Patterns.Types import And  #25 (line in Coconut source)
from prelude.Test.Tasty.Patterns.Types import LT  #25 (line in Coconut source)
from prelude.Test.Tasty.Patterns.Types import GT  #25 (line in Coconut source)
from prelude.Test.Tasty.Patterns.Types import LE  #25 (line in Coconut source)
from prelude.Test.Tasty.Patterns.Types import GE  #25 (line in Coconut source)
from prelude.Test.Tasty.Patterns.Types import EQ  #25 (line in Coconut source)
from prelude.Test.Tasty.Patterns.Types import NE  #25 (line in Coconut source)
from prelude.Test.Tasty.Patterns.Types import Or  #25 (line in Coconut source)
from prelude.Test.Tasty.Patterns.Types import Concat  #25 (line in Coconut source)
from prelude.Test.Tasty.Patterns.Types import Match  #25 (line in Coconut source)
from prelude.Test.Tasty.Patterns.Types import NoMatch  #25 (line in Coconut source)
from prelude.Test.Tasty.Patterns.Types import Field  #25 (line in Coconut source)
from prelude.Test.Tasty.Patterns.Types import StringLit  #25 (line in Coconut source)
from prelude.Test.Tasty.Patterns.Types import If  #25 (line in Coconut source)
from prelude.Test.Tasty.Patterns.Types import ERE  #25 (line in Coconut source)
from prelude.Test.Tasty.Patterns.Types import ToUpperFn  #25 (line in Coconut source)
from prelude.Test.Tasty.Patterns.Types import ToLowerFn  #25 (line in Coconut source)
from prelude.Test.Tasty.Patterns.Types import LengthFn  #25 (line in Coconut source)
from prelude.Test.Tasty.Patterns.Types import MatchFn  #25 (line in Coconut source)
from prelude.Test.Tasty.Patterns.Types import SubstrFn  #25 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #49 (line in Coconut source)
if TYPE_CHECKING:  #49 (line in Coconut source)
    Parser = _coconut.TypeAliasType("Parser", 'ReadP[_coconut_typevar_A_0]', type_params=(_coconut_typevar_A_0,))  # type: _coconut.typing.TypeAlias  #49 (line in Coconut source)
else:  #49 (line in Coconut source)
    Parser = _coconut_type_alias('Parser', 'ReadP[_coconut_typevar_A_0]', _coconut.globals(), None, None, (_coconut_typevar_A_0,))  #49 (line in Coconut source)



_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #52 (line in Coconut source)
class _coconut_union_ParseResult(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_A_1]):  #52 (line in Coconut source)
    """
    data ParseResult a = Success a | Invalid | Ambiguous [a]
    """  #55 (line in Coconut source)
    __slots__ = ()  #52 (line in Coconut source)
    if TYPE_CHECKING:  #52 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_ParseResult[_coconut.typing.Any]], ...]]'  #52 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_ParseResult[_coconut.typing.Any]]]'  #52 (line in Coconut source)
    else:  #52 (line in Coconut source)
        _coconut_union_variants = ('Success', 'Invalid', 'Ambiguous')  #52 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_ParseResult = _coconut.class_named(_coconut_py_str('ParseResult'))(_coconut_union_ParseResult)  #52 (line in Coconut source)
if TYPE_CHECKING:  #56 (line in Coconut source)
    class _coconut_data_fields_Success(_coconut.typing.Tuple['_coconut_typevar_A_1'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_1]):  #56 (line in Coconut source)
        __match_args__ = ('value',)  #56 (line in Coconut source)
        def __new__(cls, value: '_coconut_typevar_A_1'):  #56 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #56 (line in Coconut source)
        @_coconut.property  #56 (line in Coconut source)
        def value(self) -> '_coconut_typevar_A_1':  #56 (line in Coconut source)
            raise _coconut.NotImplementedError()  #56 (line in Coconut source)
else:  #56 (line in Coconut source)
    class _coconut_data_fields_Success(_coconut.NamedTuple("Success", [("value", '_coconut_typevar_A_1')]), _coconut.typing.Generic[_coconut_typevar_A_1]):  #56 (line in Coconut source)
        __slots__ = ()  #56 (line in Coconut source)
class Success(_coconut_union_ParseResult[_coconut_typevar_A_1], _coconut_data_fields_Success[_coconut_typevar_A_1], _coconut.union_variant):  #56 (line in Coconut source)
    __slots__ = ()  #56 (line in Coconut source)
    _coconut_is_data = True  #56 (line in Coconut source)
    __match_args__ = ('value',)  #56 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #56 (line in Coconut source)
    def __eq__(self, other):  #56 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #56 (line in Coconut source)
    def __hash__(self):  #56 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #56 (line in Coconut source)
    if not TYPE_CHECKING:  #56 (line in Coconut source)
        value: _coconut_typevar_A_1  #56 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #56 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #56 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #56 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #56 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #56 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #56 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (value,) = _coconut.data_field_getters(1)  #56 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #56 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('value',))  #56 (line in Coconut source)
class Invalid(_coconut_union_ParseResult[_coconut_typevar_A_1], _coconut.collections.namedtuple("Invalid", ()), _coconut.union_variant):  #57 (line in Coconut source)
    __slots__ = ()  #57 (line in Coconut source)
    _coconut_is_data = True  #57 (line in Coconut source)
    __match_args__ = ()  #57 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #57 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #57 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #57 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #57 (line in Coconut source)
    def __eq__(self, other):  #57 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #57 (line in Coconut source)
    def __hash__(self):  #57 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #57 (line in Coconut source)
    if not TYPE_CHECKING:  #57 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #57 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #57 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #57 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #57 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #57 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #57 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #57 (line in Coconut source)

if TYPE_CHECKING:  #58 (line in Coconut source)
    class _coconut_data_fields_Ambiguous(_coconut.typing.Tuple['T.List[_coconut_typevar_A_1]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_1]):  #58 (line in Coconut source)
        __match_args__ = ('values',)  #58 (line in Coconut source)
        def __new__(cls, values: 'T.List[_coconut_typevar_A_1]'):  #58 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #58 (line in Coconut source)
        @_coconut.property  #58 (line in Coconut source)
        def values(self) -> 'T.List[_coconut_typevar_A_1]':  #58 (line in Coconut source)
            raise _coconut.NotImplementedError()  #58 (line in Coconut source)
else:  #58 (line in Coconut source)
    class _coconut_data_fields_Ambiguous(_coconut.NamedTuple("Ambiguous", [("values", 'T.List[_coconut_typevar_A_1]')]), _coconut.typing.Generic[_coconut_typevar_A_1]):  #58 (line in Coconut source)
        __slots__ = ()  #58 (line in Coconut source)
class Ambiguous(_coconut_union_ParseResult[_coconut_typevar_A_1], _coconut_data_fields_Ambiguous[_coconut_typevar_A_1], _coconut.union_variant):  #58 (line in Coconut source)
    __slots__ = ()  #58 (line in Coconut source)
    _coconut_is_data = True  #58 (line in Coconut source)
    __match_args__ = ('values',)  #58 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #58 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #58 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #58 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #58 (line in Coconut source)
    def __eq__(self, other):  #58 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #58 (line in Coconut source)
    def __hash__(self):  #58 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #58 (line in Coconut source)
    if not TYPE_CHECKING:  #58 (line in Coconut source)
        values: T.List[_coconut_typevar_A_1]  #58 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #58 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #58 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #58 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #58 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #58 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #58 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (values,) = _coconut.data_field_getters(1)  #58 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #58 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('values',))  #58 (line in Coconut source)


if TYPE_CHECKING:  #52 (line in Coconut source)
    ParseResult: _coconut.typing.TypeAlias = _coconut.typing.Union[Success[_coconut_typevar_A_1], Invalid[_coconut_typevar_A_1], Ambiguous[_coconut_typevar_A_1]]  #52 (line in Coconut source)
else:  #52 (line in Coconut source)
    _coconut_union_ParseResult.__union_variants__ = (Success, Invalid, Ambiguous)  #52 (line in Coconut source)
    _coconut_union_ParseResult.__union__ = _coconut_union_ParseResult  #52 (line in Coconut source)
    ParseResult = _coconut_union_ParseResult  #52 (line in Coconut source)

@_coconut_tco  #61 (line in Coconut source)
def _token(p: ReadP[T.Any]) -> ReadP[T.Any]:  #61 (line in Coconut source)
    return _coconut_tail_call_of((bind))(p,  #61 (line in Coconut source)
        (lambda x: (fmap)(const(x), skipSpaces)))  #62 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_token)  #61 (line in Coconut source)


@_coconut_tco  #66 (line in Coconut source)
def _sym(text: str) -> ReadP[T.Any]:  #66 (line in Coconut source)
    return _coconut_tail_call_of(_token)(string(text))  #66 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sym)  #66 (line in Coconut source)


@_coconut_tco  #69 (line in Coconut source)
def _then(first: ReadP[T.Any], second: ReadP[T.Any]) -> ReadP[T.Any]:  #69 (line in Coconut source)
    """first, and then second's result (*>)."""  #70 (line in Coconut source)
    return _coconut_tail_call_of((bind))(first, (lambda _: second))  #71 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_then)  #69 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #74 (line in Coconut source)

def runParser(p: Parser[_coconut_typevar_A_2], text: str) -> ParseResult[_coconut_typevar_A_2]:  #74 (line in Coconut source)
    """
    runParser :: Parser a -> String -> ParseResult a
    """  #77 (line in Coconut source)
    _coconut_case_match_to_0 = [x for x, rest in readP_to_S(_then(skipSpaces, p), text) if not rest]  #78 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #79 (line in Coconut source)
    if not TYPE_CHECKING:  #79 (line in Coconut source)
        _coconut_case_fact_0 = _coconut.len(_coconut_case_match_to_0) if (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0)) else -1  #79 (line in Coconut source)
    if TYPE_CHECKING or _coconut_case_fact_0 == 1:  #79 (line in Coconut source)
        if TYPE_CHECKING:  #79 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #79 (line in Coconut source)
            _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #79 (line in Coconut source)
            _coconut_match_set_name_x = _coconut.unmatched  #79 (line in Coconut source)
            x = _coconut.unmatched  #79 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 1):  #79 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_case_match_to_0[0]  #79 (line in Coconut source)
            _coconut_case_match_check_0 = True  #79 (line in Coconut source)
        if _coconut_case_match_check_0:  #79 (line in Coconut source)
            x = _coconut_match_set_name_x  #79 (line in Coconut source)
        if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #79 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case [x]\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #79 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #79 (line in Coconut source)
        return Success(x)  #79 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #80 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 0:  #80 (line in Coconut source)
            if TYPE_CHECKING:  #80 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #80 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #80 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 0):  #80 (line in Coconut source)
                _coconut_case_match_check_0 = True  #80 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #80 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case []\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #80 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #80 (line in Coconut source)
            return Invalid()  #80 (line in Coconut source)
    if TYPE_CHECKING:  #81 (line in Coconut source)
        _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #81 (line in Coconut source)
    xs = _coconut_case_match_to_0  #81 (line in Coconut source)
    return Ambiguous(xs)  #81 (line in Coconut source)


# The tokens:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runParser)  #74 (line in Coconut source)


@_coconut_tco  #87 (line in Coconut source)
def _delimited(end: str) -> ReadP[str]:  #87 (line in Coconut source)
    """Text that's between two ends, in which a backslash can come before an end or a backslash."""  #88 (line in Coconut source)
    _coconut_where_plain_0 = satisfy(lambda c: c not in (end, "\\"))  #92 (line in Coconut source)
    _coconut_where_escaped_0 = _then(char("\\"), satisfy(lambda c: c in (end, "\\")))  #93 (line in Coconut source)


    return _coconut_tail_call_of(_token)(  #89 (line in Coconut source)
        (fmap)("".join, between(char(end), char(end), many((alt)(_coconut_where_plain_0, _coconut_where_escaped_0)))))  #90 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_delimited)  #87 (line in Coconut source)


_pattern = _delimited("/")  #96 (line in Coconut source)


# The expressions, from what binds tightest:


@_coconut_tco  #102 (line in Coconut source)
def _inner() -> ReadP[Expr]:  #102 (line in Coconut source)
    """A whole expression, inside another."""  #103 (line in Coconut source)
    return _coconut_tail_call_of((bind))((asTypeOf)(pure(()), skipSpaces), (lambda _: expr))  #104 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_inner)  #102 (line in Coconut source)


@_coconut_tco  #107 (line in Coconut source)
def _call(name: str, args: ReadP[T.Any]) -> ReadP[T.Any]:  #107 (line in Coconut source)
    return _coconut_tail_call_of(_then)(  #107 (line in Coconut source)
        _sym(name), _between_parens(args))  #108 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_call)  #107 (line in Coconut source)


@_coconut_tco  #112 (line in Coconut source)
def _between_parens(p: ReadP[T.Any]) -> ReadP[T.Any]:  #112 (line in Coconut source)
    return _coconut_tail_call_of(between)(_sym("("), _sym(")"), p)  #112 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_between_parens)  #112 (line in Coconut source)


@_coconut_tco  #115 (line in Coconut source)
def _after_comma(p: ReadP[T.Any]) -> ReadP[T.Any]:  #115 (line in Coconut source)
    return _coconut_tail_call_of(_then)(_sym(","), p)  #115 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_after_comma)  #115 (line in Coconut source)


_functions: T.List[ReadP[Expr]] = [  #118 (line in Coconut source)
    _call("length", (fmap)(LengthFn, option(None, _inner()))),  #119 (line in Coconut source)
    _call("toupper", (fmap)(ToUpperFn, _inner())),  #120 (line in Coconut source)
    _call("tolower", (fmap)(ToLowerFn, _inner())),  #121 (line in Coconut source)
    _call(  #122 (line in Coconut source)
        "match",  #123 (line in Coconut source)
        (bind)(_inner(),  #124 (line in Coconut source)
            (lambda x: (fmap)(lambda pattern: MatchFn(x, pattern), _after_comma(_pattern))))),  #125 (line in Coconut source)
    _call("substr", (bind)(_inner(), (lambda x: (bind)(_after_comma(_inner()), (lambda start:  #128 (line in Coconut source)
        ((fmap)(lambda length: SubstrFn(x, start, length),  #130 (line in Coconut source)
        option(None, _after_comma(_inner())))))))))]  #129 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #118 (line in Coconut source)

_atom: ReadP[Expr] = choice([  #134 (line in Coconut source)
    _between_parens(_inner()),  #135 (line in Coconut source)
    (fmap)(lambda digits: IntLit(int(digits)), _token(munch1(((lambda _coconut_obj: _coconut_obj.isdecimal()) if TYPE_CHECKING else _coconut.operator.methodcaller("isdecimal"))))),  #136 (line in Coconut source)
    (fmap)(StringLit, _delimited('"')),  #137 (line in Coconut source)
    (fmap)(ERE, _pattern),  #138 (line in Coconut source)
    (fmap)(const(NF()), _sym("NF")),  #139 (line in Coconut source)
    *_functions])  #140 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #134 (line in Coconut source)


def _infix(  #144 (line in Coconut source)
    make: _coconut.typing.Callable[[T.Any], Operator],  #145 (line in Coconut source)
    operators: T.Mapping[str, _coconut.typing.Callable[[Expr, Expr], Expr]]  #146 (line in Coconut source)
    ) -> T.List[Operator]:  #147 (line in Coconut source)
    return [make((fmap)(const(f), _sym(text))) for text, f in operators.items()]  #148 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_infix)  #144 (line in Coconut source)


_field: ReadP[Expr] = makeExprParser(_atom, [[Prefix((fmap)(const(Field), _sym("$"))),],])  #151 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #151 (line in Coconut source)


@_coconut_tco  #154 (line in Coconut source)
def _sum(signs: _coconut.typing.Sequence[Operator]) -> ReadP[Expr]:  #154 (line in Coconut source)
    return _coconut_tail_call_of(makeExprParser)(_field, [  #155 (line in Coconut source)
        [Prefix((fmap)(const(Not), _sym("!"))), *signs],  #156 (line in Coconut source)
        _infix(InfixL, {"+": Add, "-": Sub})])  #157 (line in Coconut source)


# (what's concatenated can't start with a minus sign, or 1 -1 would be ambiguous)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sum)  #154 (line in Coconut source)


_unsigned = _sum([])  #162 (line in Coconut source)


@_coconut_tco  #165 (line in Coconut source)
def _concatenated() -> ReadP[Expr]:  #165 (line in Coconut source)
    return _coconut_tail_call_of((bind))(_unsigned, (lambda x: (fmap)(lambda y: Concat(x, y), ((alt)(_unsigned, _concatenated())))))  #166 (line in Coconut source)


#: expr :: Parser Expr
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_concatenated)  #165 (line in Coconut source)


expr: ReadP[Expr] = makeExprParser(  #170 (line in Coconut source)
    (alt)((bind)((asTypeOf)(pure(()), skipSpaces), (lambda _: _concatenated())), _sum(  #171 (line in Coconut source)
        [Prefix((fmap)(const(Neg), _sym("-"))),])), [  #172 (line in Coconut source)
        _infix(InfixN, {"<": LT, ">": GT, "<=": LE, ">=": GE, "==": EQ, "!=": NE}), [  #175 (line in Coconut source)
            Postfix(  #177 (line in Coconut source)
                (fmap)(lambda pattern: lambda x: Match(x, pattern), _then(_sym("~"), _pattern))),  #178 (line in Coconut source)
            Postfix(  #180 (line in Coconut source)
                (fmap)(lambda pattern: lambda x: NoMatch(x, pattern), _then(_sym("!~"), _pattern)))],  #181 (line in Coconut source)
        _infix(InfixL, {"&&": And}),  #184 (line in Coconut source)
        _infix(InfixL, {"||": Or}),  #185 (line in Coconut source)
        [TernR((fmap)(const((fmap)(const(If), _sym(":"))), _sym("?"))),]])  #186 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #170 (line in Coconut source)


@_coconut_tco  #191 (line in Coconut source)
def parseAwkExpr(text: str) -> Maybe[Expr]:  #191 (line in Coconut source)
    """
    parseAwkExpr :: String -> Maybe Expr
    """  #194 (line in Coconut source)
    _coconut_case_match_to_1 = runParser(expr, text)  #195 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #196 (line in Coconut source)
    if TYPE_CHECKING:  #196 (line in Coconut source)
        _coconut_match_set_name_e = _coconut.unmatched  #196 (line in Coconut source)
        e = _coconut.unmatched  #196 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Success):  #196 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is Success and _coconut.len(_coconut_case_match_to_1) == 1 else _coconut_match_data_fields(_coconut_case_match_to_1, Success, 'Success', 1)  #196 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #196 (line in Coconut source)
            _coconut_match_set_name_e = _coconut_match_temp_0[0]  #196 (line in Coconut source)
            _coconut_case_match_check_1 = True  #196 (line in Coconut source)
    if _coconut_case_match_check_1:  #196 (line in Coconut source)
        e = _coconut_match_set_name_e  #196 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #196 (line in Coconut source)
        return _coconut_tail_call_of(Just)(e)  #196 (line in Coconut source)
    return nothing  #197 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseAwkExpr)  #191 (line in Coconut source)


__all__ = [  #200 (line in Coconut source)
    "ParseResult",  #201 (line in Coconut source)
    "runParser",  #202 (line in Coconut source)
    "expr",  #203 (line in Coconut source)
    "parseAwkExpr"]  #204 (line in Coconut source)
