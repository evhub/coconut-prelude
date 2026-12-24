#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x358f055a

# Compiled with Coconut version 3.4.0-post_dev44
# This file was compiled from ../../../prelude-source/Dhall/Marshal/Internal.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Dhall.Marshal.Internal (the dhall package): what turns expressions into values
(a Decoder), and values into expressions (an Encoder).

    data Server(host: str, port: int, tags: list[str])

    auto(Server).expected       # { host : Text, port : Natural ? Integer, tags : List Text }
    inject(Server).embed(Server("example.com", 80, []))

Both are made from a type. A data type is a record, and a union is a union,
whose alternatives have records of their constructors' fields (or nothing, if
they don't have any); a type that's inside of itself is a function that takes
the type and how to make it, which is how Dhall does recursion. Since Dhall has
both Natural and Integer, an int can come from either, and is written as an
Integer (use Numeric.Natural's Natural for a Natural).

For another way, define __fromDhall__ and __toDhall__ (static methods, that give
a Decoder and an Encoder).
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev44', '39', True)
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
            _coconut_module_name = _coconut_os.path.splitext(_coconut_os.path.basename(_coconut_file_dir))[0]
            if _coconut_module_name and _coconut_module_name[0].isalpha() and all(c.isalpha() or c.isdigit() for c in _coconut_module_name) and _coconut_os.path.exists(_coconut_os.path.join(_coconut_file_dir, "__init__.py")):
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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



import collections.abc as _abc  #21 (line in Coconut source)
import datetime as _datetime  #22 (line in Coconut source)
import enum as _enum  #23 (line in Coconut source)
from fractions import Fraction as _Fraction  #24 (line in Coconut source)
if TYPE_CHECKING:  #25 (line in Coconut source)
    import typing as T  #25 (line in Coconut source)
else:  #25 (line in Coconut source)
    try:  #25 (line in Coconut source)
        T = _coconut.typing  #25 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #25 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #25 (line in Coconut source)

from prelude.base.classes import noInstance  #27 (line in Coconut source)
from prelude.base.instances import defines  #28 (line in Coconut source)
from prelude.base.instances import method  #28 (line in Coconut source)
from prelude.base.newtype import Wrapper  #29 (line in Coconut source)
from prelude.base.types import Either  #30 (line in Coconut source)
from prelude.base.types import Just  #30 (line in Coconut source)
from prelude.base.types import Maybe  #30 (line in Coconut source)
from prelude.base.types import Nothing  #30 (line in Coconut source)
from prelude.base.types import Right  #30 (line in Coconut source)
from prelude.base.types import either  #30 (line in Coconut source)
from prelude.base.types import maybe  #30 (line in Coconut source)
from prelude.base.types import nothing  #30 (line in Coconut source)
from prelude.Data.Either.Validation import Failure  #40 (line in Coconut source)
from prelude.Data.Either.Validation import Success  #40 (line in Coconut source)
from prelude.Data.Either.Validation import Validation  #40 (line in Coconut source)
from prelude.Data.Functor.Contravariant.Divisible import divided  #41 (line in Coconut source)
from prelude.Data.Int import FixedInt  #42 (line in Coconut source)
from prelude.Data.List.NonEmpty import NonEmpty  #43 (line in Coconut source)
from prelude.Data.Scientific import fromFloatDigits  #44 (line in Coconut source)
from prelude.Data.Scientific import Scientific  #44 (line in Coconut source)
from prelude.Data.Sequence import Seq  #45 (line in Coconut source)
from prelude.Data.Time import Day  #46 (line in Coconut source)
from prelude.Data.Time import fromGregorian  #46 (line in Coconut source)
from prelude.Data.Time import LocalTime  #46 (line in Coconut source)
from prelude.Data.Time import TimeOfDay  #46 (line in Coconut source)
from prelude.Data.Time import TimeZone  #46 (line in Coconut source)
from prelude.Data.Time import toGregorian  #46 (line in Coconut source)
from prelude.Data.Time import utc  #46 (line in Coconut source)
from prelude.Data.Time import UTCTime  #46 (line in Coconut source)
from prelude.Data.Time import utcToZonedTime  #46 (line in Coconut source)
from prelude.Data.Time import ZonedTime  #46 (line in Coconut source)
from prelude.Data.Time import zonedTimeToUTC  #46 (line in Coconut source)
from prelude.Dhall.Eval import alphaNormalize  #59 (line in Coconut source)
from prelude.Dhall.Eval import normalize  #59 (line in Coconut source)
from prelude.Dhall.Pretty import pretty  #60 (line in Coconut source)
from prelude.Dhall.Syntax import App  #61 (line in Coconut source)
from prelude.Dhall.Syntax import BoolLit  #61 (line in Coconut source)
from prelude.Dhall.Syntax import Builtin  #61 (line in Coconut source)
from prelude.Dhall.Syntax import BytesLit  #61 (line in Coconut source)
from prelude.Dhall.Syntax import Const  #61 (line in Coconut source)
from prelude.Dhall.Syntax import DateLiteral  #61 (line in Coconut source)
from prelude.Dhall.Syntax import DoubleLit  #61 (line in Coconut source)
from prelude.Dhall.Syntax import Expr  #61 (line in Coconut source)
from prelude.Dhall.Syntax import Field  #61 (line in Coconut source)
from prelude.Dhall.Syntax import freeIn  #61 (line in Coconut source)
from prelude.Dhall.Syntax import IntegerLit  #61 (line in Coconut source)
from prelude.Dhall.Syntax import Lam  #61 (line in Coconut source)
from prelude.Dhall.Syntax import ListLit  #61 (line in Coconut source)
from prelude.Dhall.Syntax import NaturalLit  #61 (line in Coconut source)
from prelude.Dhall.Syntax import Op  #61 (line in Coconut source)
from prelude.Dhall.Syntax import overSubExpressions  #61 (line in Coconut source)
from prelude.Dhall.Syntax import Pi  #61 (line in Coconut source)
from prelude.Dhall.Syntax import Record  #61 (line in Coconut source)
from prelude.Dhall.Syntax import RecordLit  #61 (line in Coconut source)
from prelude.Dhall.Syntax import Some  #61 (line in Coconut source)
from prelude.Dhall.Syntax import subExpressions  #61 (line in Coconut source)
from prelude.Dhall.Syntax import TextLit  #61 (line in Coconut source)
from prelude.Dhall.Syntax import TimeLiteral  #61 (line in Coconut source)
from prelude.Dhall.Syntax import TimeZoneLiteral  #61 (line in Coconut source)
from prelude.Dhall.Syntax import Union  #61 (line in Coconut source)
from prelude.Dhall.Syntax import Var  #61 (line in Coconut source)
import prelude.Dhall.Syntax as D  #87 (line in Coconut source)
from prelude.Dhall.TypeCheck import typeOf  #88 (line in Coconut source)
from prelude.Numeric.Natural import Natural  #89 (line in Coconut source)
from prelude.typevars import TypeForm  #90 (line in Coconut source)
from prelude.util import field_types  #91 (line in Coconut source)
from prelude.util import type_parts  #91 (line in Coconut source)




# What can go wrong:


class InvalidDecoder(_coconut.typing.NamedTuple("InvalidDecoder", [("invalidDecoderExpected", 'Expr'), ("invalidDecoderExpression", 'Expr')])):  #101 (line in Coconut source)
    """
    data InvalidDecoder s a = InvalidDecoder { invalidDecoderExpected :: Expr s a, invalidDecoderExpression :: Expr s a }
    -- an expression that isn't what a decoder expects
    """  #105 (line in Coconut source)
    __slots__ = ()  #101 (line in Coconut source)
    _coconut_is_data = True  #101 (line in Coconut source)
    __match_args__ = ('invalidDecoderExpected', 'invalidDecoderExpression')  #101 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #101 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #101 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #101 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #101 (line in Coconut source)
    def __eq__(self, other):  #101 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #101 (line in Coconut source)
    def __hash__(self):  #101 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #101 (line in Coconut source)
    if not TYPE_CHECKING:  #101 (line in Coconut source)
        invalidDecoderExpected: Expr  #101 (line in Coconut source)
        invalidDecoderExpression: Expr  #101 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #101 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #101 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #101 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #101 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #101 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (invalidDecoderExpected, invalidDecoderExpression,) = _coconut.data_field_getters(2)  #101 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #101 (line in Coconut source)

    def __str__(self) -> str:  #106 (line in Coconut source)
        return ("Error: Invalid Dhall.Decoder\n\nThe Decoder provided has the expected dhall type:\n\n"  #107 (line in Coconut source)
            + f"↳ {pretty(self.invalidDecoderExpected)}\n\n"  #108 (line in Coconut source)
            + "and it couldn't extract a value from the expression:\n\n"  #109 (line in Coconut source)
            + fr"↳ {pretty(self.invalidDecoderExpression)}")  #110 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('invalidDecoderExpected', 'invalidDecoderExpression'))  #106 (line in Coconut source)

class _coconut_union_ExtractError(_coconut.union_base):  #114 (line in Coconut source)
    """
    data ExtractError s a = TypeMismatch (InvalidDecoder s a) | ExtractError Text
    """  #117 (line in Coconut source)
    __slots__ = ()  #114 (line in Coconut source)
    if TYPE_CHECKING:  #114 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[TypeMismatch], _coconut.typing.Type[ExtractionError]], ...]]'  #114 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_ExtractError]]'  #114 (line in Coconut source)
    else:  #114 (line in Coconut source)
        _coconut_union_variants = ('TypeMismatch', 'ExtractionError')  #114 (line in Coconut source)

    def __str__(self: ExtractError) -> str:  # pyright: ignore[reportGeneralTypeIssues]  #122 (line in Coconut source)
        _coconut_case_match_to_0 = self  #123 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #124 (line in Coconut source)
        if TYPE_CHECKING:  #124 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #124 (line in Coconut source)
            _coconut_match_set_name_mismatch = _coconut_sentinel  #124 (line in Coconut source)
            mismatch = _coconut_sentinel  #124 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, TypeMismatch):  #124 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is TypeMismatch and _coconut.len(_coconut_case_match_to_0) == 1 else _coconut_match_data_fields(_coconut_case_match_to_0, TypeMismatch, 'TypeMismatch', 1)  #124 (line in Coconut source)
            if _coconut_match_temp_0 is not None:  #124 (line in Coconut source)
                _coconut_match_set_name_mismatch = _coconut_match_temp_0[0]  #124 (line in Coconut source)
                _coconut_case_match_check_0 = True  #124 (line in Coconut source)
        if _coconut_case_match_check_0:  #124 (line in Coconut source)
            mismatch = _coconut_match_set_name_mismatch  #124 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #124 (line in Coconut source)
            return str(mismatch)  #124 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #125 (line in Coconut source)
            if TYPE_CHECKING:  #125 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #125 (line in Coconut source)
                _coconut_match_set_name_message = _coconut_sentinel  #125 (line in Coconut source)
                message = _coconut_sentinel  #125 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, ExtractionError):  #125 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is ExtractionError and _coconut.len(_coconut_case_match_to_0) == 1 else _coconut_match_data_fields(_coconut_case_match_to_0, ExtractionError, 'ExtractionError', 1)  #125 (line in Coconut source)
                if _coconut_match_temp_1 is not None:  #125 (line in Coconut source)
                    _coconut_match_set_name_message = _coconut_match_temp_1[0]  #125 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #125 (line in Coconut source)
            if _coconut_case_match_check_0:  #125 (line in Coconut source)
                message = _coconut_match_set_name_message  #125 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #125 (line in Coconut source)
                return message  #125 (line in Coconut source)


        if _coconut_case_match_check_0 is False:  #123 (line in Coconut source)
            if TYPE_CHECKING:  #123 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #123 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_0, TypeMismatch) or _coconut.isinstance(_coconut_case_match_to_0, ExtractionError):  #123 (line in Coconut source)
                    _coconut.match_already_handled()  #123 (line in Coconut source)
                else:  #123 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_0)  #123 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_0)  #123 (line in Coconut source)

        raise _coconut_MatchError('match self:', _coconut_case_match_to_0)  #123 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #114 (line in Coconut source)
_coconut.class_named(_coconut_py_str('ExtractError'))(_coconut_union_ExtractError)  #114 (line in Coconut source)
class TypeMismatch(_coconut_union_ExtractError, _coconut.typing.NamedTuple("TypeMismatch", [("mismatch", 'InvalidDecoder')]), _coconut.union_variant):  #118 (line in Coconut source)
    __slots__ = ()  #118 (line in Coconut source)
    _coconut_is_data = True  #118 (line in Coconut source)
    __match_args__ = ('mismatch',)  #118 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #118 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #118 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #118 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #118 (line in Coconut source)
    def __eq__(self, other):  #118 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #118 (line in Coconut source)
    def __hash__(self):  #118 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #118 (line in Coconut source)
    if not TYPE_CHECKING:  #118 (line in Coconut source)
        mismatch: InvalidDecoder  #118 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #118 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #118 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #118 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #118 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #118 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (mismatch,) = _coconut.data_field_getters(1)  #118 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #118 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('mismatch',))  #118 (line in Coconut source)
class ExtractionError(_coconut_union_ExtractError, _coconut.typing.NamedTuple("ExtractionError", [("message", 'str')]), _coconut.union_variant):  #119 (line in Coconut source)
    __slots__ = ()  #119 (line in Coconut source)
    _coconut_is_data = True  #119 (line in Coconut source)
    __match_args__ = ('message',)  #119 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #119 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #119 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #119 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #119 (line in Coconut source)
    def __eq__(self, other):  #119 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #119 (line in Coconut source)
    def __hash__(self):  #119 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #119 (line in Coconut source)
    if not TYPE_CHECKING:  #119 (line in Coconut source)
        message: str  #119 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #119 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #119 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #119 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #119 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #119 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (message,) = _coconut.data_field_getters(1)  #119 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #119 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('message',))  #119 (line in Coconut source)

if TYPE_CHECKING:  #114 (line in Coconut source)
    ExtractError = TypeMismatch | ExtractionError  #114 (line in Coconut source)
else:  #114 (line in Coconut source)
    _coconut_union_ExtractError.__union_variants__ = (TypeMismatch, ExtractionError)  #114 (line in Coconut source)
    _coconut_union_ExtractError.__union__ = _coconut_union_ExtractError  #114 (line in Coconut source)
    ExtractError = _coconut_union_ExtractError  #114 (line in Coconut source)

class ExtractErrors(Exception):  #128 (line in Coconut source)
    """
    type ExtractErrors s a = DhallErrors (ExtractError s a)
    -- everything that's wrong with an expression
    """  #132 (line in Coconut source)

    def __init__(self, errors: _coconut.typing.Sequence[ExtractError]):  #134 (line in Coconut source)
        super().__init__(errors)  #135 (line in Coconut source)
        self.errors = errors  # NOQA (exceptions have to be mutable)  #136 (line in Coconut source)


    def __str__(self) -> str:  #138 (line in Coconut source)
        return "\n\n".join(map(str, self.errors))  #138 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #138 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #138 (line in Coconut source)

_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #141 (line in Coconut source)
if TYPE_CHECKING:  #141 (line in Coconut source)
    Extractor = _coconut.TypeAliasType("Extractor", 'Validation[_coconut.typing.Sequence[ExtractError], _coconut_typevar_A_0]', type_params=(_coconut_typevar_A_0,))  # type: _coconut.typing.TypeAlias  #141 (line in Coconut source)
else:  #141 (line in Coconut source)
    Extractor = _coconut_type_alias('Extractor', 'Validation[_coconut.typing.Sequence[ExtractError], _coconut_typevar_A_0]', _coconut.globals(), None, None, (_coconut_typevar_A_0,))  #141 (line in Coconut source)



@_coconut_tco  #144 (line in Coconut source)
def extractError(message: str) -> Extractor[T.Any]:  #144 (line in Coconut source)
    """
    extractError :: Text -> Extractor s a b
    """  #147 (line in Coconut source)
    return _coconut_tail_call_of(Failure)([ExtractionError(message),])  #148 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(extractError)  #144 (line in Coconut source)


@_coconut_tco  #151 (line in Coconut source)
def typeError(expected: Expr, actual: Expr) -> Extractor[T.Any]:  #151 (line in Coconut source)
    """
    typeError :: Expector (Expr s a) -> Expr s a -> Extractor s a b
    -- what a decoder gives for an expression that it doesn't expect
    """  #155 (line in Coconut source)
    return _coconut_tail_call_of(Failure)([TypeMismatch(InvalidDecoder(expected, actual)),])  #156 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(typeError)  #151 (line in Coconut source)


@_coconut_tco  #159 (line in Coconut source)
def _collected(results: _coconut.typing.Iterable[Extractor[T.Any]]) -> Extractor[T.List[T.Any]]:  #159 (line in Coconut source)
    """Every result, or every error."""  #160 (line in Coconut source)
    found = [*results,]  #161 (line in Coconut source)
    errors = [err for result in found if (isinstance)(result, Failure) for err in result.e]  #162 (line in Coconut source)
    if errors:  # type: ignore  #163 (line in Coconut source)
        return _coconut_tail_call_of(Failure)(errors)  # type: ignore  #163 (line in Coconut source)
    return _coconut_tail_call_of(Success)([result.a for result in found])  # type: ignore  #163 (line in Coconut source)


# Decoders and encoders:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_collected)  #159 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #169 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #175 (line in Coconut source)
if TYPE_CHECKING:  #169 (line in Coconut source)
    class _coconut_data_fields_Decoder(_coconut.typing.Tuple['_coconut.typing.Callable[[Expr], Extractor[_coconut_typevar_A_1]]', 'Expr'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_1]):  #169 (line in Coconut source)
        __match_args__ = ('extract', 'expected')  #169 (line in Coconut source)
        def __new__(cls, extract: '_coconut.typing.Callable[[Expr], Extractor[_coconut_typevar_A_1]]', expected: 'Expr'):  #169 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #169 (line in Coconut source)
        @_coconut.property  #169 (line in Coconut source)
        def extract(self) -> '_coconut.typing.Callable[[Expr], Extractor[_coconut_typevar_A_1]]':  #169 (line in Coconut source)
            raise _coconut.NotImplementedError()  #169 (line in Coconut source)
        @_coconut.property  #169 (line in Coconut source)
        def expected(self) -> 'Expr':  #169 (line in Coconut source)
            raise _coconut.NotImplementedError()  #169 (line in Coconut source)
else:  #169 (line in Coconut source)
    class _coconut_data_fields_Decoder(_coconut.typing.NamedTuple("Decoder", [("extract", '_coconut.typing.Callable[[Expr], Extractor[_coconut_typevar_A_1]]'), ("expected", 'Expr')]), _coconut.typing.Generic[_coconut_typevar_A_1]):  #169 (line in Coconut source)
        __slots__ = ()  #169 (line in Coconut source)
class Decoder(_coconut_data_fields_Decoder[_coconut_typevar_A_1], _coconut.typing.Generic[_coconut_typevar_A_1]):  #169 (line in Coconut source)
    """
    data Decoder a = Decoder { extract :: Expr Src Void -> Extractor Src Void a, expected :: Expector (Expr Src Void) }
    -- how to get a value from an expression's normal form, and the type that
    --  the expression should have (where a ? between types is for either)
    """  #174 (line in Coconut source)
    __slots__ = ()  #169 (line in Coconut source)
    _coconut_is_data = True  #169 (line in Coconut source)
    __match_args__ = ('extract', 'expected')  #169 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #169 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #169 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #169 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #169 (line in Coconut source)
    def __eq__(self, other):  #169 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #169 (line in Coconut source)
    def __hash__(self):  #169 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #169 (line in Coconut source)
    if not TYPE_CHECKING:  #169 (line in Coconut source)
        extract: _coconut.typing.Callable[[Expr], Extractor[_coconut_typevar_A_1]]  #169 (line in Coconut source)
        expected: Expr  #169 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #169 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #169 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #169 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #169 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #169 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (extract, expected,) = _coconut.data_field_getters(2)  #169 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #169 (line in Coconut source)

    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_1], _coconut_typevar_B_0]) -> Decoder[_coconut_typevar_B_0]:  #175 (line in Coconut source)
        return Decoder(  #175 (line in Coconut source)
            _coconut_base_compose(self.extract, (_coconut.operator.methodcaller("__fmap__", func), 0, False)), self.expected)  #176 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('extract', 'expected'))  #175 (line in Coconut source)

_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #180 (line in Coconut source)
if TYPE_CHECKING:  #180 (line in Coconut source)
    class _coconut_data_fields_Encoder(_coconut.typing.Tuple['_coconut.typing.Callable[[_coconut_typevar_A_2], Expr]', 'Expr'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_2]):  #180 (line in Coconut source)
        __match_args__ = ('embed', 'declared')  #180 (line in Coconut source)
        def __new__(cls, embed: '_coconut.typing.Callable[[_coconut_typevar_A_2], Expr]', declared: 'Expr'):  #180 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #180 (line in Coconut source)
        @_coconut.property  #180 (line in Coconut source)
        def embed(self) -> '_coconut.typing.Callable[[_coconut_typevar_A_2], Expr]':  #180 (line in Coconut source)
            raise _coconut.NotImplementedError()  #180 (line in Coconut source)
        @_coconut.property  #180 (line in Coconut source)
        def declared(self) -> 'Expr':  #180 (line in Coconut source)
            raise _coconut.NotImplementedError()  #180 (line in Coconut source)
else:  #180 (line in Coconut source)
    class _coconut_data_fields_Encoder(_coconut.typing.NamedTuple("Encoder", [("embed", '_coconut.typing.Callable[[_coconut_typevar_A_2], Expr]'), ("declared", 'Expr')]), _coconut.typing.Generic[_coconut_typevar_A_2]):  #180 (line in Coconut source)
        __slots__ = ()  #180 (line in Coconut source)
class Encoder(_coconut_data_fields_Encoder[_coconut_typevar_A_2], _coconut.typing.Generic[_coconut_typevar_A_2]):  #180 (line in Coconut source)
    """
    data Encoder a = Encoder { embed :: a -> Expr Src Void, declared :: Expr Src Void }
    -- how to write a value, and the type of the expression
    """  #184 (line in Coconut source)
    __slots__ = ()  #180 (line in Coconut source)
    _coconut_is_data = True  #180 (line in Coconut source)
    __match_args__ = ('embed', 'declared')  #180 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #180 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #180 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #180 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #180 (line in Coconut source)
    def __eq__(self, other):  #180 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #180 (line in Coconut source)
    def __hash__(self):  #180 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #180 (line in Coconut source)
    if not TYPE_CHECKING:  #180 (line in Coconut source)
        embed: _coconut.typing.Callable[[_coconut_typevar_A_2], Expr]  #180 (line in Coconut source)
        declared: Expr  #180 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #180 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #180 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #180 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #180 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #180 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (embed, declared,) = _coconut.data_field_getters(2)  #180 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #180 (line in Coconut source)

    def __contramap__(self, func: _coconut.typing.Callable[[T.Any], T.Any]) -> Encoder[T.Any]:  #185 (line in Coconut source)
        return Encoder(  #185 (line in Coconut source)
            _coconut_base_compose(func, (self.embed, 0, False)), self.declared)  #186 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('embed', 'declared'))  #185 (line in Coconut source)

@_coconut_tco  #190 (line in Coconut source)
def accepts(expected: Expr, actual: Expr) -> bool:  #190 (line in Coconut source)
    """Whether a type is one that a decoder expects."""  #191 (line in Coconut source)
    return _coconut_tail_call_of(_accepts)(alphaNormalize(expected), alphaNormalize(normalize(actual)))  #192 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(accepts)  #190 (line in Coconut source)


if TYPE_CHECKING:  #195 (line in Coconut source)
    @_coconut_tco  #195 (line in Coconut source)
    def _accepts(expected: Expr, actual: Expr) -> bool:  #195 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Builtin, 'Builtin', 1)  # type: _coconut_matched_fields  #197 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Op, 'Op', 3)  # type: _coconut_matched_fields  #198 (line in Coconut source)
        if _coconut.isinstance(expected, Builtin) and _coconut.bool():  #197 (line in Coconut source)
            _coconut_case_item_0 = _coconut.fields_of(Builtin)(expected)[0]  #197 (line in Coconut source)
            assert _coconut_case_item_0 == "_"  #197 (line in Coconut source)
            return True  #197 (line in Coconut source)
        if _coconut.isinstance(expected, Op) and _coconut.bool():  #198 (line in Coconut source)
            _coconut_case_item_1 = _coconut.fields_of(Op)(expected)[0]  #198 (line in Coconut source)
            assert _coconut_case_item_1 == "?"  #198 (line in Coconut source)
            left = _coconut.fields_of(Op)(expected)[1]  #198 (line in Coconut source)
            right = _coconut.fields_of(Op)(expected)[2]  #198 (line in Coconut source)
            return _accepts(left, actual) or _accepts(  #198 (line in Coconut source)
                right, actual)  #199 (line in Coconut source)
        return type(expected) is type(actual) and _outline(expected) == _outline(actual) and all(  #202 (line in Coconut source)
            map(_accepts, _parts(expected), _parts(actual)))  #203 (line in Coconut source)


else:  #195 (line in Coconut source)
    @_coconut_tco  #195 (line in Coconut source)
    @_coconut_match_params('0 expected, actual', {"expected": 'Expr', "actual": 'Expr', "return": 'bool'})  #195 (line in Coconut source)
    def _accepts(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #195 (line in Coconut source)

        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #195 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #195 (line in Coconut source)
        while True:  #195 (line in Coconut source)
            _coconut_match_check_0 = False  # type: _coconut.bool  #195 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #195 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #195 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #195 (line in Coconut source)
            if not _coconut_match_check_0:  #197 (line in Coconut source)
                if _coconut_match_args_len == 2:  #197 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0]  #197 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_2, Builtin):  #197 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, Builtin, 'Builtin', 1)  # type: _coconut_matched_fields  #197 (line in Coconut source)
                        if (_coconut_match_temp_3 is not None) and (_coconut_match_temp_3[0] == "_"):  #197 (line in Coconut source)
                            if not _coconut_match_kwargs:  #197 (line in Coconut source)
                                _coconut_match_check_0 = True  #197 (line in Coconut source)
                if _coconut_match_check_0:  #197 (line in Coconut source)

                    return True  #197 (line in Coconut source)

            if not _coconut_match_check_0:  #198 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #198 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("actual" in _coconut_match_kwargs)):  #198 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0]  #198 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("actual")  #198 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_4, Op):  #198 (line in Coconut source)
                        _coconut_match_temp_6 = _coconut_match_fields(_coconut_match_temp_4, Op, 'Op', 3)  # type: _coconut_matched_fields  #198 (line in Coconut source)
                        _coconut_match_set_name_actual = _coconut_match_temp_5  #198 (line in Coconut source)
                        if (_coconut_match_temp_6 is not None) and (_coconut_match_temp_6[0] == "?"):  #198 (line in Coconut source)
                            _coconut_match_set_name_left = _coconut_match_temp_6[1]  #198 (line in Coconut source)
                            _coconut_match_set_name_right = _coconut_match_temp_6[2]  #198 (line in Coconut source)
                            if not _coconut_match_kwargs:  #198 (line in Coconut source)
                                _coconut_match_check_0 = True  #198 (line in Coconut source)
                if _coconut_match_check_0:  #198 (line in Coconut source)
                    left = _coconut_match_set_name_left  #198 (line in Coconut source)
                    right = _coconut_match_set_name_right  #198 (line in Coconut source)
                    actual = _coconut_match_set_name_actual  #198 (line in Coconut source)

                    if TYPE_CHECKING:  #198 (line in Coconut source)
                        return _accepts(left, actual) or _accepts(  #198 (line in Coconut source)
                            right, actual)  #199 (line in Coconut source)
                    else:  #198 (line in Coconut source)
                        _coconut_tail_operand_0 = _accepts(left, actual)  #198 (line in Coconut source)
                        if _coconut_tail_operand_0:  #198 (line in Coconut source)
                            return _coconut_tail_operand_0  #198 (line in Coconut source)
                        try:  #198 (line in Coconut source)
                            _coconut_tre_check_0 = _accepts is _coconut_recursive_func_0  #198 (line in Coconut source)
                        except _coconut.NameError:  #198 (line in Coconut source)
                            _coconut_tre_check_0 = False  #198 (line in Coconut source)
                        if _coconut_tre_check_0:  #198 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(right, actual)  #198 (line in Coconut source)
                            continue  #198 (line in Coconut source)
                        else:  #198 (line in Coconut source)
                            return _coconut_tail_call_of(_accepts)(  #198 (line in Coconut source)
                                right, actual)  #199 (line in Coconut source)


            if not _coconut_match_check_0:  #201 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #201 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("expected" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("actual" in _coconut_match_kwargs)):  #201 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("expected")  #201 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("actual")  #201 (line in Coconut source)
                    _coconut_match_set_name_expected = _coconut_match_temp_7  #201 (line in Coconut source)
                    _coconut_match_set_name_actual = _coconut_match_temp_8  #201 (line in Coconut source)
                    if not _coconut_match_kwargs:  #201 (line in Coconut source)
                        _coconut_match_check_0 = True  #201 (line in Coconut source)
                if _coconut_match_check_0:  #201 (line in Coconut source)
                    expected = _coconut_match_set_name_expected  #201 (line in Coconut source)
                    actual = _coconut_match_set_name_actual  #201 (line in Coconut source)

                    return type(expected) is type(actual) and _outline(expected) == _outline(actual) and all(  #202 (line in Coconut source)
                        map(_accepts, _parts(expected), _parts(actual)))  #203 (line in Coconut source)



            if _coconut_match_check_0 is False:  #195 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _accepts', _coconut_match_args, _coconut_match_kwargs)  #195 (line in Coconut source)
            return None  #195 (line in Coconut source)

    _coconut_recursive_func_0 = _accepts  #195 (line in Coconut source)



@_coconut_tco  #207 (line in Coconut source)
def _outline(e: Expr) -> Expr:  #207 (line in Coconut source)
    return _coconut_tail_call_of(overSubExpressions)(const(Const("Type")), e)  #207 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_outline)  #207 (line in Coconut source)


if TYPE_CHECKING:  #210 (line in Coconut source)
    @_coconut_tco  #210 (line in Coconut source)
    def _parts(e: Expr) -> _coconut.typing.Sequence[Expr]:  #210 (line in Coconut source)
        """What's in a type, in the order of its fields' names."""  #210 (line in Coconut source)

        _coconut_case_fields_2 = _coconut_match_fields(None, Record, 'Record', 1)  # type: _coconut_matched_fields  #213 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Union, 'Union', 1)  # type: _coconut_matched_fields  #214 (line in Coconut source)
        if _coconut.isinstance(e, Record):  #213 (line in Coconut source)
            _coconut_case_fields_4 = _coconut.fields_of(Record)(e)[0]  #213 (line in Coconut source)
            return [_coconut_case_fields_4[name] for name in sorted(_coconut_case_fields_4)]  #213 (line in Coconut source)
        if _coconut.isinstance(e, Union):  #214 (line in Coconut source)
            _coconut_case_fields_5 = _coconut.fields_of(Union)(e)[0]  #214 (line in Coconut source)
            return [tp for _, tp in sorted(_coconut_case_fields_5.items(), key=_coconut.operator.itemgetter((0))) if tp is not None]  #215 (line in Coconut source)
        return subExpressions(e)  #217 (line in Coconut source)


# Decoders of Dhall's own types:


else:  #210 (line in Coconut source)
    @_coconut_tco  #210 (line in Coconut source)
    @_coconut_match_params('0 e', {"e": 'Expr', "return": '_coconut.typing.Sequence[Expr]'})  #210 (line in Coconut source)
    def _parts(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #210 (line in Coconut source)
        """What's in a type, in the order of its fields' names."""  #210 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #210 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #210 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #210 (line in Coconut source)
        if not _coconut_match_check_1:  #213 (line in Coconut source)
            if _coconut_match_args_len == 1:  #213 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0]  #213 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_9, Record):  #213 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_fields(_coconut_match_temp_9, Record, 'Record', 1)  # type: _coconut_matched_fields  #213 (line in Coconut source)
                    if _coconut_match_temp_10 is not None:  #213 (line in Coconut source)
                        _coconut_match_set_name_fields = _coconut_match_temp_10[0]  #213 (line in Coconut source)
                        if not _coconut_match_kwargs:  #213 (line in Coconut source)
                            _coconut_match_check_1 = True  #213 (line in Coconut source)
            if _coconut_match_check_1:  #213 (line in Coconut source)
                fields = _coconut_match_set_name_fields  #213 (line in Coconut source)

                return [fields[name] for name in sorted(fields)]  #213 (line in Coconut source)

        if not _coconut_match_check_1:  #214 (line in Coconut source)
            if _coconut_match_args_len == 1:  #214 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0]  #214 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_11, Union):  #214 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_fields(_coconut_match_temp_11, Union, 'Union', 1)  # type: _coconut_matched_fields  #214 (line in Coconut source)
                    if _coconut_match_temp_12 is not None:  #214 (line in Coconut source)
                        _coconut_match_set_name_fields = _coconut_match_temp_12[0]  #214 (line in Coconut source)
                        if not _coconut_match_kwargs:  #214 (line in Coconut source)
                            _coconut_match_check_1 = True  #214 (line in Coconut source)
            if _coconut_match_check_1:  #214 (line in Coconut source)
                fields = _coconut_match_set_name_fields  #214 (line in Coconut source)

                return [tp for _, tp in sorted(fields.items(), key=_coconut.operator.itemgetter((0))) if tp is not None]  #215 (line in Coconut source)

        if not _coconut_match_check_1:  #217 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("e" in _coconut_match_kwargs)):  #217 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("e")  #217 (line in Coconut source)
                _coconut_match_set_name_e = _coconut_match_temp_13  #217 (line in Coconut source)
                if not _coconut_match_kwargs:  #217 (line in Coconut source)
                    _coconut_match_check_1 = True  #217 (line in Coconut source)
            if _coconut_match_check_1:  #217 (line in Coconut source)
                e = _coconut_match_set_name_e  #217 (line in Coconut source)

                return _coconut_tail_call_of(subExpressions)(e)  #217 (line in Coconut source)






        if _coconut_match_check_1 is False:  #210 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _parts', _coconut_match_args, _coconut_match_kwargs)  #210 (line in Coconut source)




def _decoder_of(expected: Expr, func: _coconut.typing.Callable[[Expr], Maybe[T.Any]]) -> Decoder[T.Any]:  #223 (line in Coconut source)
    """A decoder from a function that gives Nothing for what isn't expected."""  #224 (line in Coconut source)
    return Decoder(lambda e: maybe(typeError(expected, e), Success, func(e)), expected)  #225 (line in Coconut source)


#: bool :: Decoder Bool
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_decoder_of)  #223 (line in Coconut source)


bool_: Decoder[bool] = _decoder_of(  #229 (line in Coconut source)
    D.Bool, lambda e: Just(e.value) if (isinstance)(e, BoolLit) else nothing)  #230 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #229 (line in Coconut source)

#: natural :: Decoder Natural
natural: Decoder[Natural] = _decoder_of(  #234 (line in Coconut source)
    D.Natural, lambda e: Just(Natural(e.value)) if (isinstance)(e, NaturalLit) else nothing)  #235 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #234 (line in Coconut source)

#: integer :: Decoder Integer
integer: Decoder[int] = _decoder_of(  #239 (line in Coconut source)
    D.Integer, lambda e: Just(e.value) if (isinstance)(e, IntegerLit) else nothing)  #240 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #239 (line in Coconut source)

#: either of them, which isn't from dhall
int_: Decoder[int] = _decoder_of(  #244 (line in Coconut source)
    Op("?", D.Natural, D.Integer),  #245 (line in Coconut source)
    lambda e: Just(e.value) if (isinstance)(e, (NaturalLit, IntegerLit)) else nothing)  #246 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #244 (line in Coconut source)

#: double :: Decoder Double
double: Decoder[float] = _decoder_of(  #250 (line in Coconut source)
    D.Double, lambda e: Just(e.value) if (isinstance)(e, DoubleLit) else nothing)  #251 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #250 (line in Coconut source)

#: scientific :: Decoder Scientific
scientific: Decoder[Scientific] = double.__fmap__(fromFloatDigits)  #255 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #255 (line in Coconut source)

#: strictText :: Decoder Text
strictText: Decoder[str] = _decoder_of(  #258 (line in Coconut source)
    D.Text, lambda e: Just(e.end) if (isinstance)(e, TextLit) and not e.chunks else nothing)  #259 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #258 (line in Coconut source)

#: strictBytes :: Decoder ByteString
strictBytes: Decoder[bytes] = _decoder_of(  #263 (line in Coconut source)
    D.Bytes, lambda e: Just(e.value) if (isinstance)(e, BytesLit) else nothing)  #264 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #263 (line in Coconut source)

#: day :: Decoder Day
day: Decoder[Day] = _decoder_of(  #268 (line in Coconut source)
    D.Date,  #269 (line in Coconut source)
    lambda e: Just(  #270 (line in Coconut source)
        fromGregorian(e.year, e.month, e.day)  #271 (line in Coconut source)
    ) if (isinstance)(e, DateLiteral) else nothing)  #272 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #268 (line in Coconut source)

#: timeOfDay :: Decoder TimeOfDay
timeOfDay: Decoder[TimeOfDay] = _decoder_of(D.Time, lambda e: (  #276 (line in Coconut source)
    Just(TimeOfDay(e.hour, e.minute, _seconds(e.second, e.fraction)))  #277 (line in Coconut source)
    if (isinstance)(e, TimeLiteral)  #278 (line in Coconut source)
    else nothing))  #279 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #276 (line in Coconut source)

#: timeZone :: Decoder TimeZone
timeZone: Decoder[TimeZone] = _decoder_of(  #283 (line in Coconut source)
    D.TimeZone,  #284 (line in Coconut source)
    lambda e: Just(TimeZone(e.minutes)) if (isinstance)(e, TimeZoneLiteral) else nothing)  #285 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #283 (line in Coconut source)


def _seconds(whole: int, fraction: str) -> T.Any:  #289 (line in Coconut source)
    return whole + _Fraction(f"0.{fraction}") if fraction.strip("0") else whole  #290 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_seconds)  #289 (line in Coconut source)


def bounded(tp: T.Any) -> Decoder[T.Any]:  #293 (line in Coconut source)
    """
    wordHelper :: (Bounded a, Integral a) => Text -> Decoder a
    -- a type of integers from Data.Int or Data.Word
    """  #297 (line in Coconut source)
    _coconut_where_low_0, _coconut_where_high_0 = tp.__minBound__(), tp.__maxBound__()  #299 (line in Coconut source)
    _coconut_where_either_error_0 = lambda result: andThen(result, lambda n: (  #300 (line in Coconut source)
        Success(tp(n)) if _coconut_where_low_0 <= n <=  #301 (line in Coconut source)
        _coconut_where_high_0 else extractError(  #302 (line in Coconut source)
            f"Error: {n} doesn't fit in {tp.__name__}, whose values are from {_coconut_where_low_0} to {_coconut_where_high_0}")))  #303 (line in Coconut source)


    return Decoder(_coconut_base_compose(int_.extract, (_coconut_where_either_error_0, 0, False)), int_.expected)  #298 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(bounded)  #293 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #308 (line in Coconut source)

@_coconut_tco  #309 (line in Coconut source)
def andThen(result: Extractor[_coconut_typevar_A_3], func: _coconut.typing.Callable[[_coconut_typevar_A_3], Extractor[T.Any]]) -> Extractor[T.Any]:  #308 (line in Coconut source)
    """What a function gives for a result, or the errors."""  #309 (line in Coconut source)
    _coconut_case_match_to_1 = result  #310 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #311 (line in Coconut source)
    if TYPE_CHECKING:  #311 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #311 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_sentinel  #311 (line in Coconut source)
        x = _coconut_sentinel  #311 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Success):  #311 (line in Coconut source)
        _coconut_match_temp_14 = _coconut_match_fields(_coconut_case_match_to_1, Success, 'Success', 1)  # type: _coconut_matched_fields  #311 (line in Coconut source)
        if _coconut_match_temp_14 is not None:  #311 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_14[0]  #311 (line in Coconut source)
            _coconut_case_match_check_1 = True  #311 (line in Coconut source)
    if _coconut_case_match_check_1:  #311 (line in Coconut source)
        x = _coconut_match_set_name_x  #311 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #311 (line in Coconut source)
        return _coconut_tail_call_of(func)(x)  #311 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #312 (line in Coconut source)
        if TYPE_CHECKING:  #312 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #312 (line in Coconut source)
            _coconut_match_set_name_errors = _coconut_sentinel  #312 (line in Coconut source)
            errors = _coconut_sentinel  #312 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Failure):  #312 (line in Coconut source)
            _coconut_match_temp_15 = _coconut_match_fields(_coconut_case_match_to_1, Failure, 'Failure', 1)  # type: _coconut_matched_fields  #312 (line in Coconut source)
            if _coconut_match_temp_15 is not None:  #312 (line in Coconut source)
                _coconut_match_set_name_errors = _coconut_match_temp_15[0]  #312 (line in Coconut source)
                _coconut_case_match_check_1 = True  #312 (line in Coconut source)
        if _coconut_case_match_check_1:  #312 (line in Coconut source)
            errors = _coconut_match_set_name_errors  #312 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #312 (line in Coconut source)
            return _coconut_tail_call_of(Failure)(errors)  #312 (line in Coconut source)


# Decoders of what's made from other types:


    if _coconut_case_match_check_1 is False:  #310 (line in Coconut source)
        if TYPE_CHECKING:  #310 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #310 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Success, 1)[0] or Success) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Failure, 1)[0] or Failure):  #310 (line in Coconut source)
                _coconut.match_already_handled()  #310 (line in Coconut source)
            else:  #310 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_1)  #310 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #310 (line in Coconut source)

    raise _coconut_MatchError('match result:', _coconut_case_match_to_1)  #310 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(andThen)  #308 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #318 (line in Coconut source)

def maybe_(decoder: Decoder[_coconut_typevar_A_4]) -> Decoder[Maybe[_coconut_typevar_A_4]]:  #318 (line in Coconut source)
    """
    maybe :: Decoder a -> Decoder (Maybe a)
    """  #321 (line in Coconut source)
    expected = App(D.Optional, decoder.expected)  #322 (line in Coconut source)

    if TYPE_CHECKING:  #324 (line in Coconut source)
        @_coconut_tco  #324 (line in Coconut source)
        def extract(e: Expr) -> Extractor[Maybe[_coconut_typevar_A_4]]:  #324 (line in Coconut source)

            _coconut_case_fields_6 = _coconut_match_fields(None, Some, 'Some', 1)  # type: _coconut_matched_fields  #326 (line in Coconut source)
            _coconut_case_fields_7 = _coconut_match_fields(None, App, 'App', 2)  # type: _coconut_matched_fields  #327 (line in Coconut source)
            _coconut_case_fields_8 = _coconut_match_fields(None, Builtin, 'Builtin', 1)  # type: _coconut_matched_fields  #327 (line in Coconut source)
            if _coconut.isinstance(e, Some):  #326 (line in Coconut source)
                x = _coconut.fields_of(Some)(e)[0]  #326 (line in Coconut source)
                return decoder.extract(x).__fmap__(Just)  #326 (line in Coconut source)
            if _coconut.isinstance(e, App) and _coconut.bool():  #327 (line in Coconut source)
                _coconut_case_item_2 = _coconut.fields_of(App)(e)[0]  #327 (line in Coconut source)
                assert _coconut.isinstance(_coconut_case_item_2, Builtin)  #327 (line in Coconut source)
                _coconut_case_item_3 = _coconut.fields_of(Builtin)(_coconut_case_item_2)[0]  #327 (line in Coconut source)
                assert _coconut_case_item_3 == "None"  #327 (line in Coconut source)
                return Success(nothing)  #327 (line in Coconut source)
            _coconut_case_e_0 = _coconut_sentinel  #328 (line in Coconut source)
            return typeError(expected, _coconut_case_e_0)  #328 (line in Coconut source)

    else:  #324 (line in Coconut source)
        @_coconut_tco  #324 (line in Coconut source)
        @_coconut_match_params('0 e', {"e": 'Expr', "return": 'Extractor[Maybe[_coconut_typevar_A_4]]'}, closure={"Expr": lambda: Expr, "Extractor": lambda: Extractor, "Maybe": lambda: Maybe, "_coconut_typevar_A_4": lambda: _coconut_typevar_A_4})  #324 (line in Coconut source)
        def extract(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #324 (line in Coconut source)

            _coconut_match_check_2 = False  # type: _coconut.bool  #324 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #324 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #324 (line in Coconut source)
            if not _coconut_match_check_2:  #326 (line in Coconut source)
                if _coconut_match_args_len == 1:  #326 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_args[0]  #326 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_16, Some):  #326 (line in Coconut source)
                        _coconut_match_temp_17 = _coconut_match_fields(_coconut_match_temp_16, Some, 'Some', 1)  # type: _coconut_matched_fields  #326 (line in Coconut source)
                        if _coconut_match_temp_17 is not None:  #326 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_17[0]  #326 (line in Coconut source)
                            if not _coconut_match_kwargs:  #326 (line in Coconut source)
                                _coconut_match_check_2 = True  #326 (line in Coconut source)
                if _coconut_match_check_2:  #326 (line in Coconut source)
                    x = _coconut_match_set_name_x  #326 (line in Coconut source)

                    return _coconut_tail_call_of(decoder.extract(x).__fmap__)(Just)  #326 (line in Coconut source)

            if not _coconut_match_check_2:  #327 (line in Coconut source)
                if _coconut_match_args_len == 1:  #327 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_args[0]  #327 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_18, App):  #327 (line in Coconut source)
                        _coconut_match_temp_19 = _coconut_match_fields(_coconut_match_temp_18, App, 'App', 2)  # type: _coconut_matched_fields  #327 (line in Coconut source)
                        if _coconut_match_temp_19 is not None:  #327 (line in Coconut source)
                            _coconut_match_temp_20 = _coconut_match_temp_19[0]  #327 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_20, Builtin):  #327 (line in Coconut source)
                                _coconut_match_temp_21 = _coconut_match_fields(_coconut_match_temp_20, Builtin, 'Builtin', 1)  # type: _coconut_matched_fields  #327 (line in Coconut source)
                                if (_coconut_match_temp_21 is not None) and (_coconut_match_temp_21[0] == "None"):  #327 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #327 (line in Coconut source)
                                        _coconut_match_check_2 = True  #327 (line in Coconut source)
                if _coconut_match_check_2:  #327 (line in Coconut source)

                    return _coconut_tail_call_of(Success)(nothing)  #327 (line in Coconut source)

            if not _coconut_match_check_2:  #328 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("e" in _coconut_match_kwargs)):  #328 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("e")  #328 (line in Coconut source)
                    _coconut_match_set_name_e = _coconut_match_temp_22  #328 (line in Coconut source)
                    if not _coconut_match_kwargs:  #328 (line in Coconut source)
                        _coconut_match_check_2 = True  #328 (line in Coconut source)
                if _coconut_match_check_2:  #328 (line in Coconut source)
                    e = _coconut_match_set_name_e  #328 (line in Coconut source)

                    return _coconut_tail_call_of(typeError)(expected, e)  #328 (line in Coconut source)


            if _coconut_match_check_2 is False:  #324 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def extract', _coconut_match_args, _coconut_match_kwargs)  #324 (line in Coconut source)




    return Decoder(extract, expected)  #330 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maybe_)  #318 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #333 (line in Coconut source)

def list_(decoder: Decoder[_coconut_typevar_A_5]) -> Decoder[T.List[_coconut_typevar_A_5]]:  #333 (line in Coconut source)
    """
    list :: Decoder a -> Decoder [a]
    """  #336 (line in Coconut source)
    expected = App(D.List, decoder.expected)  #337 (line in Coconut source)
    return Decoder(  #338 (line in Coconut source)
        lambda e: _collected(  #339 (line in Coconut source)
            map(decoder.extract, e.items)  #340 (line in Coconut source)
        ) if (isinstance)(e, ListLit) else typeError(expected, e),  #341 (line in Coconut source)
        expected)  #342 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(list_)  #333 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #346 (line in Coconut source)

@_coconut_tco  #349 (line in Coconut source)
def sequence(decoder: Decoder[_coconut_typevar_A_6]) -> Decoder[Seq[_coconut_typevar_A_6]]:  #346 (line in Coconut source)
    """
    sequence :: Decoder a -> Decoder (Seq a)
    """  #349 (line in Coconut source)
    return _coconut_tail_call_of(list_(decoder).__fmap__)(lambda xs: Seq(*xs))  #350 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sequence)  #346 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #353 (line in Coconut source)

def nonEmpty(decoder: Decoder[_coconut_typevar_A_7]) -> Decoder[NonEmpty[_coconut_typevar_A_7]]:  #353 (line in Coconut source)
    """
    nonEmpty :: Decoder a -> Decoder (NonEmpty a)
    """  #356 (line in Coconut source)
    _coconut_where_whole_0 = list_(decoder)  #365 (line in Coconut source)


    return Decoder(  #357 (line in Coconut source)
        _coconut_base_compose(_coconut_where_whole_0.extract, (_coconut_complex_partial(andThen, {1: lambda xs: (  #358 (line in Coconut source)
            Success(NonEmpty(xs[0], xs[1:]))  #359 (line in Coconut source)
            if xs  #360 (line in Coconut source)
            else extractError("Error: a NonEmpty can't be an empty list"))}  #361 (line in Coconut source)
        , 2, ()), 0, False)),  #362 (line in Coconut source)
        _coconut_where_whole_0.expected)  #363 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(nonEmpty)  #353 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #368 (line in Coconut source)

@_coconut_tco  #371 (line in Coconut source)
def setIgnoringDuplicates(decoder: Decoder[_coconut_typevar_A_8]) -> Decoder[T.FrozenSet[_coconut_typevar_A_8]]:  #368 (line in Coconut source)
    """
    setIgnoringDuplicates :: Ord a => Decoder a -> Decoder (Set a)
    """  #371 (line in Coconut source)
    return _coconut_tail_call_of(list_(decoder).__fmap__)(frozenset)  #372 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setIgnoringDuplicates)  #368 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #375 (line in Coconut source)

def setFromDistinctList(decoder: Decoder[_coconut_typevar_A_9]) -> Decoder[T.FrozenSet[_coconut_typevar_A_9]]:  #375 (line in Coconut source)
    """
    setFromDistinctList :: (Ord a, Show a) => Decoder a -> Decoder (Set a)
    -- with an error if there's something in the list twice
    """  #379 (line in Coconut source)
    _coconut_where_whole_1 = list_(decoder)  #389 (line in Coconut source)


    return Decoder(  #380 (line in Coconut source)
        _coconut_base_compose(_coconut_where_whole_1.extract, (_coconut_complex_partial(andThen, {1: lambda xs: (  #381 (line in Coconut source)
            Success(frozenset(xs)) if len(frozenset(xs)) == len(xs)  #382 (line in Coconut source)
            else extractError(  #383 (line in Coconut source)
                f"Error: duplicate elements in a set: {', '.join(sorted({repr(x) for x in xs if xs.count(x) > 1}))}"))}  #384 (line in Coconut source)
        , 2, ()), 0, False)),  #386 (line in Coconut source)
        _coconut_where_whole_1.expected)  #387 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(setFromDistinctList)  #375 (line in Coconut source)


_coconut_typevar_K_0 = _coconut.typing.TypeVar("_coconut_typevar_K_0", infer_variance=True)  #392 (line in Coconut source)
_coconut_typevar_V_0 = _coconut.typing.TypeVar("_coconut_typevar_V_0", infer_variance=True)  #392 (line in Coconut source)

@_coconut_tco  #396 (line in Coconut source)
def map_(keys: Decoder[_coconut_typevar_K_0], values: Decoder[_coconut_typevar_V_0]) -> Decoder[T.Mapping[_coconut_typevar_K_0, _coconut_typevar_V_0]]:  #392 (line in Coconut source)
    """
    map :: Ord k => Decoder k -> Decoder v -> Decoder (Map k v)
    -- from a list of records of a mapKey and a mapValue, as toMap gives
    """  #396 (line in Coconut source)
    return _coconut_tail_call_of(list_(pairFromMapEntry(keys, values)).__fmap__)(lambda entries: frozendict(entries))  #397 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(map_)  #392 (line in Coconut source)


_coconut_typevar_K_1 = _coconut.typing.TypeVar("_coconut_typevar_K_1", infer_variance=True)  #400 (line in Coconut source)
_coconut_typevar_V_1 = _coconut.typing.TypeVar("_coconut_typevar_V_1", infer_variance=True)  #400 (line in Coconut source)

@_coconut_tco  #403 (line in Coconut source)
def pairFromMapEntry(key: Decoder[_coconut_typevar_K_1], value: Decoder[_coconut_typevar_V_1]) -> Decoder[(_coconut.typing.Tuple[_coconut_typevar_K_1, _coconut_typevar_V_1])]:  #400 (line in Coconut source)
    """
    pairFromMapEntry :: Decoder k -> Decoder v -> Decoder (k, v)
    """  #403 (line in Coconut source)
    return _coconut_tail_call_of(fields)({"mapKey": key, "mapValue": value}, tuple)  #404 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pairFromMapEntry)  #400 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #407 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #407 (line in Coconut source)

@_coconut_tco  #410 (line in Coconut source)
def pair(first: Decoder[_coconut_typevar_A_10], second: Decoder[_coconut_typevar_B_1]) -> Decoder[(_coconut.typing.Tuple[_coconut_typevar_A_10, _coconut_typevar_B_1])]:  #407 (line in Coconut source)
    """
    pair :: Decoder a -> Decoder b -> Decoder (a, b)
    """  #410 (line in Coconut source)
    return _coconut_tail_call_of(fields)({"_1": first, "_2": second}, tuple)  #411 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pair)  #407 (line in Coconut source)


def fields(  #414 (line in Coconut source)
    decoders: T.Mapping[str, Decoder[T.Any]],  #415 (line in Coconut source)
    make: _coconut.typing.Callable[[T.List[T.Any]], T.Any]  #416 (line in Coconut source)
    ) -> Decoder[T.Any]:  #417 (line in Coconut source)
    """A decoder of a record, from a decoder for each field, and a function of all of the values."""  #418 (line in Coconut source)
    expected = Record({name: decoders[name].expected for name in sorted(decoders)})  #419 (line in Coconut source)
    return Decoder(  #420 (line in Coconut source)
        lambda e: (  #421 (line in Coconut source)
            _collected(  #422 (line in Coconut source)
                (decoder.extract(e.fields[name]) for name, decoder in decoders.items())  #423 (line in Coconut source)
            ).__fmap__(make)  #424 (line in Coconut source)
            if (isinstance)(e, RecordLit) and e.fields.keys() == decoders.keys() else typeError(  #425 (line in Coconut source)
                expected, e)),  #426 (line in Coconut source)
        expected)  #429 (line in Coconut source)


#: unit :: Decoder ()
if not TYPE_CHECKING: _coconut_lazy_annotate_def(fields)  #414 (line in Coconut source)


unit: Decoder[(_coconut.typing.Tuple[()])] = fields({}, tuple)  #434 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #434 (line in Coconut source)

#: localTime :: Decoder LocalTime
localTime: Decoder[LocalTime] = fields(  #437 (line in Coconut source)
    {"date": day, "time": timeOfDay}, lambda xs: LocalTime(*xs))  #438 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #437 (line in Coconut source)

#: zonedTime :: Decoder ZonedTime
if TYPE_CHECKING:  #442 (line in Coconut source)
    _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(ZonedTime(LocalTime(date, time), zone)) for [date, time, zone] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #444 (line in Coconut source)
else:  #442 (line in Coconut source)
    @_coconut_tco  #442 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #442 (line in Coconut source)
    def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #442 (line in Coconut source)
        if TYPE_CHECKING:  #442 (line in Coconut source)
            _coconut_match_set_name_date = _coconut_sentinel  #442 (line in Coconut source)
            _coconut_match_set_name_time = _coconut_sentinel  #442 (line in Coconut source)
            _coconut_match_set_name_zone = _coconut_sentinel  #442 (line in Coconut source)
            date = _coconut_sentinel  #442 (line in Coconut source)
            time = _coconut_sentinel  #442 (line in Coconut source)
            zone = _coconut_sentinel  #442 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #442 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #442 (line in Coconut source)
        if not (_coconut_match_args_len == 1):  #442 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ([date, time, zone])', _coconut_match_args, _coconut_match_kwargs)  #442 (line in Coconut source)
        _coconut_match_temp_23 = _coconut_match_args[0]  #442 (line in Coconut source)
        if not (((_coconut.isinstance(_coconut_match_temp_23, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_23, _coconut.list) or _coconut.isinstance(_coconut_match_temp_23, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_23) == 3)):  #442 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ([date, time, zone])', _coconut_match_args, _coconut_match_kwargs)  #442 (line in Coconut source)
        _coconut_match_set_name_date = _coconut_match_temp_23[0]  #442 (line in Coconut source)
        _coconut_match_set_name_time = _coconut_match_temp_23[1]  #442 (line in Coconut source)
        _coconut_match_set_name_zone = _coconut_match_temp_23[2]  #442 (line in Coconut source)
        if _coconut_match_kwargs:  #442 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ([date, time, zone])', _coconut_match_args, _coconut_match_kwargs)  #442 (line in Coconut source)
        date = _coconut_match_set_name_date  #442 (line in Coconut source)
        time = _coconut_match_set_name_time  #442 (line in Coconut source)
        zone = _coconut_match_set_name_zone  #442 (line in Coconut source)
        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_23, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_23, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_23, _coconut.str_like_types)):  #442 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ([date, time, zone])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #442 (line in Coconut source)
        return _coconut_tail_call_of(ZonedTime)(LocalTime(date, time), zone)  #444 (line in Coconut source)

zonedTime: Decoder[ZonedTime] = fields(  #442 (line in Coconut source)
    {"date": day, "time": timeOfDay, "timeZone": timeZone},  #443 (line in Coconut source)
    (((lambda _coconut_lambda_arg_0: ([(ZonedTime(LocalTime(date, time), zone)) for [date, time, zone] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)))  #444 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #442 (line in Coconut source)

#: utcTime :: Decoder UTCTime
utcTime: Decoder[UTCTime] = zonedTime.__fmap__(zonedTimeToUTC)  #448 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #448 (line in Coconut source)


def alternatives(decoders: T.Mapping[str, _coconut.typing.Optional[Decoder[T.Any]]]) -> Decoder[T.Any]:  #451 (line in Coconut source)
    """A decoder of a union: each alternative's value, or its name if it doesn't have one."""  #452 (line in Coconut source)
    expected = Union({name: decoder.expected if decoder is not None else None for name, decoder in sorted(  #453 (line in Coconut source)
        decoders.items(), key=_coconut.operator.itemgetter((0)))})  #454 (line in Coconut source)

    if TYPE_CHECKING:  #457 (line in Coconut source)
        @_coconut_tco  #457 (line in Coconut source)
        def extract(e: Expr) -> Extractor[T.Any]:  #457 (line in Coconut source)

            _coconut_case_fields_9 = _coconut_match_fields(None, Field, 'Field', 2)  # type: _coconut_matched_fields  #459 (line in Coconut source)
            _coconut_case_fields_10 = _coconut_match_fields(None, Union, 'Union', 1)  # type: _coconut_matched_fields  #459 (line in Coconut source)
            _coconut_case_fields_11 = _coconut_match_fields(None, App, 'App', 2)  # type: _coconut_matched_fields  #460 (line in Coconut source)
            _coconut_case_fields_12 = _coconut_match_fields(None, Field, 'Field', 2)  # type: _coconut_matched_fields  #460 (line in Coconut source)
            _coconut_case_fields_13 = _coconut_match_fields(None, Union, 'Union', 1)  # type: _coconut_matched_fields  #460 (line in Coconut source)
            if _coconut.isinstance(e, Field) and _coconut.bool():  #459 (line in Coconut source)
                _coconut_case_item_4 = _coconut.fields_of(Field)(e)[0]  #459 (line in Coconut source)
                assert _coconut.isinstance(_coconut_case_item_4, Union)  #459 (line in Coconut source)
                _coconut_case_name_0 = _coconut.fields_of(Field)(e)[1]  #459 (line in Coconut source)
                if decoders.get(_coconut_case_name_0, 0) is None:  #459 (line in Coconut source)
                    return Success(_coconut_case_name_0)  #459 (line in Coconut source)
            if _coconut.isinstance(e, App) and _coconut.bool():  #461 (line in Coconut source)
                x = _coconut_sentinel  #460 (line in Coconut source)
                _coconut_case_item_5 = _coconut.fields_of(App)(e)[0]  #461 (line in Coconut source)
                assert _coconut.isinstance(_coconut_case_item_5, Field)  #461 (line in Coconut source)
                _coconut_case_item_6 = _coconut.fields_of(Field)(_coconut_case_item_5)[0]  #461 (line in Coconut source)
                assert _coconut.isinstance(_coconut_case_item_6, Union)  #461 (line in Coconut source)
                _coconut_case_name_1 = _coconut.fields_of(Field)(_coconut_case_item_5)[1]  #461 (line in Coconut source)
                if decoders.get(_coconut_case_name_1) is not None:  #461 (line in Coconut source)
                    return T.cast(Decoder, decoders[_coconut_case_name_1]).extract(x)  #462 (line in Coconut source)
            return typeError(expected, e)  #463 (line in Coconut source)

    else:  #457 (line in Coconut source)
        @_coconut_tco  #457 (line in Coconut source)
        @_coconut_match_params('0 e', {"e": 'Expr', "return": 'Extractor[T.Any]'}, closure={"Expr": lambda: Expr, "Extractor": lambda: Extractor, "T": lambda: T})  #457 (line in Coconut source)
        def extract(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #457 (line in Coconut source)

            _coconut_match_check_3 = False  # type: _coconut.bool  #457 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #457 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #457 (line in Coconut source)
            if not _coconut_match_check_3:  #459 (line in Coconut source)
                if _coconut_match_args_len == 1:  #459 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_args[0]  #459 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_24, Field):  #459 (line in Coconut source)
                        _coconut_match_temp_25 = _coconut_match_fields(_coconut_match_temp_24, Field, 'Field', 2)  # type: _coconut_matched_fields  #459 (line in Coconut source)
                        if _coconut_match_temp_25 is not None:  #459 (line in Coconut source)
                            _coconut_match_temp_26 = _coconut_match_temp_25[0]  #459 (line in Coconut source)
                            _coconut_match_set_name_name = _coconut_match_temp_25[1]  #459 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_26, Union):  #459 (line in Coconut source)
                                _coconut_match_temp_27 = _coconut_match_fields(_coconut_match_temp_26, Union, 'Union', 1)  # type: _coconut_matched_fields  #459 (line in Coconut source)
                                if _coconut_match_temp_27 is not None:  #459 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #459 (line in Coconut source)
                                        _coconut_match_check_3 = True  #459 (line in Coconut source)
                if _coconut_match_check_3:  #459 (line in Coconut source)
                    name = _coconut_match_set_name_name  #459 (line in Coconut source)
                    if decoders.get(name, 0) is None:  #459 (line in Coconut source)

                        return _coconut_tail_call_of(Success)(name)  #459 (line in Coconut source)
                    else:  #459 (line in Coconut source)
                        _coconut_match_check_3 = False  #459 (line in Coconut source)

            if not _coconut_match_check_3:  #460 (line in Coconut source)
                if _coconut_match_args_len == 1:  #460 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_args[0]  #460 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_28, App):  #460 (line in Coconut source)
                        _coconut_match_temp_29 = _coconut_match_fields(_coconut_match_temp_28, App, 'App', 2)  # type: _coconut_matched_fields  #460 (line in Coconut source)
                        if _coconut_match_temp_29 is not None:  #460 (line in Coconut source)
                            _coconut_match_temp_30 = _coconut_match_temp_29[0]  #460 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_29[1]  #460 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_30, Field):  #460 (line in Coconut source)
                                _coconut_match_temp_31 = _coconut_match_fields(_coconut_match_temp_30, Field, 'Field', 2)  # type: _coconut_matched_fields  #460 (line in Coconut source)
                                if _coconut_match_temp_31 is not None:  #460 (line in Coconut source)
                                    _coconut_match_temp_32 = _coconut_match_temp_31[0]  #460 (line in Coconut source)
                                    _coconut_match_set_name_name = _coconut_match_temp_31[1]  #460 (line in Coconut source)
                                    if _coconut.isinstance(_coconut_match_temp_32, Union):  #460 (line in Coconut source)
                                        _coconut_match_temp_33 = _coconut_match_fields(_coconut_match_temp_32, Union, 'Union', 1)  # type: _coconut_matched_fields  #460 (line in Coconut source)
                                        if _coconut_match_temp_33 is not None:  #460 (line in Coconut source)
                                            if not _coconut_match_kwargs:  #460 (line in Coconut source)
                                                _coconut_match_check_3 = True  #460 (line in Coconut source)
                if _coconut_match_check_3:  #460 (line in Coconut source)
                    name = _coconut_match_set_name_name  #460 (line in Coconut source)
                    x = _coconut_match_set_name_x  #460 (line in Coconut source)
                    if decoders.get(name) is not None:  #461 (line in Coconut source)

                        return _coconut_tail_call_of(T.cast(Decoder, decoders[name]).extract)(x)  #462 (line in Coconut source)
                    else:  #461 (line in Coconut source)
                        _coconut_match_check_3 = False  #460 (line in Coconut source)

            if not _coconut_match_check_3:  #463 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("e" in _coconut_match_kwargs)):  #463 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("e")  #463 (line in Coconut source)
                    _coconut_match_set_name_e = _coconut_match_temp_34  #463 (line in Coconut source)
                    if not _coconut_match_kwargs:  #463 (line in Coconut source)
                        _coconut_match_check_3 = True  #463 (line in Coconut source)
                if _coconut_match_check_3:  #463 (line in Coconut source)
                    e = _coconut_match_set_name_e  #463 (line in Coconut source)

                    return _coconut_tail_call_of(typeError)(expected, e)  #463 (line in Coconut source)


            if _coconut_match_check_3 is False:  #457 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def extract', _coconut_match_args, _coconut_match_kwargs)  #457 (line in Coconut source)




    return Decoder(extract, expected)  #465 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(alternatives)  #451 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #468 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #468 (line in Coconut source)

def function(  #468 (line in Coconut source)
    encoder: Encoder[_coconut_typevar_A_11],  #469 (line in Coconut source)
    argument: Expr,  #470 (line in Coconut source)
    decoder: Decoder[_coconut_typevar_B_2]  #471 (line in Coconut source)
    ) -> Decoder[_coconut.typing.Callable[[_coconut_typevar_A_11], _coconut_typevar_B_2]]:  #472 (line in Coconut source)
    """
    function :: Encoder a -> Decoder b -> Decoder (a -> b)
    -- argument is the type that the function can take, which for an int isn't
    --  only the one that it's written as
    """  #477 (line in Coconut source)
    return Decoder(  #478 (line in Coconut source)
        lambda e: Success(lambda x: _applied(decoder, e, encoder.embed(x))),  #479 (line in Coconut source)
        Pi("_", argument, decoder.expected))  #480 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(function)  #468 (line in Coconut source)


@_coconut_tco  #484 (line in Coconut source)
def _applied(decoder: Decoder[T.Any], func: Expr, x: Expr) -> T.Any:  #484 (line in Coconut source)
    _coconut_case_match_to_2 = typeOf(func)  #485 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #486 (line in Coconut source)
    if TYPE_CHECKING:  #486 (line in Coconut source)
        _coconut_match_set_name_tp = _coconut_sentinel  #486 (line in Coconut source)
        tp = _coconut_sentinel  #486 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_2, Right):  #486 (line in Coconut source)
        _coconut_match_temp_35 = _coconut_match_fields(_coconut_case_match_to_2, Right, 'Right', 1)  # type: _coconut_matched_fields  #486 (line in Coconut source)
        if _coconut_match_temp_35 is not None:  #486 (line in Coconut source)
            _coconut_match_temp_36 = _coconut_match_temp_35[0]  #486 (line in Coconut source)
            if _coconut.isinstance(_coconut_match_temp_36, Pi):  #486 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_fields(_coconut_match_temp_36, Pi, 'Pi', 3)  # type: _coconut_matched_fields  #486 (line in Coconut source)
                if _coconut_match_temp_37 is not None:  #486 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_match_temp_37[1]  #486 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #486 (line in Coconut source)
    if _coconut_case_match_check_2:  #486 (line in Coconut source)
        tp = _coconut_match_set_name_tp  #486 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #486 (line in Coconut source)
        return _coconut_tail_call_of(extracted)(decoder, normalize(App(func, _fitted(tp, x))))  #486 (line in Coconut source)
    return _coconut_tail_call_of(extracted)(decoder, normalize(App(func, x)))  #487 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_applied)  #484 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #490 (line in Coconut source)

def extracted(decoder: Decoder[_coconut_typevar_A_12], e: Expr) -> _coconut_typevar_A_12:  #490 (line in Coconut source)
    """What a decoder gets from an expression, or an ExtractErrors."""  #491 (line in Coconut source)
    _coconut_case_match_to_3 = decoder.extract(e)  #492 (line in Coconut source)
    _coconut_case_match_check_3 = False  # type: _coconut.bool  #493 (line in Coconut source)
    if TYPE_CHECKING:  #493 (line in Coconut source)
        _coconut_case_match_to_3_orig = _coconut_case_match_to_3  #493 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_sentinel  #493 (line in Coconut source)
        x = _coconut_sentinel  #493 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_3, Success):  #493 (line in Coconut source)
        _coconut_match_temp_38 = _coconut_match_fields(_coconut_case_match_to_3, Success, 'Success', 1)  # type: _coconut_matched_fields  #493 (line in Coconut source)
        if _coconut_match_temp_38 is not None:  #493 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_38[0]  #493 (line in Coconut source)
            _coconut_case_match_check_3 = True  #493 (line in Coconut source)
    if _coconut_case_match_check_3:  #493 (line in Coconut source)
        x = _coconut_match_set_name_x  #493 (line in Coconut source)
    if _coconut_case_match_check_3 is True:  #493 (line in Coconut source)
        return x  #494 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #495 (line in Coconut source)
        if TYPE_CHECKING:  #495 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #495 (line in Coconut source)
            _coconut_match_set_name_errors = _coconut_sentinel  #495 (line in Coconut source)
            errors = _coconut_sentinel  #495 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_3, Failure):  #495 (line in Coconut source)
            _coconut_match_temp_39 = _coconut_match_fields(_coconut_case_match_to_3, Failure, 'Failure', 1)  # type: _coconut_matched_fields  #495 (line in Coconut source)
            if _coconut_match_temp_39 is not None:  #495 (line in Coconut source)
                _coconut_match_set_name_errors = _coconut_match_temp_39[0]  #495 (line in Coconut source)
                _coconut_case_match_check_3 = True  #495 (line in Coconut source)
        if _coconut_case_match_check_3:  #495 (line in Coconut source)
            errors = _coconut_match_set_name_errors  #495 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #495 (line in Coconut source)
            raise ExtractErrors(errors)  #496 (line in Coconut source)


    if _coconut_case_match_check_3 is False:  #492 (line in Coconut source)
        if TYPE_CHECKING:  #492 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #492 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_3, _coconut.unhandled_data_type(Success, 1)[0] or Success) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.unhandled_data_type(Failure, 1)[0] or Failure):  #492 (line in Coconut source)
                _coconut.match_already_handled()  #492 (line in Coconut source)
            else:  #492 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_3)  #492 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_3)  #492 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(extracted)  #490 (line in Coconut source)


if TYPE_CHECKING:  #499 (line in Coconut source)
    @_coconut_tco  #499 (line in Coconut source)
    def _fitted(tp: Expr, e: Expr) -> Expr:  #499 (line in Coconut source)
        """An expression with Naturals for its Integers, where its type has them."""  #499 (line in Coconut source)

        _coconut_case_fields_14 = _coconut_match_fields(None, Builtin, 'Builtin', 1)  # type: _coconut_matched_fields  #502 (line in Coconut source)
        _coconut_case_fields_15 = _coconut_match_fields(None, IntegerLit, 'IntegerLit', 1)  # type: _coconut_matched_fields  #502 (line in Coconut source)
        _coconut_case_fields_16 = _coconut_match_fields(None, App, 'App', 2)  # type: _coconut_matched_fields  #506 (line in Coconut source)
        _coconut_case_fields_17 = _coconut_match_fields(None, Builtin, 'Builtin', 1)  # type: _coconut_matched_fields  #506 (line in Coconut source)
        _coconut_case_fields_18 = _coconut_match_fields(None, ListLit, 'ListLit', 2)  # type: _coconut_matched_fields  #506 (line in Coconut source)
        _coconut_case_fields_19 = _coconut_match_fields(None, App, 'App', 2)  # type: _coconut_matched_fields  #509 (line in Coconut source)
        _coconut_case_fields_20 = _coconut_match_fields(None, Builtin, 'Builtin', 1)  # type: _coconut_matched_fields  #509 (line in Coconut source)
        _coconut_case_fields_21 = _coconut_match_fields(None, ListLit, 'ListLit', 2)  # type: _coconut_matched_fields  #509 (line in Coconut source)
        _coconut_case_fields_22 = _coconut_match_fields(None, App, 'App', 2)  # type: _coconut_matched_fields  #510 (line in Coconut source)
        _coconut_case_fields_23 = _coconut_match_fields(None, Builtin, 'Builtin', 1)  # type: _coconut_matched_fields  #510 (line in Coconut source)
        _coconut_case_fields_24 = _coconut_match_fields(None, Some, 'Some', 1)  # type: _coconut_matched_fields  #510 (line in Coconut source)
        _coconut_case_fields_25 = _coconut_match_fields(None, App, 'App', 2)  # type: _coconut_matched_fields  #511 (line in Coconut source)
        _coconut_case_fields_26 = _coconut_match_fields(None, Builtin, 'Builtin', 1)  # type: _coconut_matched_fields  #511 (line in Coconut source)
        _coconut_case_fields_27 = _coconut_match_fields(None, Record, 'Record', 1)  # type: _coconut_matched_fields  #512 (line in Coconut source)
        _coconut_case_fields_28 = _coconut_match_fields(None, RecordLit, 'RecordLit', 1)  # type: _coconut_matched_fields  #512 (line in Coconut source)
        _coconut_case_fields_29 = _coconut_match_fields(None, Union, 'Union', 1)  # type: _coconut_matched_fields  #515 (line in Coconut source)
        _coconut_case_fields_30 = _coconut_match_fields(None, App, 'App', 2)  # type: _coconut_matched_fields  #515 (line in Coconut source)
        _coconut_case_fields_31 = _coconut_match_fields(None, Field, 'Field', 2)  # type: _coconut_matched_fields  #515 (line in Coconut source)
        _coconut_case_fields_32 = _coconut_match_fields(None, Union, 'Union', 1)  # type: _coconut_matched_fields  #518 (line in Coconut source)
        _coconut_case_fields_33 = _coconut_match_fields(None, Field, 'Field', 2)  # type: _coconut_matched_fields  #518 (line in Coconut source)
        if _coconut.isinstance(tp, Builtin) and _coconut.isinstance(e, IntegerLit) and _coconut.bool():  #502 (line in Coconut source)
            _coconut_case_item_7 = _coconut.fields_of(Builtin)(tp)[0]  #502 (line in Coconut source)
            assert _coconut_case_item_7 == "Natural"  #502 (line in Coconut source)
            n = _coconut.fields_of(IntegerLit)(e)[0]  #502 (line in Coconut source)
            if n < 0:  #503 (line in Coconut source)
                raise ExtractErrors([ExtractionError(f"Error: {n} isn't a Natural"),])  #504 (line in Coconut source)
            return NaturalLit(n)  #505 (line in Coconut source)
        if _coconut.isinstance(tp, App) and _coconut.isinstance(e, ListLit) and _coconut.bool():  #506 (line in Coconut source)
            _coconut_case_item_8 = _coconut.fields_of(App)(tp)[0]  #506 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_8, Builtin)  #506 (line in Coconut source)
            _coconut_case_item_9 = _coconut.fields_of(Builtin)(_coconut_case_item_8)[0]  #506 (line in Coconut source)
            assert _coconut_case_item_9 == "List"  #506 (line in Coconut source)
            _coconut_case_item_10 = _coconut.fields_of(ListLit)(e)[0]  #506 (line in Coconut source)
            assert _coconut_case_item_10 is None  #506 (line in Coconut source)
            _coconut_case_tp_0 = _coconut.fields_of(App)(tp)[1]  #506 (line in Coconut source)
            items = _coconut.fields_of(ListLit)(e)[1]  #506 (line in Coconut source)
            return ListLit(  #506 (line in Coconut source)
                None, tuple((_fitted(_coconut_case_tp_0, x) for x in items)))  #507 (line in Coconut source)
        if _coconut.isinstance(tp, App) and _coconut.isinstance(e, ListLit) and _coconut.bool():  #509 (line in Coconut source)
            _coconut_case_item_11 = _coconut.fields_of(App)(tp)[0]  #509 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_11, Builtin)  #509 (line in Coconut source)
            _coconut_case_item_12 = _coconut.fields_of(Builtin)(_coconut_case_item_11)[0]  #509 (line in Coconut source)
            assert _coconut_case_item_12 == "List"  #509 (line in Coconut source)
            _coconut_case_tp_1 = tp  #509 (line in Coconut source)
            return ListLit(_coconut_case_tp_1, ())  #509 (line in Coconut source)
        if _coconut.isinstance(tp, App) and _coconut.isinstance(e, Some) and _coconut.bool():  #510 (line in Coconut source)
            _coconut_case_item_13 = _coconut.fields_of(App)(tp)[0]  #510 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_13, Builtin)  #510 (line in Coconut source)
            _coconut_case_item_14 = _coconut.fields_of(Builtin)(_coconut_case_item_13)[0]  #510 (line in Coconut source)
            assert _coconut_case_item_14 == "Optional"  #510 (line in Coconut source)
            _coconut_case_tp_2 = _coconut.fields_of(App)(tp)[1]  #510 (line in Coconut source)
            _coconut_case_x_0 = _coconut.fields_of(Some)(e)[0]  #510 (line in Coconut source)
            return Some(_fitted(_coconut_case_tp_2, _coconut_case_x_0))  #510 (line in Coconut source)
        if _coconut.isinstance(tp, App) and _coconut.bool():  #511 (line in Coconut source)
            _coconut_case_item_15 = _coconut.fields_of(App)(tp)[0]  #511 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_15, Builtin)  #511 (line in Coconut source)
            _coconut_case_item_16 = _coconut.fields_of(Builtin)(_coconut_case_item_15)[0]  #511 (line in Coconut source)
            assert _coconut_case_item_16 == "Optional"  #511 (line in Coconut source)
            _coconut_case_tp_3 = _coconut.fields_of(App)(tp)[1]  #511 (line in Coconut source)
            return App(Builtin("None"), _coconut_case_tp_3)  #511 (line in Coconut source)
        if _coconut.isinstance(tp, Record) and _coconut.isinstance(e, RecordLit):  #512 (line in Coconut source)
            _coconut_case_types_0 = _coconut.fields_of(Record)(tp)[0]  #512 (line in Coconut source)
            xs = _coconut.fields_of(RecordLit)(e)[0]  #512 (line in Coconut source)
            return RecordLit(  #512 (line in Coconut source)
                {name: _fitted(_coconut_case_types_0[name], x) for name, x in xs.items()})  #513 (line in Coconut source)
        if _coconut.isinstance(tp, Union) and _coconut.isinstance(e, App) and _coconut.bool():  #515 (line in Coconut source)
            _coconut_case_tp_4 = _coconut_case_types_1 = _coconut_sentinel  #515 (line in Coconut source)
            _coconut_case_item_17 = _coconut.fields_of(App)(e)[0]  #515 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_17, Field)  #515 (line in Coconut source)
            _coconut_case_name_2 = _coconut.fields_of(Field)(_coconut_case_item_17)[1]  #515 (line in Coconut source)
            _coconut_case_x_1 = _coconut.fields_of(App)(e)[1]  #515 (line in Coconut source)
            return App(Field(_coconut_case_tp_4, _coconut_case_name_2)  #515 (line in Coconut source)
                , _fitted(T.cast(Expr, _coconut_case_types_1[_coconut_case_name_2]), _coconut_case_x_1))  #516 (line in Coconut source)
        if _coconut.isinstance(tp, Union) and _coconut.isinstance(e, Field):  #518 (line in Coconut source)
            _coconut_case_tp_5 = _coconut_sentinel  #518 (line in Coconut source)
            _coconut_case_name_3 = _coconut.fields_of(Field)(e)[1]  #518 (line in Coconut source)
            return Field(_coconut_case_tp_5, _coconut_case_name_3)  #518 (line in Coconut source)
        _coconut_case_e_1 = _coconut_sentinel  #519 (line in Coconut source)
        return _coconut_case_e_1  #519 (line in Coconut source)


# Records and unions, a field at a time:


else:  #499 (line in Coconut source)
    @_coconut_tco  #499 (line in Coconut source)
    @_coconut_match_params('0 tp, e', {"tp": 'Expr', "e": 'Expr', "return": 'Expr'})  #499 (line in Coconut source)
    def _fitted(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #499 (line in Coconut source)
        """An expression with Naturals for its Integers, where its type has them."""  #499 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #499 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #499 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #499 (line in Coconut source)
        if not _coconut_match_check_4:  #502 (line in Coconut source)
            if _coconut_match_args_len == 2:  #502 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[0]  #502 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_args[1]  #502 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_40, Builtin)) and (_coconut.isinstance(_coconut_match_temp_41, IntegerLit)):  #502 (line in Coconut source)
                    _coconut_match_temp_42 = _coconut_match_fields(_coconut_match_temp_40, Builtin, 'Builtin', 1)  # type: _coconut_matched_fields  #502 (line in Coconut source)
                    _coconut_match_temp_43 = _coconut_match_fields(_coconut_match_temp_41, IntegerLit, 'IntegerLit', 1)  # type: _coconut_matched_fields  #502 (line in Coconut source)
                    if (_coconut_match_temp_42 is not None) and (_coconut_match_temp_42[0] == "Natural") and (_coconut_match_temp_43 is not None):  #502 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_43[0]  #502 (line in Coconut source)
                        if not _coconut_match_kwargs:  #502 (line in Coconut source)
                            _coconut_match_check_4 = True  #502 (line in Coconut source)
            if _coconut_match_check_4:  #502 (line in Coconut source)
                n = _coconut_match_set_name_n  #502 (line in Coconut source)

                if n < 0:  #503 (line in Coconut source)
                    raise ExtractErrors([ExtractionError(f"Error: {n} isn't a Natural"),])  #504 (line in Coconut source)
                return _coconut_tail_call_of(NaturalLit)(n)  #505 (line in Coconut source)

        if not _coconut_match_check_4:  #506 (line in Coconut source)
            if _coconut_match_args_len == 2:  #506 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_match_args[0]  #506 (line in Coconut source)
                _coconut_match_temp_45 = _coconut_match_args[1]  #506 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_44, App)) and (_coconut.isinstance(_coconut_match_temp_45, ListLit)):  #506 (line in Coconut source)
                    _coconut_match_temp_46 = _coconut_match_fields(_coconut_match_temp_44, App, 'App', 2)  # type: _coconut_matched_fields  #506 (line in Coconut source)
                    _coconut_match_temp_47 = _coconut_match_fields(_coconut_match_temp_45, ListLit, 'ListLit', 2)  # type: _coconut_matched_fields  #506 (line in Coconut source)
                    if (_coconut_match_temp_46 is not None) and (_coconut_match_temp_47 is not None) and (_coconut_match_temp_47[0] is None):  #506 (line in Coconut source)
                        _coconut_match_temp_48 = _coconut_match_temp_46[0]  #506 (line in Coconut source)
                        _coconut_match_set_name_tp = _coconut_match_temp_46[1]  #506 (line in Coconut source)
                        _coconut_match_set_name_items = _coconut_match_temp_47[1]  #506 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_48, Builtin):  #506 (line in Coconut source)
                            _coconut_match_temp_49 = _coconut_match_fields(_coconut_match_temp_48, Builtin, 'Builtin', 1)  # type: _coconut_matched_fields  #506 (line in Coconut source)
                            if (_coconut_match_temp_49 is not None) and (_coconut_match_temp_49[0] == "List"):  #506 (line in Coconut source)
                                if not _coconut_match_kwargs:  #506 (line in Coconut source)
                                    _coconut_match_check_4 = True  #506 (line in Coconut source)
            if _coconut_match_check_4:  #506 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #506 (line in Coconut source)
                items = _coconut_match_set_name_items  #506 (line in Coconut source)

                return _coconut_tail_call_of(ListLit)(  #506 (line in Coconut source)
                    None, tuple((_fitted(tp, x) for x in items)))  #507 (line in Coconut source)

        if not _coconut_match_check_4:  #509 (line in Coconut source)
            if not TYPE_CHECKING:  #509 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[0], App)) if _coconut_match_args_len == 2 else False  #509 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #509 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("tp" not in _coconut_match_kwargs):  #509 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_match_args[0]  #509 (line in Coconut source)
                    _coconut_match_temp_50 = _coconut_match_args[0]  #509 (line in Coconut source)
                    _coconut_match_temp_51 = _coconut_match_args[1]  #509 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_temp_50, App)) and (_coconut.isinstance(_coconut_match_temp_51, ListLit)):  #509 (line in Coconut source)
                        _coconut_match_temp_52 = _coconut_match_fields(_coconut_match_temp_50, App, 'App', 2)  # type: _coconut_matched_fields  #509 (line in Coconut source)
                        _coconut_match_temp_53 = _coconut_match_fields(_coconut_match_temp_51, ListLit, 'ListLit', 2)  # type: _coconut_matched_fields  #509 (line in Coconut source)
                        if (_coconut_match_temp_52 is not None) and (_coconut_match_temp_53 is not None):  #509 (line in Coconut source)
                            _coconut_match_temp_54 = _coconut_match_temp_52[0]  #509 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_54, Builtin):  #509 (line in Coconut source)
                                _coconut_match_temp_55 = _coconut_match_fields(_coconut_match_temp_54, Builtin, 'Builtin', 1)  # type: _coconut_matched_fields  #509 (line in Coconut source)
                                if (_coconut_match_temp_55 is not None) and (_coconut_match_temp_55[0] == "List"):  #509 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #509 (line in Coconut source)
                                        _coconut_match_check_4 = True  #509 (line in Coconut source)
                if _coconut_match_check_4:  #509 (line in Coconut source)
                    tp = _coconut_match_set_name_tp  #509 (line in Coconut source)

                    return _coconut_tail_call_of(ListLit)(tp, ())  #509 (line in Coconut source)

        if not _coconut_match_check_4:  #510 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #510 (line in Coconut source)
                if _coconut_match_args_len == 2:  #510 (line in Coconut source)
                    _coconut_match_temp_56 = _coconut_match_args[0]  #510 (line in Coconut source)
                    _coconut_match_temp_57 = _coconut_match_args[1]  #510 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_temp_56, App)) and (_coconut.isinstance(_coconut_match_temp_57, Some)):  #510 (line in Coconut source)
                        _coconut_match_temp_58 = _coconut_match_fields(_coconut_match_temp_56, App, 'App', 2)  # type: _coconut_matched_fields  #510 (line in Coconut source)
                        _coconut_match_temp_59 = _coconut_match_fields(_coconut_match_temp_57, Some, 'Some', 1)  # type: _coconut_matched_fields  #510 (line in Coconut source)
                        if (_coconut_match_temp_58 is not None) and (_coconut_match_temp_59 is not None):  #510 (line in Coconut source)
                            _coconut_match_temp_60 = _coconut_match_temp_58[0]  #510 (line in Coconut source)
                            _coconut_match_set_name_tp = _coconut_match_temp_58[1]  #510 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_59[0]  #510 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_60, Builtin):  #510 (line in Coconut source)
                                _coconut_match_temp_61 = _coconut_match_fields(_coconut_match_temp_60, Builtin, 'Builtin', 1)  # type: _coconut_matched_fields  #510 (line in Coconut source)
                                if (_coconut_match_temp_61 is not None) and (_coconut_match_temp_61[0] == "Optional"):  #510 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #510 (line in Coconut source)
                                        _coconut_match_check_4 = True  #510 (line in Coconut source)
                if _coconut_match_check_4:  #510 (line in Coconut source)
                    tp = _coconut_match_set_name_tp  #510 (line in Coconut source)
                    x = _coconut_match_set_name_x  #510 (line in Coconut source)

                    return _coconut_tail_call_of(Some)(_fitted(tp, x))  #510 (line in Coconut source)

        if not _coconut_match_check_4:  #511 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #511 (line in Coconut source)
                if _coconut_match_args_len == 2:  #511 (line in Coconut source)
                    _coconut_match_temp_62 = _coconut_match_args[0]  #511 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_62, App):  #511 (line in Coconut source)
                        _coconut_match_temp_63 = _coconut_match_fields(_coconut_match_temp_62, App, 'App', 2)  # type: _coconut_matched_fields  #511 (line in Coconut source)
                        if _coconut_match_temp_63 is not None:  #511 (line in Coconut source)
                            _coconut_match_temp_64 = _coconut_match_temp_63[0]  #511 (line in Coconut source)
                            _coconut_match_set_name_tp = _coconut_match_temp_63[1]  #511 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_64, Builtin):  #511 (line in Coconut source)
                                _coconut_match_temp_65 = _coconut_match_fields(_coconut_match_temp_64, Builtin, 'Builtin', 1)  # type: _coconut_matched_fields  #511 (line in Coconut source)
                                if (_coconut_match_temp_65 is not None) and (_coconut_match_temp_65[0] == "Optional"):  #511 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #511 (line in Coconut source)
                                        _coconut_match_check_4 = True  #511 (line in Coconut source)
                if _coconut_match_check_4:  #511 (line in Coconut source)
                    tp = _coconut_match_set_name_tp  #511 (line in Coconut source)

                    return _coconut_tail_call_of(App)(Builtin("None"), tp)  #511 (line in Coconut source)

        if not _coconut_match_check_4:  #512 (line in Coconut source)
            if _coconut_match_args_len == 2:  #512 (line in Coconut source)
                _coconut_match_temp_66 = _coconut_match_args[0]  #512 (line in Coconut source)
                _coconut_match_temp_67 = _coconut_match_args[1]  #512 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_66, Record)) and (_coconut.isinstance(_coconut_match_temp_67, RecordLit)):  #512 (line in Coconut source)
                    _coconut_match_temp_68 = _coconut_match_fields(_coconut_match_temp_66, Record, 'Record', 1)  # type: _coconut_matched_fields  #512 (line in Coconut source)
                    _coconut_match_temp_69 = _coconut_match_fields(_coconut_match_temp_67, RecordLit, 'RecordLit', 1)  # type: _coconut_matched_fields  #512 (line in Coconut source)
                    if (_coconut_match_temp_68 is not None) and (_coconut_match_temp_69 is not None):  #512 (line in Coconut source)
                        _coconut_match_set_name_types = _coconut_match_temp_68[0]  #512 (line in Coconut source)
                        _coconut_match_set_name_xs = _coconut_match_temp_69[0]  #512 (line in Coconut source)
                        if not _coconut_match_kwargs:  #512 (line in Coconut source)
                            _coconut_match_check_4 = True  #512 (line in Coconut source)
            if _coconut_match_check_4:  #512 (line in Coconut source)
                types = _coconut_match_set_name_types  #512 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #512 (line in Coconut source)

                return _coconut_tail_call_of(RecordLit)(  #512 (line in Coconut source)
                    {name: _fitted(types[name], x) for name, x in xs.items()})  #513 (line in Coconut source)

        if not _coconut_match_check_4:  #515 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("tp" not in _coconut_match_kwargs):  #515 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_args[0]  #515 (line in Coconut source)
                _coconut_match_temp_70 = _coconut_match_args[0]  #515 (line in Coconut source)
                _coconut_match_temp_71 = _coconut_match_args[1]  #515 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_70, Union)) and (_coconut.isinstance(_coconut_match_temp_71, App)):  #515 (line in Coconut source)
                    _coconut_match_temp_72 = _coconut_match_fields(_coconut_match_temp_70, Union, 'Union', 1)  # type: _coconut_matched_fields  #515 (line in Coconut source)
                    _coconut_match_temp_73 = _coconut_match_fields(_coconut_match_temp_71, App, 'App', 2)  # type: _coconut_matched_fields  #515 (line in Coconut source)
                    if (_coconut_match_temp_72 is not None) and (_coconut_match_temp_73 is not None):  #515 (line in Coconut source)
                        _coconut_match_set_name_types = _coconut_match_temp_72[0]  #515 (line in Coconut source)
                        _coconut_match_temp_74 = _coconut_match_temp_73[0]  #515 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_73[1]  #515 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_74, Field):  #515 (line in Coconut source)
                            _coconut_match_temp_75 = _coconut_match_fields(_coconut_match_temp_74, Field, 'Field', 2)  # type: _coconut_matched_fields  #515 (line in Coconut source)
                            if _coconut_match_temp_75 is not None:  #515 (line in Coconut source)
                                _coconut_match_set_name_name = _coconut_match_temp_75[1]  #515 (line in Coconut source)
                                if not _coconut_match_kwargs:  #515 (line in Coconut source)
                                    _coconut_match_check_4 = True  #515 (line in Coconut source)
            if _coconut_match_check_4:  #515 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #515 (line in Coconut source)
                types = _coconut_match_set_name_types  #515 (line in Coconut source)
                name = _coconut_match_set_name_name  #515 (line in Coconut source)
                x = _coconut_match_set_name_x  #515 (line in Coconut source)

                return _coconut_tail_call_of(App)(  #515 (line in Coconut source)
                    Field(tp, name), _fitted(T.cast(Expr, types[name]), x))  #516 (line in Coconut source)

        if not _coconut_match_check_4:  #518 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("tp" not in _coconut_match_kwargs):  #518 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_args[0]  #518 (line in Coconut source)
                _coconut_match_temp_76 = _coconut_match_args[0]  #518 (line in Coconut source)
                _coconut_match_temp_77 = _coconut_match_args[1]  #518 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_76, Union)) and (_coconut.isinstance(_coconut_match_temp_77, Field)):  #518 (line in Coconut source)
                    _coconut_match_temp_78 = _coconut_match_fields(_coconut_match_temp_76, Union, 'Union', 1)  # type: _coconut_matched_fields  #518 (line in Coconut source)
                    _coconut_match_temp_79 = _coconut_match_fields(_coconut_match_temp_77, Field, 'Field', 2)  # type: _coconut_matched_fields  #518 (line in Coconut source)
                    if (_coconut_match_temp_78 is not None) and (_coconut_match_temp_79 is not None):  #518 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_79[1]  #518 (line in Coconut source)
                        if not _coconut_match_kwargs:  #518 (line in Coconut source)
                            _coconut_match_check_4 = True  #518 (line in Coconut source)
            if _coconut_match_check_4:  #518 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #518 (line in Coconut source)
                name = _coconut_match_set_name_name  #518 (line in Coconut source)

                return _coconut_tail_call_of(Field)(tp, name)  #518 (line in Coconut source)

        if not _coconut_match_check_4:  #519 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("e" in _coconut_match_kwargs)):  #519 (line in Coconut source)
                _coconut_match_temp_80 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("e")  #519 (line in Coconut source)
                _coconut_match_set_name_e = _coconut_match_temp_80  #519 (line in Coconut source)
                if not _coconut_match_kwargs:  #519 (line in Coconut source)
                    _coconut_match_check_4 = True  #519 (line in Coconut source)
            if _coconut_match_check_4:  #519 (line in Coconut source)
                e = _coconut_match_set_name_e  #519 (line in Coconut source)

                return e  #519 (line in Coconut source)






        if _coconut_match_check_4 is False:  #499 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _fitted', _coconut_match_args, _coconut_match_kwargs)  #499 (line in Coconut source)




_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #525 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #536 (line in Coconut source)
_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #538 (line in Coconut source)
if TYPE_CHECKING:  #525 (line in Coconut source)
    class _coconut_data_fields_RecordDecoder(_coconut.typing.Tuple['T.Mapping[str, Decoder[T.Any]]', '_coconut.typing.Callable[[T.Mapping[str, T.Any]], _coconut_typevar_A_13]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_13]):  #525 (line in Coconut source)
        __match_args__ = ('decoders', 'make')  #525 (line in Coconut source)
        def __new__(cls,  #525 (line in Coconut source)
            decoders: 'T.Mapping[str, Decoder[T.Any]]',  #526 (line in Coconut source)
            make: '_coconut.typing.Callable[[T.Mapping[str, T.Any]], _coconut_typevar_A_13]'):  #527 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #525 (line in Coconut source)
        @_coconut.property  #525 (line in Coconut source)
        def decoders(self) -> 'T.Mapping[str, Decoder[T.Any]]':  #525 (line in Coconut source)
            raise _coconut.NotImplementedError()  #525 (line in Coconut source)
        @_coconut.property  #525 (line in Coconut source)
        def make(self) -> '_coconut.typing.Callable[[T.Mapping[str, T.Any]], _coconut_typevar_A_13]':  #525 (line in Coconut source)
            raise _coconut.NotImplementedError()  #525 (line in Coconut source)
else:  #525 (line in Coconut source)
    class _coconut_data_fields_RecordDecoder(_coconut.typing.NamedTuple("RecordDecoder", [("decoders", 'T.Mapping[str, Decoder[T.Any]]'), ("make", '_coconut.typing.Callable[[T.Mapping[str, T.Any]], _coconut_typevar_A_13]')]), _coconut.typing.Generic[_coconut_typevar_A_13]):  #525 (line in Coconut source)
        __slots__ = ()  #525 (line in Coconut source)
class RecordDecoder(_coconut_data_fields_RecordDecoder[_coconut_typevar_A_13], _coconut.typing.Generic[_coconut_typevar_A_13]):  #525 (line in Coconut source)
    """
    newtype RecordDecoder a
    -- an Applicative of fields, which record makes a Decoder from:

        record(liftA2(Server, field("host", strictText), field("port", natural)))
    """  #534 (line in Coconut source)
    __slots__ = ()  #525 (line in Coconut source)
    _coconut_is_data = True  #525 (line in Coconut source)
    __match_args__ = ('decoders', 'make')  #525 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #525 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #525 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #525 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #525 (line in Coconut source)
    def __eq__(self, other):  #525 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #525 (line in Coconut source)
    def __hash__(self):  #525 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #525 (line in Coconut source)
    if not TYPE_CHECKING:  #525 (line in Coconut source)
        decoders: T.Mapping[str, Decoder[T.Any]]  #525 (line in Coconut source)
        make: _coconut.typing.Callable[[T.Mapping[str, T.Any]], _coconut_typevar_A_13]  #525 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #525 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #525 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #525 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #525 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #525 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (decoders, make,) = _coconut.data_field_getters(2)  #525 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #525 (line in Coconut source)

    @staticmethod  #535 (line in Coconut source)
    def __pure__(x: _coconut_typevar_B_3) -> RecordDecoder[_coconut_typevar_B_3]:  #536 (line in Coconut source)
        return RecordDecoder({}, const(x))  #536 (line in Coconut source)


    def __fmap__(  #538 (line in Coconut source)
        self, func: _coconut.typing.Callable[[_coconut_typevar_A_13], _coconut_typevar_B_4]) -> RecordDecoder[_coconut_typevar_B_4]:  #539 (line in Coconut source)
        return RecordDecoder(  #538 (line in Coconut source)
            self.decoders, _coconut_base_compose(self.make, (func, 0, False)))  #539 (line in Coconut source)


    def __ap__(  #542 (line in Coconut source)
        self,  #543 (line in Coconut source)
        other: RecordDecoder[T.Any]  #544 (line in Coconut source)
        ) -> RecordDecoder[T.Any]:  #545 (line in Coconut source)
        return RecordDecoder(  #545 (line in Coconut source)
            {**self.decoders, **other.decoders},  #546 (line in Coconut source)
            lambda xs: T.cast(T.Any, self.make(xs))(other.make(xs)))  #547 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('decoders', 'make'))  #542 (line in Coconut source)

_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #551 (line in Coconut source)

def field(name: str, decoder: Decoder[_coconut_typevar_A_14]) -> RecordDecoder[_coconut_typevar_A_14]:  #551 (line in Coconut source)
    """
    field :: Text -> Decoder a -> RecordDecoder a
    """  #554 (line in Coconut source)
    return RecordDecoder({name: decoder}, _coconut.operator.itemgetter((name)))  #555 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(field)  #551 (line in Coconut source)


_coconut_typevar_A_15 = _coconut.typing.TypeVar("_coconut_typevar_A_15", infer_variance=True)  #558 (line in Coconut source)

@_coconut_tco  #561 (line in Coconut source)
def record(decoder: RecordDecoder[_coconut_typevar_A_15]) -> Decoder[_coconut_typevar_A_15]:  #558 (line in Coconut source)
    """
    record :: RecordDecoder a -> Decoder a
    """  #561 (line in Coconut source)
    return _coconut_tail_call_of(fields)(decoder.decoders, lambda xs: decoder.make(dict(zip(decoder.decoders, xs))))  #562 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(record)  #558 (line in Coconut source)


_coconut_typevar_A_16 = _coconut.typing.TypeVar("_coconut_typevar_A_16", infer_variance=True)  #565 (line in Coconut source)
_coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  # type: ignore  #575 (line in Coconut source)
_coconut_typevar_B_6 = _coconut.typing.TypeVar("_coconut_typevar_B_6", infer_variance=True)  #577 (line in Coconut source)
if TYPE_CHECKING:  #565 (line in Coconut source)
    class _coconut_data_fields_UnionDecoder(_coconut.typing.Tuple['T.Mapping[str, Decoder[_coconut_typevar_A_16]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_16]):  #565 (line in Coconut source)
        __match_args__ = ('decoders',)  #565 (line in Coconut source)
        def __new__(cls, decoders: 'T.Mapping[str, Decoder[_coconut_typevar_A_16]]'):  #565 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #565 (line in Coconut source)
        @_coconut.property  #565 (line in Coconut source)
        def decoders(self) -> 'T.Mapping[str, Decoder[_coconut_typevar_A_16]]':  #565 (line in Coconut source)
            raise _coconut.NotImplementedError()  #565 (line in Coconut source)
else:  #565 (line in Coconut source)
    class _coconut_data_fields_UnionDecoder(_coconut.typing.NamedTuple("UnionDecoder", [("decoders", 'T.Mapping[str, Decoder[_coconut_typevar_A_16]]')]), _coconut.typing.Generic[_coconut_typevar_A_16]):  #565 (line in Coconut source)
        __slots__ = ()  #565 (line in Coconut source)
class UnionDecoder(_coconut_data_fields_UnionDecoder[_coconut_typevar_A_16], _coconut.typing.Generic[_coconut_typevar_A_16]):  #565 (line in Coconut source)
    """
    newtype UnionDecoder a
    -- a Monoid of alternatives, which union makes a Decoder from:

        union_(constructor("Left", strictText.__fmap__(Left)) <> constructor("Right", natural.__fmap__(Right)))
    """  #571 (line in Coconut source)
    __slots__ = ()  #565 (line in Coconut source)
    _coconut_is_data = True  #565 (line in Coconut source)
    __match_args__ = ('decoders',)  #565 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #565 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #565 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #565 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #565 (line in Coconut source)
    def __eq__(self, other):  #565 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #565 (line in Coconut source)
    def __hash__(self):  #565 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #565 (line in Coconut source)
    if not TYPE_CHECKING:  #565 (line in Coconut source)
        decoders: T.Mapping[str, Decoder[_coconut_typevar_A_16]]  #565 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #565 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #565 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #565 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #565 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #565 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (decoders,) = _coconut.data_field_getters(1)  #565 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #565 (line in Coconut source)

    @staticmethod  #572 (line in Coconut source)
    def __mempty__() -> UnionDecoder[T.Any]:  #573 (line in Coconut source)
        return UnionDecoder({})  #573 (line in Coconut source)


    def __mappend__(self, other: UnionDecoder[_coconut_typevar_B_5]) -> UnionDecoder[_coconut.typing.Union[_coconut_typevar_A_16, _coconut_typevar_B_5]]:  # type: ignore  #575 (line in Coconut source)
        return UnionDecoder({**other.decoders, **self.decoders})  # type: ignore  #575 (line in Coconut source)


    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_16], _coconut_typevar_B_6]) -> UnionDecoder[_coconut_typevar_B_6]:  #577 (line in Coconut source)
        return UnionDecoder(  #578 (line in Coconut source)
            {name: decoder.__fmap__(func) for name, decoder in self.decoders.items()})  #579 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('decoders',))  #578 (line in Coconut source)

_coconut_typevar_A_17 = _coconut.typing.TypeVar("_coconut_typevar_A_17", infer_variance=True)  #583 (line in Coconut source)

def constructor(name: str, decoder: Decoder[_coconut_typevar_A_17]) -> UnionDecoder[_coconut_typevar_A_17]:  #583 (line in Coconut source)
    """
    constructor :: Text -> Decoder a -> UnionDecoder a
    -- an alternative (which doesn't have a value if it's a unit)
    """  #587 (line in Coconut source)
    return UnionDecoder({name: decoder})  #588 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(constructor)  #583 (line in Coconut source)


_coconut_typevar_A_18 = _coconut.typing.TypeVar("_coconut_typevar_A_18", infer_variance=True)  #591 (line in Coconut source)

def union_(decoder: UnionDecoder[_coconut_typevar_A_18]) -> Decoder[_coconut_typevar_A_18]:  #591 (line in Coconut source)
    """
    union :: UnionDecoder a -> Decoder a
    """  #594 (line in Coconut source)
    empties = [  #595 (line in Coconut source)
        name for name, inner in decoder.decoders.items() if inner.expected == Record({})]  #596 (line in Coconut source)
    whole = alternatives({  #598 (line in Coconut source)
            name: None if name in empties else inner  #600 (line in Coconut source)
            for name, inner in decoder.decoders.items()})  #601 (line in Coconut source)

    if TYPE_CHECKING:  #605 (line in Coconut source)
        @_coconut_tco  #605 (line in Coconut source)
        def extract(e: Expr) -> Extractor[_coconut_typevar_A_18]:  #605 (line in Coconut source)

            _coconut_case_fields_34 = _coconut_match_fields(None, Field, 'Field', 2)  # type: _coconut_matched_fields  #607 (line in Coconut source)
            _coconut_case_fields_35 = _coconut_match_fields(None, Union, 'Union', 1)  # type: _coconut_matched_fields  #607 (line in Coconut source)
            if _coconut.isinstance(e, Field) and _coconut.bool():  #607 (line in Coconut source)
                _coconut_case_item_18 = _coconut.fields_of(Field)(e)[0]  #607 (line in Coconut source)
                assert _coconut.isinstance(_coconut_case_item_18, Union)  #607 (line in Coconut source)
                name = _coconut.fields_of(Field)(e)[1]  #607 (line in Coconut source)
                if name in empties:  #607 (line in Coconut source)
                    return decoder.decoders[name].extract(  #607 (line in Coconut source)
                        RecordLit({}))  #608 (line in Coconut source)
            return whole.extract(e)  #610 (line in Coconut source)

    else:  #605 (line in Coconut source)
        @_coconut_tco  #605 (line in Coconut source)
        @_coconut_match_params('0 e', {"e": 'Expr', "return": 'Extractor[_coconut_typevar_A_18]'}, closure={"Expr": lambda: Expr, "Extractor": lambda: Extractor, "_coconut_typevar_A_18": lambda: _coconut_typevar_A_18})  #605 (line in Coconut source)
        def extract(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #605 (line in Coconut source)

            _coconut_match_check_5 = False  # type: _coconut.bool  #605 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #605 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #605 (line in Coconut source)
            if not _coconut_match_check_5:  #607 (line in Coconut source)
                if _coconut_match_args_len == 1:  #607 (line in Coconut source)
                    _coconut_match_temp_81 = _coconut_match_args[0]  #607 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_81, Field):  #607 (line in Coconut source)
                        _coconut_match_temp_82 = _coconut_match_fields(_coconut_match_temp_81, Field, 'Field', 2)  # type: _coconut_matched_fields  #607 (line in Coconut source)
                        if _coconut_match_temp_82 is not None:  #607 (line in Coconut source)
                            _coconut_match_temp_83 = _coconut_match_temp_82[0]  #607 (line in Coconut source)
                            _coconut_match_set_name_name = _coconut_match_temp_82[1]  #607 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_83, Union):  #607 (line in Coconut source)
                                _coconut_match_temp_84 = _coconut_match_fields(_coconut_match_temp_83, Union, 'Union', 1)  # type: _coconut_matched_fields  #607 (line in Coconut source)
                                if _coconut_match_temp_84 is not None:  #607 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #607 (line in Coconut source)
                                        _coconut_match_check_5 = True  #607 (line in Coconut source)
                if _coconut_match_check_5:  #607 (line in Coconut source)
                    name = _coconut_match_set_name_name  #607 (line in Coconut source)
                    if name in empties:  #607 (line in Coconut source)

                        return _coconut_tail_call_of(decoder.decoders[name].extract)(  #607 (line in Coconut source)
                            RecordLit({}))  #608 (line in Coconut source)
                    else:  #607 (line in Coconut source)
                        _coconut_match_check_5 = False  #607 (line in Coconut source)

            if not _coconut_match_check_5:  #610 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("e" in _coconut_match_kwargs)):  #610 (line in Coconut source)
                    _coconut_match_temp_85 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("e")  #610 (line in Coconut source)
                    _coconut_match_set_name_e = _coconut_match_temp_85  #610 (line in Coconut source)
                    if not _coconut_match_kwargs:  #610 (line in Coconut source)
                        _coconut_match_check_5 = True  #610 (line in Coconut source)
                if _coconut_match_check_5:  #610 (line in Coconut source)
                    e = _coconut_match_set_name_e  #610 (line in Coconut source)

                    return _coconut_tail_call_of(whole.extract)(e)  #610 (line in Coconut source)


            if _coconut_match_check_5 is False:  #605 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def extract', _coconut_match_args, _coconut_match_kwargs)  #605 (line in Coconut source)




    return Decoder(extract, whole.expected)  #612 (line in Coconut source)


# Encoders:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(union_)  #591 (line in Coconut source)


def _encoder(  #618 (line in Coconut source)
    embed: _coconut.typing.Callable[[T.Any], Expr],  #619 (line in Coconut source)
    declared: Expr  #620 (line in Coconut source)
    ) -> Encoder[T.Any]:  #621 (line in Coconut source)
    return Encoder(embed, declared)  #621 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_encoder)  #618 (line in Coconut source)


@_coconut_tco  #624 (line in Coconut source)
def _written_time(t: TimeOfDay) -> Expr:  #624 (line in Coconut source)
    _coconut_where_digits_0 = f"{int(_Fraction(t.todSec) % 1 * 10**12):012}"  #627 (line in Coconut source)


    return _coconut_tail_call_of(TimeLiteral)(  #624 (line in Coconut source)
        t.todHour, t.todMin, int(t.todSec // 1), _coconut_where_digits_0.rstrip("0"))  #625 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_written_time)  #624 (line in Coconut source)


def _encoded_list(inner: Encoder[T.Any]) -> Encoder[T.Any]:  #630 (line in Coconut source)
    declared = App(D.List, inner.declared)  #631 (line in Coconut source)
    return Encoder(  #632 (line in Coconut source)
        lambda xs: (lambda found: ListLit(None if found else declared, found))(  #633 (line in Coconut source)
            tuple(map(inner.embed, xs))),  #634 (line in Coconut source)
        declared)  #636 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_encoded_list)  #630 (line in Coconut source)


def _encoded_maybe(inner: Encoder[T.Any]) -> Encoder[T.Any]:  #640 (line in Coconut source)
    return Encoder(  #640 (line in Coconut source)
        _coconut_partial(maybe, App(Builtin("None"), inner.declared), _coconut_base_compose(inner.embed, (Some, 0, False))),  #641 (line in Coconut source)
        App(D.Optional, inner.declared))  #642 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_encoded_maybe)  #640 (line in Coconut source)


def _encoded_fields(  #646 (line in Coconut source)
    encoders: T.Mapping[str, Encoder[T.Any]],  #647 (line in Coconut source)
    split: _coconut.typing.Callable[[T.Any], _coconut.typing.Iterable[T.Any]]  #648 (line in Coconut source)
    ) -> Encoder[T.Any]:  #649 (line in Coconut source)
    """An encoder of a record, from an encoder for each field, and what gives all of the values."""  #650 (line in Coconut source)
    return Encoder(  #651 (line in Coconut source)
        lambda x: RecordLit({  #652 (line in Coconut source)
                name: encoder.embed(y)  #654 (line in Coconut source)
                for (name, encoder), y in zip(encoders.items(), split(x))}),  #655 (line in Coconut source)
        Record({name: encoder.declared for name, encoder in encoders.items()}))  #658 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_encoded_fields)  #646 (line in Coconut source)


def _encoded_alternatives(  #662 (line in Coconut source)
    encoders: T.Mapping[str, _coconut.typing.Optional[Encoder[T.Any]]],  #663 (line in Coconut source)
    split: _coconut.typing.Callable[[T.Any], (_coconut.typing.Tuple[str, T.Any])]  #664 (line in Coconut source)
    ) -> Encoder[T.Any]:  #665 (line in Coconut source)
    """An encoder of a union, from an encoder for each alternative, and what gives a value's name, and what's in it."""  #666 (line in Coconut source)
    declared = Union({  #667 (line in Coconut source)
            name: encoder.declared if encoder is not None else None  #669 (line in Coconut source)
            for name, encoder in encoders.items()})  #670 (line in Coconut source)

    @_coconut_tco  #674 (line in Coconut source)
    def embed(x: T.Any) -> Expr:  #674 (line in Coconut source)
        name, value = split(x)  #675 (line in Coconut source)
        encoder = encoders[name]  #676 (line in Coconut source)
        if encoder is None:  #679 (line in Coconut source)
            return _coconut_tail_call_of(Field)(declared, name)  #679 (line in Coconut source)
        return _coconut_tail_call_of(App)(Field(declared, name), encoder.embed(value))  #680 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(embed, None, lambda: {"T": lambda: T, "Expr": lambda: Expr})  #674 (line in Coconut source)


    return Encoder(embed, declared)  #683 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_encoded_alternatives)  #662 (line in Coconut source)


_coconut_typevar_A_19 = _coconut.typing.TypeVar("_coconut_typevar_A_19", infer_variance=True)  #686 (line in Coconut source)
if TYPE_CHECKING:  #686 (line in Coconut source)
    class _coconut_data_fields_RecordEncoder(_coconut.typing.Tuple['T.Mapping[str, Encoder[T.Any]]', '_coconut.typing.Callable[[_coconut_typevar_A_19], _coconut.typing.Sequence[T.Any]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_19]):  #686 (line in Coconut source)
        __match_args__ = ('encoders', 'split')  #686 (line in Coconut source)
        def __new__(cls, encoders: 'T.Mapping[str, Encoder[T.Any]]', split: '_coconut.typing.Callable[[_coconut_typevar_A_19], _coconut.typing.Sequence[T.Any]]'):  #686 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #686 (line in Coconut source)
        @_coconut.property  #686 (line in Coconut source)
        def encoders(self) -> 'T.Mapping[str, Encoder[T.Any]]':  #686 (line in Coconut source)
            raise _coconut.NotImplementedError()  #686 (line in Coconut source)
        @_coconut.property  #686 (line in Coconut source)
        def split(self) -> '_coconut.typing.Callable[[_coconut_typevar_A_19], _coconut.typing.Sequence[T.Any]]':  #686 (line in Coconut source)
            raise _coconut.NotImplementedError()  #686 (line in Coconut source)
else:  #686 (line in Coconut source)
    class _coconut_data_fields_RecordEncoder(_coconut.typing.NamedTuple("RecordEncoder", [("encoders", 'T.Mapping[str, Encoder[T.Any]]'), ("split", '_coconut.typing.Callable[[_coconut_typevar_A_19], _coconut.typing.Sequence[T.Any]]')]), _coconut.typing.Generic[_coconut_typevar_A_19]):  #686 (line in Coconut source)
        __slots__ = ()  #686 (line in Coconut source)
class RecordEncoder(_coconut_data_fields_RecordEncoder[_coconut_typevar_A_19], _coconut.typing.Generic[_coconut_typevar_A_19]):  #686 (line in Coconut source)
    """
    newtype RecordEncoder a
    -- a Divisible of fields, which recordEncoder makes an Encoder from:

        recordEncoder(encodeField(str, "host") >*< encodeField(int, "port"))     # an encoder of pairs
    """  #692 (line in Coconut source)
    __slots__ = ()  #686 (line in Coconut source)
    _coconut_is_data = True  #686 (line in Coconut source)
    __match_args__ = ('encoders', 'split')  #686 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #686 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #686 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #686 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #686 (line in Coconut source)
    def __eq__(self, other):  #686 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #686 (line in Coconut source)
    def __hash__(self):  #686 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #686 (line in Coconut source)
    if not TYPE_CHECKING:  #686 (line in Coconut source)
        encoders: T.Mapping[str, Encoder[T.Any]]  #686 (line in Coconut source)
        split: _coconut.typing.Callable[[_coconut_typevar_A_19], _coconut.typing.Sequence[T.Any]]  #686 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #686 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #686 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #686 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #686 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #686 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (encoders, split,) = _coconut.data_field_getters(2)  #686 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #686 (line in Coconut source)

    def __contramap__(  #693 (line in Coconut source)
        self,  #694 (line in Coconut source)
        func: _coconut.typing.Callable[[T.Any], T.Any]  #695 (line in Coconut source)
        ) -> RecordEncoder[T.Any]:  #696 (line in Coconut source)
        return RecordEncoder(  #696 (line in Coconut source)
            self.encoders, _coconut_base_compose(func, (self.split, 0, False)))  #697 (line in Coconut source)


    def __divide__(  #700 (line in Coconut source)
        self,  #701 (line in Coconut source)
        func: _coconut.typing.Callable[[T.Any], (_coconut.typing.Tuple[T.Any, T.Any])],  #702 (line in Coconut source)
        other: RecordEncoder[T.Any]  #703 (line in Coconut source)
        ) -> RecordEncoder[T.Any]:  #704 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #705 (line in Coconut source)
        def _coconut_lambda_1(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #705 (line in Coconut source)
            if TYPE_CHECKING:  #705 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #705 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #705 (line in Coconut source)
                x = _coconut_sentinel  #705 (line in Coconut source)
                y = _coconut_sentinel  #705 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #705 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #705 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #705 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #705 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #705 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, y))', _coconut_match_args, _coconut_match_kwargs)  #705 (line in Coconut source)
            _coconut_match_temp_86 = _coconut_match_args[0]  #705 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_86, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_86, _coconut.list) or _coconut.isinstance(_coconut_match_temp_86, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_86) == 2)):  #705 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, y))', _coconut_match_args, _coconut_match_kwargs)  #705 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_86[0]  #705 (line in Coconut source)
            _coconut_match_set_name_y = _coconut_match_temp_86[1]  #705 (line in Coconut source)
            if _coconut_match_kwargs:  #705 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, y))', _coconut_match_args, _coconut_match_kwargs)  #705 (line in Coconut source)
            x = _coconut_match_set_name_x  #705 (line in Coconut source)
            y = _coconut_match_set_name_y  #705 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_86, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_86, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_86, _coconut.str_like_types)):  #705 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((x, y))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #705 (line in Coconut source)
            return [*self.split(x), *other.split(y)]  #707 (line in Coconut source)

        return RecordEncoder(  #705 (line in Coconut source)
            {**self.encoders, **other.encoders},  #706 (line in Coconut source)
            _coconut_base_compose(func, ((_coconut_lambda_1), 0, False)))  #707 (line in Coconut source)


    @staticmethod  #710 (line in Coconut source)
    def __conquer__() -> RecordEncoder[T.Any]:  #711 (line in Coconut source)
        return RecordEncoder({}, const([]))  #711 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('encoders', 'split'))  #711 (line in Coconut source)

_coconut_typevar_A_20 = _coconut.typing.TypeVar("_coconut_typevar_A_20", infer_variance=True)  #714 (line in Coconut source)

@_coconut_tco  #717 (line in Coconut source)
def encodeField(tp: TypeForm[_coconut_typevar_A_20], name: str) -> RecordEncoder[_coconut_typevar_A_20]:  #714 (line in Coconut source)
    """
    encodeField :: ToDhall a => Text -> RecordEncoder a
    """  #717 (line in Coconut source)
    return _coconut_tail_call_of(encodeFieldWith)(name, inject(tp))  #718 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodeField)  #714 (line in Coconut source)


_coconut_typevar_A_21 = _coconut.typing.TypeVar("_coconut_typevar_A_21", infer_variance=True)  #721 (line in Coconut source)

def encodeFieldWith(name: str, encoder: Encoder[_coconut_typevar_A_21]) -> RecordEncoder[_coconut_typevar_A_21]:  #721 (line in Coconut source)
    """
    encodeFieldWith :: Text -> Encoder a -> RecordEncoder a
    """  #724 (line in Coconut source)
    return RecordEncoder({name: encoder}, lambda x: [x,])  #725 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodeFieldWith)  #721 (line in Coconut source)


_coconut_typevar_A_22 = _coconut.typing.TypeVar("_coconut_typevar_A_22", infer_variance=True)  #728 (line in Coconut source)

@_coconut_tco  #731 (line in Coconut source)
def recordEncoder(encoder: RecordEncoder[_coconut_typevar_A_22]) -> Encoder[_coconut_typevar_A_22]:  #728 (line in Coconut source)
    """
    recordEncoder :: RecordEncoder a -> Encoder a
    """  #731 (line in Coconut source)
    return _coconut_tail_call_of(_encoded_fields)(encoder.encoders, encoder.split)  #732 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(recordEncoder)  #728 (line in Coconut source)


@_coconut_tco  #735 (line in Coconut source)
def _coconut_op_U3e_U2a_U3c(x: RecordEncoder[T.Any], y: RecordEncoder[T.Any]) -> RecordEncoder[T.Any]:  #735 (line in Coconut source)
    """
    (>*<) :: Divisible f => f a -> f b -> f (a, b)
    """  #738 (line in Coconut source)
    return _coconut_tail_call_of(divided)(x, y)  #739 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3e_U2a_U3c)  #735 (line in Coconut source)


_coconut_typevar_A_23 = _coconut.typing.TypeVar("_coconut_typevar_A_23", infer_variance=True)  #742 (line in Coconut source)
if TYPE_CHECKING:  #742 (line in Coconut source)
    class _coconut_data_fields_UnionEncoder(_coconut.typing.Tuple['T.Mapping[str, _coconut.typing.Optional[Encoder[T.Any]]]', '_coconut.typing.Callable[[_coconut_typevar_A_23], (_coconut.typing.Tuple[str, T.Any])]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_23]):  #742 (line in Coconut source)
        __match_args__ = ('encoders', 'split')  #742 (line in Coconut source)
        def __new__(cls,  #742 (line in Coconut source)
            encoders: 'T.Mapping[str, _coconut.typing.Optional[Encoder[T.Any]]]',  #743 (line in Coconut source)
            split: '_coconut.typing.Callable[[_coconut_typevar_A_23], (_coconut.typing.Tuple[str, T.Any])]'):  #744 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #742 (line in Coconut source)
        @_coconut.property  #742 (line in Coconut source)
        def encoders(self) -> 'T.Mapping[str, _coconut.typing.Optional[Encoder[T.Any]]]':  #742 (line in Coconut source)
            raise _coconut.NotImplementedError()  #742 (line in Coconut source)
        @_coconut.property  #742 (line in Coconut source)
        def split(self) -> '_coconut.typing.Callable[[_coconut_typevar_A_23], (_coconut.typing.Tuple[str, T.Any])]':  #742 (line in Coconut source)
            raise _coconut.NotImplementedError()  #742 (line in Coconut source)
else:  #742 (line in Coconut source)
    class _coconut_data_fields_UnionEncoder(_coconut.typing.NamedTuple("UnionEncoder", [("encoders", 'T.Mapping[str, _coconut.typing.Optional[Encoder[T.Any]]]'), ("split", '_coconut.typing.Callable[[_coconut_typevar_A_23], (_coconut.typing.Tuple[str, T.Any])]')]), _coconut.typing.Generic[_coconut_typevar_A_23]):  #742 (line in Coconut source)
        __slots__ = ()  #742 (line in Coconut source)
class UnionEncoder(_coconut_data_fields_UnionEncoder[_coconut_typevar_A_23], _coconut.typing.Generic[_coconut_typevar_A_23]):  #742 (line in Coconut source)
    """
    newtype UnionEncoder a
    -- alternatives, which >|< joins, and unionEncoder makes an Encoder from:

        unionEncoder(encodeConstructor(str, "Name") >|< encodeConstructor(int, "Number"))    # an encoder of Eithers
    """  #751 (line in Coconut source)
    __slots__ = ()  #742 (line in Coconut source)
    _coconut_is_data = True  #742 (line in Coconut source)
    __match_args__ = ('encoders', 'split')  #742 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #742 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #742 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #742 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #742 (line in Coconut source)
    def __eq__(self, other):  #742 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #742 (line in Coconut source)
    def __hash__(self):  #742 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #742 (line in Coconut source)
    if not TYPE_CHECKING:  #742 (line in Coconut source)
        encoders: T.Mapping[str, _coconut.typing.Optional[Encoder[T.Any]]]  #742 (line in Coconut source)
        split: _coconut.typing.Callable[[_coconut_typevar_A_23], (_coconut.typing.Tuple[str, T.Any])]  #742 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #742 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #742 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #742 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #742 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #742 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (encoders, split,) = _coconut.data_field_getters(2)  #742 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #742 (line in Coconut source)

    def __contramap__(self, func: _coconut.typing.Callable[[T.Any], T.Any]) -> UnionEncoder[T.Any]:  #752 (line in Coconut source)
        return UnionEncoder(  #752 (line in Coconut source)
            self.encoders, _coconut_base_compose(func, (self.split, 0, False)))  #753 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('encoders', 'split'))  #752 (line in Coconut source)

_coconut_typevar_A_24 = _coconut.typing.TypeVar("_coconut_typevar_A_24", infer_variance=True)  #757 (line in Coconut source)

@_coconut_tco  #760 (line in Coconut source)
def encodeConstructor(tp: TypeForm[_coconut_typevar_A_24], name: str) -> UnionEncoder[_coconut_typevar_A_24]:  #757 (line in Coconut source)
    """
    encodeConstructor :: ToDhall a => Text -> UnionEncoder a
    """  #760 (line in Coconut source)
    return _coconut_tail_call_of(encodeConstructorWith)(name, inject(tp))  #761 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodeConstructor)  #757 (line in Coconut source)


_coconut_typevar_A_25 = _coconut.typing.TypeVar("_coconut_typevar_A_25", infer_variance=True)  #764 (line in Coconut source)

def encodeConstructorWith(name: str, encoder: Encoder[_coconut_typevar_A_25]) -> UnionEncoder[_coconut_typevar_A_25]:  #764 (line in Coconut source)
    """
    encodeConstructorWith :: Text -> Encoder a -> UnionEncoder a
    -- an alternative (which doesn't have a value if it's a unit)
    """  #768 (line in Coconut source)
    return UnionEncoder(  #769 (line in Coconut source)
        {name: None if encoder.declared == Record({}) else encoder}, lambda x: (name, x))  #770 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodeConstructorWith)  #764 (line in Coconut source)


def _coconut_op_U3e_U7c_U3c(x: UnionEncoder[T.Any],  #775 (line in Coconut source)
    y: UnionEncoder[T.Any]) -> UnionEncoder[Either[T.Any, T.Any]]:  #776 (line in Coconut source)
    """
    (>|<) :: UnionEncoder a -> UnionEncoder b -> UnionEncoder (Either a b)
    """  #779 (line in Coconut source)
    return UnionEncoder({**x.encoders, **y.encoders}, _coconut_partial(either, x.split, y.split))  #780 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3e_U7c_U3c)  #774 (line in Coconut source)


_coconut_typevar_A_26 = _coconut.typing.TypeVar("_coconut_typevar_A_26", infer_variance=True)  #783 (line in Coconut source)

@_coconut_tco  #786 (line in Coconut source)
def unionEncoder(encoder: UnionEncoder[_coconut_typevar_A_26]) -> Encoder[_coconut_typevar_A_26]:  #783 (line in Coconut source)
    """
    unionEncoder :: UnionEncoder a -> Encoder a
    """  #786 (line in Coconut source)
    return _coconut_tail_call_of(_encoded_alternatives)(encoder.encoders, encoder.split)  #787 (line in Coconut source)


# By type:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unionEncoder)  #783 (line in Coconut source)


class _coconut_union_SingletonConstructors(_coconut.union_base):  #793 (line in Coconut source)
    """
    data SingletonConstructors = Bare | Wrapped
    -- whether a union's constructor with one field has its value by itself, or
    --  in a record (Haskell's Smart, which wraps it only if the field has a
    --  name, is Wrapped here, since every field does)
    """  #799 (line in Coconut source)
    __slots__ = ()  #793 (line in Coconut source)
    if TYPE_CHECKING:  #793 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Bare], _coconut.typing.Type[Wrapped]], ...]]'  #793 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_SingletonConstructors]]'  #793 (line in Coconut source)
    else:  #793 (line in Coconut source)
        _coconut_union_variants = ('Bare', 'Wrapped')  #793 (line in Coconut source)
_coconut.class_named(_coconut_py_str('SingletonConstructors'))(_coconut_union_SingletonConstructors)  #793 (line in Coconut source)
class Bare(_coconut_union_SingletonConstructors, _coconut.collections.namedtuple("Bare", ()), _coconut.union_variant):  #800 (line in Coconut source)
    __slots__ = ()  #800 (line in Coconut source)
    _coconut_is_data = True  #800 (line in Coconut source)
    __match_args__ = ()  #800 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #800 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #800 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #800 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #800 (line in Coconut source)
    def __eq__(self, other):  #800 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #800 (line in Coconut source)
    def __hash__(self):  #800 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #800 (line in Coconut source)
    if not TYPE_CHECKING:  #800 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #800 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #800 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #800 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #800 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #800 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #800 (line in Coconut source)

class Wrapped(_coconut_union_SingletonConstructors, _coconut.collections.namedtuple("Wrapped", ()), _coconut.union_variant):  #801 (line in Coconut source)
    __slots__ = ()  #801 (line in Coconut source)
    _coconut_is_data = True  #801 (line in Coconut source)
    __match_args__ = ()  #801 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #801 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #801 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #801 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #801 (line in Coconut source)
    def __eq__(self, other):  #801 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #801 (line in Coconut source)
    def __hash__(self):  #801 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #801 (line in Coconut source)
    if not TYPE_CHECKING:  #801 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #801 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #801 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #801 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #801 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #801 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #801 (line in Coconut source)



if TYPE_CHECKING:  #793 (line in Coconut source)
    SingletonConstructors = Bare | Wrapped  #793 (line in Coconut source)
else:  #793 (line in Coconut source)
    _coconut_union_SingletonConstructors.__union_variants__ = (Bare, Wrapped)  #793 (line in Coconut source)
    _coconut_union_SingletonConstructors.__union__ = _coconut_union_SingletonConstructors  #793 (line in Coconut source)
    SingletonConstructors = _coconut_union_SingletonConstructors  #793 (line in Coconut source)

class InterpretOptions(_coconut.typing.NamedTuple("InterpretOptions", [("fieldModifier", '_coconut.typing.Callable[[str], str]'), ("constructorModifier", '_coconut.typing.Callable[[str], str]'), ("singletonConstructors", 'SingletonConstructors')])):  #804 (line in Coconut source)
    """
    data InterpretOptions = InterpretOptions
        { fieldModifier :: Text -> Text, constructorModifier :: Text -> Text, singletonConstructors :: SingletonConstructors }
    -- the names in Dhall for the names of a type's fields and constructors
    """  #813 (line in Coconut source)


#: defaultInterpretOptions :: InterpretOptions
    __slots__ = ()  #804 (line in Coconut source)
    _coconut_is_data = True  #804 (line in Coconut source)
    __match_args__ = ('fieldModifier', 'constructorModifier', 'singletonConstructors')  #804 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #804 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #804 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #804 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #804 (line in Coconut source)
    def __eq__(self, other):  #804 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #804 (line in Coconut source)
    def __hash__(self):  #804 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #804 (line in Coconut source)
    if not TYPE_CHECKING:  #804 (line in Coconut source)
        fieldModifier: _coconut.typing.Callable[[str], str]  #804 (line in Coconut source)
        constructorModifier: _coconut.typing.Callable[[str], str]  #804 (line in Coconut source)
        singletonConstructors: SingletonConstructors  #804 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #804 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #804 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #804 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #804 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #804 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (fieldModifier, constructorModifier, singletonConstructors,) = _coconut.data_field_getters(3)  #804 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #804 (line in Coconut source)
    def __new__(cls,  #804 (line in Coconut source)
        fieldModifier: _coconut.typing.Callable[[str], str]=ident,  #805 (line in Coconut source)
        constructorModifier: _coconut.typing.Callable[[str], str]=ident,  #806 (line in Coconut source)
        singletonConstructors: SingletonConstructors=Wrapped()):  #807 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (fieldModifier, constructorModifier, singletonConstructors))  #804 (line in Coconut source)
    if not TYPE_CHECKING:  #804 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2]}  #804 (line in Coconut source)
        _field_defaults = {"fieldModifier": __new__.__defaults__[0], "constructorModifier": __new__.__defaults__[1], "singletonConstructors": __new__.__defaults__[2]}  #804 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('fieldModifier', 'constructorModifier', 'singletonConstructors'))  #804 (line in Coconut source)

defaultInterpretOptions = InterpretOptions()  #817 (line in Coconut source)

if TYPE_CHECKING:  # to and from the same type  #819 (line in Coconut source)
    _Both = _coconut.TypeAliasType("_Both", '(_coconut.typing.Tuple[Decoder[T.Any], Encoder[T.Any]])')  # type: _coconut.typing.TypeAlias  # to and from the same type  #819 (line in Coconut source)
else:  # to and from the same type  #819 (line in Coconut source)
    _Both = _coconut_type_alias('_Both', '(_coconut.typing.Tuple[Decoder[T.Any], Encoder[T.Any]])', _coconut.globals())  # to and from the same type  #819 (line in Coconut source)

if TYPE_CHECKING:  # the types that this one is inside of, with their variables' names  #820 (line in Coconut source)
    _Above = _coconut.TypeAliasType("_Above", 'T.Mapping[T.Any, (_coconut.typing.Tuple[str, _coconut.typing.Callable[[], _Both]])]')  # type: _coconut.typing.TypeAlias  # the types that this one is inside of, with their variables' names  #820 (line in Coconut source)
else:  # the types that this one is inside of, with their variables' names  #820 (line in Coconut source)
    _Above = _coconut_type_alias('_Above', 'T.Mapping[T.Any, (_coconut.typing.Tuple[str, _coconut.typing.Callable[[], _Both]])]', _coconut.globals())  # the types that this one is inside of, with their variables' names  #820 (line in Coconut source)



_coconut_typevar_A_27 = _coconut.typing.TypeVar("_coconut_typevar_A_27", infer_variance=True)  #823 (line in Coconut source)

def auto(tp: TypeForm[_coconut_typevar_A_27]) -> Decoder[_coconut_typevar_A_27]:  #823 (line in Coconut source)
    """
    auto :: FromDhall a => Decoder a
    """  #826 (line in Coconut source)
    return _both({}, tp)[0]  #827 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(auto)  #823 (line in Coconut source)


_coconut_typevar_A_28 = _coconut.typing.TypeVar("_coconut_typevar_A_28", infer_variance=True)  #830 (line in Coconut source)

def inject(tp: TypeForm[_coconut_typevar_A_28]) -> Encoder[_coconut_typevar_A_28]:  #830 (line in Coconut source)
    """
    inject :: ToDhall a => Encoder a
    """  #833 (line in Coconut source)
    return _both({}, tp)[1]  #834 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(inject)  #830 (line in Coconut source)


_coconut_typevar_A_29 = _coconut.typing.TypeVar("_coconut_typevar_A_29", infer_variance=True)  #837 (line in Coconut source)

@_coconut_tco  #841 (line in Coconut source)
def genericAuto(tp: TypeForm[_coconut_typevar_A_29]) -> Decoder[_coconut_typevar_A_29]:  #837 (line in Coconut source)
    """
    genericAuto :: (Generic a, GenericFromDhall a (Rep a)) => Decoder a
    -- from a type's fields, even if it defines __fromDhall__
    """  #841 (line in Coconut source)
    return _coconut_tail_call_of(genericAutoWith)(defaultInterpretOptions, tp)  #842 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(genericAuto)  #837 (line in Coconut source)


_coconut_typevar_A_30 = _coconut.typing.TypeVar("_coconut_typevar_A_30", infer_variance=True)  #845 (line in Coconut source)

def genericAutoWith(options: InterpretOptions, tp: TypeForm[_coconut_typevar_A_30]) -> Decoder[_coconut_typevar_A_30]:  #845 (line in Coconut source)
    """
    genericAutoWith :: (Generic a, GenericFromDhall a (Rep a)) => InterpretOptions -> Decoder a
    """  #848 (line in Coconut source)
    return _knotted(options, {}, *type_parts(tp))[0]  #849 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(genericAutoWith)  #845 (line in Coconut source)


_coconut_typevar_A_31 = _coconut.typing.TypeVar("_coconut_typevar_A_31", infer_variance=True)  #852 (line in Coconut source)

@_coconut_tco  #855 (line in Coconut source)
def genericToDhall(tp: TypeForm[_coconut_typevar_A_31]) -> Encoder[_coconut_typevar_A_31]:  #852 (line in Coconut source)
    """
    genericToDhall :: (Generic a, GenericToDhall (Rep a)) => Encoder a
    """  #855 (line in Coconut source)
    return _coconut_tail_call_of(genericToDhallWith)(defaultInterpretOptions, tp)  #856 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(genericToDhall)  #852 (line in Coconut source)


_coconut_typevar_A_32 = _coconut.typing.TypeVar("_coconut_typevar_A_32", infer_variance=True)  #859 (line in Coconut source)

def genericToDhallWith(options: InterpretOptions, tp: TypeForm[_coconut_typevar_A_32]) -> Encoder[_coconut_typevar_A_32]:  #859 (line in Coconut source)
    """
    genericToDhallWith :: (Generic a, GenericToDhall (Rep a)) => InterpretOptions -> Encoder a
    """  #862 (line in Coconut source)
    return _knotted(options, {}, *type_parts(tp))[1]  #863 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(genericToDhallWith)  #859 (line in Coconut source)


@_coconut_tco  #866 (line in Coconut source)
def _both(above: _Above, tp: T.Any) -> _Both:  #866 (line in Coconut source)
    return _coconut_tail_call_of(_by_type)(above, *type_parts(tp))  #866 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_both)  #866 (line in Coconut source)


_simple: T.Dict[T.Any, _Both] = {  #869 (line in Coconut source)
    bool: (bool_, _encoder(BoolLit, D.Bool)),  #870 (line in Coconut source)
    Natural: (natural, _encoder(_coconut_base_compose(int, (NaturalLit, 0, False)), D.Natural)),  #871 (line in Coconut source)
    int: (int_, _encoder(IntegerLit, D.Integer)),  #872 (line in Coconut source)
    float: (double, _encoder(_coconut_base_compose(float, (DoubleLit, 0, False)), D.Double)),  #873 (line in Coconut source)
    Scientific: (scientific, _encoder(_coconut_base_compose(float, (DoubleLit, 0, False)), D.Double)),  #874 (line in Coconut source)
    str: (strictText, _encoder(_coconut_partial(TextLit, ()), D.Text)),  #875 (line in Coconut source)
    bytes: (strictBytes, _encoder(BytesLit, D.Bytes)),  #876 (line in Coconut source)
    Day: (day, _encoder(_coconut_base_compose(toGregorian, (DateLiteral, 1, False)), D.Date)),  #877 (line in Coconut source)
    TimeOfDay: (timeOfDay, _encoder(_written_time, D.Time)),  #878 (line in Coconut source)
    TimeZone: (timeZone, _encoder(_coconut_base_compose(((lambda _coconut_obj: _coconut_obj.timeZoneMinutes) if TYPE_CHECKING else _coconut.operator.attrgetter("timeZoneMinutes")), (TimeZoneLiteral, 0, False)), D.TimeZone))}  #879 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #869 (line in Coconut source)

_local_encoder = _encoded_fields(  #882 (line in Coconut source)
    {"date": _simple[Day][1], "time": _simple[TimeOfDay][1]}, ident)  #883 (line in Coconut source)
_zoned_encoder = _encoded_fields({  #885 (line in Coconut source)
        "date": _simple[Day][1],  #887 (line in Coconut source)
        "time": _simple[TimeOfDay][1],  #888 (line in Coconut source)
        "timeZone": _simple[TimeZone][1]},  #889 (line in Coconut source)
    lambda t: [*t.zonedTimeToLocalTime, t.zonedTimeZone])  #891 (line in Coconut source)

_times: T.Dict[T.Any, _Both] = {  #894 (line in Coconut source)
    LocalTime: (localTime, _local_encoder),  #895 (line in Coconut source)
    ZonedTime: (zonedTime, _zoned_encoder),  #896 (line in Coconut source)
    UTCTime: (utcTime, _zoned_encoder.__contramap__(_coconut_partial(utcToZonedTime, utc)))}  #897 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #894 (line in Coconut source)

@_coconut_tco  #900 (line in Coconut source)
def _coconut_where__to_python_time_0(t: TimeOfDay) -> _datetime.time:  #911 (line in Coconut source)
    return _coconut_tail_call_of(_datetime.time)(  #912 (line in Coconut source)
        t.todHour, t.todMin, int(t.todSec // 1), int(t.todSec % 1 * 10**6))  #913 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where__to_python_time_0)  #911 (line in Coconut source)


@_coconut_tco  #916 (line in Coconut source)
def _coconut_where__from_python_time_0(t: _datetime.time) -> TimeOfDay:  #916 (line in Coconut source)
    return _coconut_tail_call_of(TimeOfDay)(t.hour, t.minute, _seconds(t.second, f"{t.microsecond:06}"))  #917 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where__from_python_time_0)  #916 (line in Coconut source)


_python_types: T.Dict[T.Any, (_coconut.typing.Tuple[T.Any, _coconut.typing.Callable[[T.Any], T.Any], _coconut.typing.Callable[[T.Any], T.Any]])] = {  #900 (line in Coconut source)
    _datetime.date: (  #901 (line in Coconut source)
        Day, _coconut_base_compose(toGregorian, (_datetime.date, 1, False)), lambda d: fromGregorian(d.year, d.month, d.day)),  #902 (line in Coconut source)
    _datetime.time: (TimeOfDay, _coconut_where__to_python_time_0, _coconut_where__from_python_time_0),  #904 (line in Coconut source)
    _datetime.timezone: (  #905 (line in Coconut source)
        TimeZone,  #906 (line in Coconut source)
        lambda zone: _datetime.timezone(_datetime.timedelta(minutes=zone.timeZoneMinutes)),  #907 (line in Coconut source)
        lambda zone: TimeZone(zone.utcoffset(None) // _datetime.timedelta(minutes=1)))}  #908 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #900 (line in Coconut source)

def _python_datetime() -> _Both:  #920 (line in Coconut source)
    """A datetime, which has a time zone if the record does."""  #921 (line in Coconut source)
    (date, date_), (time, time_), (zone, zone_) = [  #922 (line in Coconut source)
        _both({}, tp) for tp in (_datetime.date, _datetime.time, _datetime.timezone)]  #923 (line in Coconut source)
    local = fields({"date": date, "time": time}, lambda xs: _datetime.datetime.combine(*xs))  #925 (line in Coconut source)
    zoned = fields(  #926 (line in Coconut source)
        {"date": date, "time": time, "timeZone": zone},  #927 (line in Coconut source)
        lambda xs: _datetime.datetime.combine(*xs))  #928 (line in Coconut source)
    local_ = _encoded_fields({"date": date_, "time": time_}, lambda t: [t.date(), t.time()])  #930 (line in Coconut source)
    zoned_ = _encoded_fields(  #931 (line in Coconut source)
        {"date": date_, "time": time_, "timeZone": zone_},  #932 (line in Coconut source)
        lambda t: [t.date(), t.time(), t.tzinfo])  #933 (line in Coconut source)
    return (  #935 (line in Coconut source)
        Decoder(  #936 (line in Coconut source)
            lambda e: (  #937 (line in Coconut source)
                zoned if (isinstance)(e, RecordLit) and "timeZone" in e.fields else local  #938 (line in Coconut source)
            ).extract(e),  #939 (line in Coconut source)
            Op("?", local.expected, zoned.expected)),  #940 (line in Coconut source)
        Encoder(lambda t: (local_ if t.tzinfo is None else zoned_).embed(t), local_.declared))  #942 (line in Coconut source)


#: Collections, with the function that makes one from a decoder of what's in it.
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_python_datetime)  #920 (line in Coconut source)


_collections: T.Dict[T.Any, _coconut.typing.Callable[[Decoder[T.Any]], Decoder[T.Any]]] = {  #947 (line in Coconut source)
    list: list_,  #948 (line in Coconut source)
    T.Sequence: list_,  #949 (line in Coconut source)
    T.Iterable: list_,  #950 (line in Coconut source)
    Seq: sequence,  #951 (line in Coconut source)
    NonEmpty: nonEmpty,  #952 (line in Coconut source)
    set: _coconut_base_compose(list_, (_coconut.operator.methodcaller("__fmap__", set), 0, False)),  #953 (line in Coconut source)
    frozenset: setIgnoringDuplicates,  #954 (line in Coconut source)
    T.AbstractSet: setIgnoringDuplicates}  #955 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #947 (line in Coconut source)
_abstract = {(tp if (__coconut_none_coalesce_0__ := T.get_origin(tp)) is None else __coconut_none_coalesce_0__): con for tp, con in _collections.items()}  #957 (line in Coconut source)


def _key(origin: T.Any, args: T.Tuple[T.Any, ...]) -> T.Any:  #960 (line in Coconut source)
    """What a type is known by (a function's arguments are in a list, which doesn't have a hash)."""  #961 (line in Coconut source)
    return (origin, tuple((tuple(arg) if (isinstance)(arg, list) else arg for arg in args)))  #962 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_key)  #960 (line in Coconut source)


if TYPE_CHECKING:  #965 (line in Coconut source)
    @_coconut_tco  #965 (line in Coconut source)
    def _by_type(above: _Above, origin: T.Any, args: T.Tuple[T.Any, ...]) -> _Both:  #965 (line in Coconut source)

        _coconut_case_origin_0 = origin  #967 (line in Coconut source)
        if _key(_coconut_case_origin_0, args) in above:  #970 (line in Coconut source)
            return _inside(*above[_key(_coconut_case_origin_0, args)])  #971 (line in Coconut source)
        _coconut_case_origin_1 = origin  #972 (line in Coconut source)
        if _coconut_case_origin_1 in _simple:  #972 (line in Coconut source)
            return _simple[_coconut_case_origin_1]  #972 (line in Coconut source)
        _coconut_case_origin_2 = origin  #973 (line in Coconut source)
        if _coconut_case_origin_2 in _times:  #973 (line in Coconut source)
            return _times[_coconut_case_origin_2]  #973 (line in Coconut source)
        _coconut_case_origin_3 = _coconut_sentinel  #974 (line in Coconut source)
        if _coconut_case_origin_3 in _python_types:  #974 (line in Coconut source)
            _coconut_where_tp_0, _coconut_where_from__0, _coconut_where_to_0 = _python_types[_coconut_case_origin_3]  #976 (line in Coconut source)
            _coconut_where_decoder_0, _coconut_where_encoder_0 = _both({}, _coconut_where_tp_0)  #977 (line in Coconut source)
            return (_coconut_where_decoder_0.__fmap__(_coconut_where_from__0), _coconut_where_encoder_0.__contramap__(_coconut_where_to_0))  #975 (line in Coconut source)

        if _coconut.bool():  #978 (line in Coconut source)
            return _python_datetime()  #978 (line in Coconut source)
        if _coconut.bool():  #979 (line in Coconut source)
            return (dynamic, _unwritable(T.Any))  #979 (line in Coconut source)
        _coconut_case_above_0 = _coconut_case_origin_4 = _coconut_case_args_0 = _coconut_sentinel  #980 (line in Coconut source)
        if (defines)(_coconut_case_origin_4, "__fromDhall__") or (defines)(_coconut_case_origin_4, "__toDhall__"):  #983 (line in Coconut source)
            return _defined(_coconut_case_above_0, _coconut_case_origin_4, _coconut_case_args_0)  #985 (line in Coconut source)
        _coconut_case_origin_5 = _coconut_sentinel  #986 (line in Coconut source)
        if (isinstance)(_coconut_case_origin_5, type) and (issubclass)(_coconut_case_origin_5, FixedInt):  #986 (line in Coconut source)
            return (bounded(_coconut_case_origin_5),  #987 (line in Coconut source)
                _encoder(  #988 (line in Coconut source)
                    _coconut_base_compose(int, ((IntegerLit if _coconut_case_origin_5._signed else NaturalLit), 0, False)),  #989 (line in Coconut source)
                    D.Integer if _coconut_case_origin_5._signed else D.Natural))  #990 (line in Coconut source)
        _coconut_case_above_1 = _coconut_case_origin_6 = _coconut_case_args_1 = _coconut_sentinel  #993 (line in Coconut source)
        if _coconut_case_origin_6 in (Maybe, Just, Nothing):  #993 (line in Coconut source)
            _coconut_where_decoder_1, _coconut_where_encoder_1 = _both(_coconut_case_above_1, _coconut_case_args_1[0] if _coconut_case_args_1 else T.Any)  #995 (line in Coconut source)
            return (maybe_(_coconut_where_decoder_1), _encoded_maybe(_coconut_where_encoder_1))  #994 (line in Coconut source)

        _coconut_case_item_19 = origin  #996 (line in Coconut source)
        if _coconut.bool():  #996 (line in Coconut source)
            _coconut_case_above_2 = _coconut_case_args_2 = _coconut_sentinel  #996 (line in Coconut source)
            if type(None) in _coconut_case_args_2:  #996 (line in Coconut source)
                _coconut_where_decoder_2, _coconut_where_encoder_2 = _both(  #1003 (line in Coconut source)
                    _coconut_case_above_2, T.Union[tuple((arg for arg in _coconut_case_args_2 if arg is not type(None)))])  #1004 (line in Coconut source)
                return (  #997 (line in Coconut source)
                    maybe_(_coconut_where_decoder_2).__fmap__(_coconut_partial(maybe, None, ident)),  #998 (line in Coconut source)
                    _encoded_maybe(_coconut_where_encoder_2).__contramap__(  #999 (line in Coconut source)
                        lambda x: nothing if x is None else Just(x)))  #1000 (line in Coconut source)

        _coconut_case_above_3 = _coconut_case_origin_7 = _coconut_case_args_3 = _coconut_sentinel  #1006 (line in Coconut source)
        if _coconut_case_origin_7 in _abstract:  #1006 (line in Coconut source)
            _coconut_where_decoder_3, _coconut_where_encoder_3 = _both(_coconut_case_above_3, _coconut_case_args_3[0] if _coconut_case_args_3 else T.Any)  #1008 (line in Coconut source)
            return (_abstract[_coconut_case_origin_7](_coconut_where_decoder_3), _encoded_list(_coconut_where_encoder_3))  #1007 (line in Coconut source)

        _coconut_case_item_20 = origin  #1009 (line in Coconut source)
        _coconut_case_item_21 = args  #1009 (line in Coconut source)
        if _coconut.bool():  #1009 (line in Coconut source)
            _coconut_case_above_4 = tp = _coconut_sentinel  #1009 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_21, _coconut.abc.Sequence)  #1009 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_21) == 2  #1009 (line in Coconut source)
            _coconut_case_item_22 = _coconut_case_item_21[1]  # pyright: ignore[reportGeneralTypeIssues]  #1009 (line in Coconut source)
            _coconut_where_decoder_4, _coconut_where_encoder_4 = _both(_coconut_case_above_4, tp)  #1012 (line in Coconut source)
            return (list_(_coconut_where_decoder_4).__fmap__(tuple), _encoded_list(_coconut_where_encoder_4))  #1010 (line in Coconut source)

        _coconut_case_item_23 = origin  #1013 (line in Coconut source)
        if _coconut.bool():  #1013 (line in Coconut source)
            _coconut_case_above_5 = _coconut_case_args_4 = _coconut_sentinel  #1013 (line in Coconut source)
            return _record_of(  #1013 (line in Coconut source)
                _coconut_case_above_5, {f"_{i}": arg for i, arg in enumerate(_coconut_case_args_4, 1)}, tuple)  #1014 (line in Coconut source)
        _coconut_case_above_6 = _coconut_case_origin_8 = _coconut_case_args_5 = _coconut_sentinel  #1016 (line in Coconut source)
        if (isinstance)(_coconut_case_origin_8, type) and (issubclass)(_coconut_case_origin_8, T.Mapping):  #1019 (line in Coconut source)
            (_coconut_where_key_0, _coconut_where_key__0), (_coconut_where_value_0, _coconut_where_value__0) = [  #1027 (line in Coconut source)
                _both(_coconut_case_above_6, arg) for arg in _coconut_case_args_5 or (str, T.Any)]  #1028 (line in Coconut source)
            return (  #1021 (line in Coconut source)
                map_(_coconut_where_key_0, _coconut_where_value_0).__fmap__(ident if _coconut_case_origin_8 is _abc.Mapping else _coconut_case_origin_8),  #1022 (line in Coconut source)
                _encoded_list(  #1023 (line in Coconut source)
                    _encoded_fields({"mapKey": _coconut_where_key__0, "mapValue": _coconut_where_value__0}, ident)  #1024 (line in Coconut source)
                ).__contramap__(((lambda _coconut_obj: _coconut_obj.items()) if TYPE_CHECKING else _coconut.operator.methodcaller("items"))))  #1025 (line in Coconut source)

        if _coconut.bool():  #1030 (line in Coconut source)
            _coconut_case_above_7 = _coconut_case_args_6 = _coconut_sentinel  #1030 (line in Coconut source)
            return _function(_coconut_case_above_7, _coconut_case_args_6)  #1030 (line in Coconut source)
        _coconut_case_item_24 = origin  #1031 (line in Coconut source)
        if _coconut.bool():  #1031 (line in Coconut source)
            _coconut_case_above_8 = _coconut_case_args_7 = _coconut_sentinel  #1031 (line in Coconut source)
            return _generic(  #1031 (line in Coconut source)
                InterpretOptions(singletonConstructors=Bare()), _coconut_case_above_8, Either, _coconut_case_args_7)  #1032 (line in Coconut source)
        _coconut_case_above_9 = _coconut_case_origin_9 = _coconut_case_args_8 = _coconut_sentinel  #1034 (line in Coconut source)
        if (isinstance)(_coconut_case_origin_9, type) and (issubclass)(_coconut_case_origin_9, Wrapper):  #1037 (line in Coconut source)
            _coconut_where_decoder_5, _coconut_where_encoder_5 = _both(  #1040 (line in Coconut source)
                _coconut_case_above_9, next(iter(field_types(_coconut_case_origin_9, _coconut_case_args_8).values())))  #1041 (line in Coconut source)
            return (_coconut_where_decoder_5.__fmap__(_coconut_case_origin_9), _coconut_where_encoder_5.__contramap__(((lambda _coconut_obj: _coconut_obj.unwrap()) if TYPE_CHECKING else _coconut.operator.methodcaller("unwrap"))))  #1039 (line in Coconut source)

        _coconut_case_origin_10 = _coconut_sentinel  #1043 (line in Coconut source)
        if (isinstance)(_coconut_case_origin_10, type) and (issubclass)(_coconut_case_origin_10, _enum.Enum):  #1043 (line in Coconut source)
            return (alternatives(dict.fromkeys(_coconut_case_origin_10.__members__)).__fmap__(lambda name: _coconut_case_origin_10[name]),  #1044 (line in Coconut source)
                _encoded_alternatives(dict.fromkeys(_coconut_case_origin_10.__members__), lambda x: (x.name, None)))  #1045 (line in Coconut source)
        _coconut_case_above_10 = _coconut_case_origin_11 = _coconut_case_args_9 = _coconut_sentinel  #1047 (line in Coconut source)
        return _knotted(defaultInterpretOptions, _coconut_case_above_10, _coconut_case_origin_11, _coconut_case_args_9)  #1047 (line in Coconut source)


else:  #965 (line in Coconut source)
    @_coconut_tco  #965 (line in Coconut source)
    @_coconut_match_params('0 above, origin, args', {"above": '_Above', "origin": 'T.Any', "args": 'T.Tuple[T.Any, ...]', "return": '_Both'})  #965 (line in Coconut source)
    def _by_type(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #965 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #965 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #965 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #965 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #965 (line in Coconut source)
        if not _coconut_match_check_6:  #967 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #967 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("above" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("args" in _coconut_match_kwargs)):  #967 (line in Coconut source)
                _coconut_match_temp_87 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("above")  #967 (line in Coconut source)
                _coconut_match_temp_88 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("origin")  #967 (line in Coconut source)
                _coconut_match_temp_89 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("args")  #967 (line in Coconut source)
                _coconut_match_set_name_above = _coconut_match_temp_87  #967 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_88  #967 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_89  #967 (line in Coconut source)
                if not _coconut_match_kwargs:  #967 (line in Coconut source)
                    _coconut_match_check_6 = True  #967 (line in Coconut source)
            if _coconut_match_check_6:  #967 (line in Coconut source)
                above = _coconut_match_set_name_above  #967 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #967 (line in Coconut source)
                args = _coconut_match_set_name_args  #967 (line in Coconut source)
                if _key(origin, args) in above:  #970 (line in Coconut source)

                    return _coconut_tail_call_of(_inside)(*above[_key(origin, args)])  #971 (line in Coconut source)
                else:  #970 (line in Coconut source)
                    _coconut_match_check_6 = False  #967 (line in Coconut source)

        if not _coconut_match_check_6:  #972 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #972 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs):  #972 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[1]  #972 (line in Coconut source)
                if not _coconut_match_kwargs:  #972 (line in Coconut source)
                    _coconut_match_check_6 = True  #972 (line in Coconut source)
            if _coconut_match_check_6:  #972 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #972 (line in Coconut source)
                if origin in _simple:  #972 (line in Coconut source)

                    return _simple[origin]  #972 (line in Coconut source)
                else:  #972 (line in Coconut source)
                    _coconut_match_check_6 = False  #972 (line in Coconut source)

        if not _coconut_match_check_6:  #973 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #973 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs):  #973 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[1]  #973 (line in Coconut source)
                if not _coconut_match_kwargs:  #973 (line in Coconut source)
                    _coconut_match_check_6 = True  #973 (line in Coconut source)
            if _coconut_match_check_6:  #973 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #973 (line in Coconut source)
                if origin in _times:  #973 (line in Coconut source)

                    return _times[origin]  #973 (line in Coconut source)
                else:  #973 (line in Coconut source)
                    _coconut_match_check_6 = False  #973 (line in Coconut source)

        if not _coconut_match_check_6:  #974 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #974 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs):  #974 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[1]  #974 (line in Coconut source)
                if not _coconut_match_kwargs:  #974 (line in Coconut source)
                    _coconut_match_check_6 = True  #974 (line in Coconut source)
            if _coconut_match_check_6:  #974 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #974 (line in Coconut source)
                if origin in _python_types:  #974 (line in Coconut source)

                    _coconut_where_tp_0, _coconut_where_from__0, _coconut_where_to_0 = _python_types[origin]  #976 (line in Coconut source)
                    _coconut_where_decoder_0, _coconut_where_encoder_0 = _both({}, _coconut_where_tp_0)  #977 (line in Coconut source)
                    return (_coconut_where_decoder_0.__fmap__(_coconut_where_from__0), _coconut_where_encoder_0.__contramap__(_coconut_where_to_0))  #975 (line in Coconut source)

                else:  #974 (line in Coconut source)
                    _coconut_match_check_6 = False  #974 (line in Coconut source)

        if not _coconut_match_check_6:  #978 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #978 (line in Coconut source)
            if _coconut_match_args_len == 3:  #978 (line in Coconut source)
                if _coconut_match_args[1] == _datetime.datetime:  #978 (line in Coconut source)
                    if not _coconut_match_kwargs:  #978 (line in Coconut source)
                        _coconut_match_check_6 = True  #978 (line in Coconut source)
            if _coconut_match_check_6:  #978 (line in Coconut source)

                return _coconut_tail_call_of(_python_datetime)()  #978 (line in Coconut source)

        if not _coconut_match_check_6:  #979 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #979 (line in Coconut source)
            if _coconut_match_args_len == 3:  #979 (line in Coconut source)
                if _coconut_match_args[1] == T.Any:  #979 (line in Coconut source)
                    if not _coconut_match_kwargs:  #979 (line in Coconut source)
                        _coconut_match_check_6 = True  #979 (line in Coconut source)
            if _coconut_match_check_6:  #979 (line in Coconut source)

                return (dynamic, _unwritable(T.Any))  #979 (line in Coconut source)

        if not _coconut_match_check_6:  #980 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #980 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("above" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("args" in _coconut_match_kwargs)):  #980 (line in Coconut source)
                _coconut_match_temp_90 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("above")  #980 (line in Coconut source)
                _coconut_match_temp_91 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("origin")  #980 (line in Coconut source)
                _coconut_match_temp_92 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("args")  #980 (line in Coconut source)
                _coconut_match_set_name_above = _coconut_match_temp_90  #980 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_91  #980 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_92  #980 (line in Coconut source)
                if not _coconut_match_kwargs:  #980 (line in Coconut source)
                    _coconut_match_check_6 = True  #980 (line in Coconut source)
            if _coconut_match_check_6:  #980 (line in Coconut source)
                above = _coconut_match_set_name_above  #980 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #980 (line in Coconut source)
                args = _coconut_match_set_name_args  #980 (line in Coconut source)
                if (defines)(origin, "__fromDhall__") or (defines)(origin, "__toDhall__"):  #983 (line in Coconut source)

                    return _coconut_tail_call_of(_defined)(above, origin, args)  #985 (line in Coconut source)
                else:  #983 (line in Coconut source)
                    _coconut_match_check_6 = False  #980 (line in Coconut source)

        if not _coconut_match_check_6:  #986 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #986 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs):  #986 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[1]  #986 (line in Coconut source)
                if not _coconut_match_kwargs:  #986 (line in Coconut source)
                    _coconut_match_check_6 = True  #986 (line in Coconut source)
            if _coconut_match_check_6:  #986 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #986 (line in Coconut source)
                if (isinstance)(origin, type) and (issubclass)(origin, FixedInt):  #986 (line in Coconut source)

                    return (bounded(origin),  #987 (line in Coconut source)
                        _encoder(  #988 (line in Coconut source)
                            _coconut_base_compose(int, ((IntegerLit if origin._signed else NaturalLit), 0, False)),  #989 (line in Coconut source)
                            D.Integer if origin._signed else D.Natural))  #990 (line in Coconut source)
                else:  #986 (line in Coconut source)
                    _coconut_match_check_6 = False  #986 (line in Coconut source)

        if not _coconut_match_check_6:  #993 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #993 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("above" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("args" in _coconut_match_kwargs)):  #993 (line in Coconut source)
                _coconut_match_temp_93 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("above")  #993 (line in Coconut source)
                _coconut_match_temp_94 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("origin")  #993 (line in Coconut source)
                _coconut_match_temp_95 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("args")  #993 (line in Coconut source)
                _coconut_match_set_name_above = _coconut_match_temp_93  #993 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_94  #993 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_95  #993 (line in Coconut source)
                if not _coconut_match_kwargs:  #993 (line in Coconut source)
                    _coconut_match_check_6 = True  #993 (line in Coconut source)
            if _coconut_match_check_6:  #993 (line in Coconut source)
                above = _coconut_match_set_name_above  #993 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #993 (line in Coconut source)
                args = _coconut_match_set_name_args  #993 (line in Coconut source)
                if origin in (Maybe, Just, Nothing):  #993 (line in Coconut source)

                    _coconut_where_decoder_1, _coconut_where_encoder_1 = _both(above, args[0] if args else T.Any)  #995 (line in Coconut source)
                    return (maybe_(_coconut_where_decoder_1), _encoded_maybe(_coconut_where_encoder_1))  #994 (line in Coconut source)

                else:  #993 (line in Coconut source)
                    _coconut_match_check_6 = False  #993 (line in Coconut source)

        if not _coconut_match_check_6:  #996 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #996 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("above" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("args" in _coconut_match_kwargs)):  #996 (line in Coconut source)
                if _coconut_match_args[1] == T.Union:  #996 (line in Coconut source)
                    _coconut_match_set_name_above = _coconut_match_args[0]  #996 (line in Coconut source)
                    _coconut_match_temp_96 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("args")  #996 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_96  #996 (line in Coconut source)
                    if not _coconut_match_kwargs:  #996 (line in Coconut source)
                        _coconut_match_check_6 = True  #996 (line in Coconut source)
            if _coconut_match_check_6:  #996 (line in Coconut source)
                above = _coconut_match_set_name_above  #996 (line in Coconut source)
                args = _coconut_match_set_name_args  #996 (line in Coconut source)
                if type(None) in args:  #996 (line in Coconut source)

                    _coconut_where_decoder_2, _coconut_where_encoder_2 = _both(  #1003 (line in Coconut source)
                        above, T.Union[tuple((arg for arg in args if arg is not type(None)))])  #1004 (line in Coconut source)
                    return (maybe_(_coconut_where_decoder_2).__fmap__(_coconut_partial(maybe, None, ident)),  #998 (line in Coconut source)
                        _encoded_maybe(_coconut_where_encoder_2).__contramap__(  #999 (line in Coconut source)
                            lambda x: nothing if x is None else Just(x)))  #1000 (line in Coconut source)

                else:  #996 (line in Coconut source)
                    _coconut_match_check_6 = False  #996 (line in Coconut source)

        if not _coconut_match_check_6:  #1006 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #1006 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("above" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("args" in _coconut_match_kwargs)):  #1006 (line in Coconut source)
                _coconut_match_temp_97 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("above")  #1006 (line in Coconut source)
                _coconut_match_temp_98 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("origin")  #1006 (line in Coconut source)
                _coconut_match_temp_99 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("args")  #1006 (line in Coconut source)
                _coconut_match_set_name_above = _coconut_match_temp_97  #1006 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_98  #1006 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_99  #1006 (line in Coconut source)
                if not _coconut_match_kwargs:  #1006 (line in Coconut source)
                    _coconut_match_check_6 = True  #1006 (line in Coconut source)
            if _coconut_match_check_6:  #1006 (line in Coconut source)
                above = _coconut_match_set_name_above  #1006 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #1006 (line in Coconut source)
                args = _coconut_match_set_name_args  #1006 (line in Coconut source)
                if origin in _abstract:  #1006 (line in Coconut source)

                    _coconut_where_decoder_3, _coconut_where_encoder_3 = _both(above, args[0] if args else T.Any)  #1008 (line in Coconut source)
                    return (_abstract[origin](_coconut_where_decoder_3), _encoded_list(_coconut_where_encoder_3))  #1007 (line in Coconut source)

                else:  #1006 (line in Coconut source)
                    _coconut_match_check_6 = False  #1006 (line in Coconut source)

        if not _coconut_match_check_6:  #1009 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #1009 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("above" not in _coconut_match_kwargs):  #1009 (line in Coconut source)
                if _coconut_match_args[1] == tuple:  #1009 (line in Coconut source)
                    _coconut_match_set_name_above = _coconut_match_args[0]  #1009 (line in Coconut source)
                    _coconut_match_temp_100 = _coconut_match_args[2]  #1009 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_100, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_100, _coconut.list) or _coconut.isinstance(_coconut_match_temp_100, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_100) == 2):  #1009 (line in Coconut source)
                        _coconut_match_set_name_tp = _coconut_match_temp_100[0]  #1009 (line in Coconut source)
                        if _coconut_match_temp_100[1] == ...:  #1009 (line in Coconut source)
                            if not _coconut_match_kwargs:  #1009 (line in Coconut source)
                                _coconut_match_check_6 = True  #1009 (line in Coconut source)
            if _coconut_match_check_6:  #1009 (line in Coconut source)
                above = _coconut_match_set_name_above  #1009 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #1009 (line in Coconut source)
                if _coconut_match_check_6 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_100, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_100, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_100, _coconut.str_like_types)):  #1009 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _by_type\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #1009 (line in Coconut source)

                _coconut_where_decoder_4, _coconut_where_encoder_4 = _both(above, tp)  #1012 (line in Coconut source)
                return (list_(_coconut_where_decoder_4).__fmap__(tuple), _encoded_list(_coconut_where_encoder_4))  #1010 (line in Coconut source)


        if not _coconut_match_check_6:  #1013 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #1013 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("above" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("args" in _coconut_match_kwargs)):  #1013 (line in Coconut source)
                if _coconut_match_args[1] == tuple:  #1013 (line in Coconut source)
                    _coconut_match_set_name_above = _coconut_match_args[0]  #1013 (line in Coconut source)
                    _coconut_match_temp_101 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("args")  #1013 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_101  #1013 (line in Coconut source)
                    if not _coconut_match_kwargs:  #1013 (line in Coconut source)
                        _coconut_match_check_6 = True  #1013 (line in Coconut source)
            if _coconut_match_check_6:  #1013 (line in Coconut source)
                above = _coconut_match_set_name_above  #1013 (line in Coconut source)
                args = _coconut_match_set_name_args  #1013 (line in Coconut source)

                return _coconut_tail_call_of(_record_of)(  #1013 (line in Coconut source)
                    above, {f"_{i}": arg for i, arg in enumerate(args, 1)}, tuple)  #1014 (line in Coconut source)

        if not _coconut_match_check_6:  #1016 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #1016 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("above" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("args" in _coconut_match_kwargs)):  #1016 (line in Coconut source)
                _coconut_match_temp_102 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("above")  #1016 (line in Coconut source)
                _coconut_match_temp_103 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("origin")  #1016 (line in Coconut source)
                _coconut_match_temp_104 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("args")  #1016 (line in Coconut source)
                _coconut_match_set_name_above = _coconut_match_temp_102  #1016 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_103  #1016 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_104  #1016 (line in Coconut source)
                if not _coconut_match_kwargs:  #1016 (line in Coconut source)
                    _coconut_match_check_6 = True  #1016 (line in Coconut source)
            if _coconut_match_check_6:  #1016 (line in Coconut source)
                above = _coconut_match_set_name_above  #1016 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #1016 (line in Coconut source)
                args = _coconut_match_set_name_args  #1016 (line in Coconut source)
                if (isinstance)(origin, type) and (issubclass)(origin, T.Mapping):  #1019 (line in Coconut source)

                    (_coconut_where_key_0, _coconut_where_key__0), (_coconut_where_value_0, _coconut_where_value__0) = [_both(above, arg) for arg in args or (str, T.Any)]  #1028 (line in Coconut source)
                    return (map_(_coconut_where_key_0, _coconut_where_value_0).__fmap__(ident if origin is _abc.Mapping else origin),  #1022 (line in Coconut source)
                        _encoded_list(  #1023 (line in Coconut source)
                            _encoded_fields({"mapKey": _coconut_where_key__0, "mapValue": _coconut_where_value__0}, ident)  #1024 (line in Coconut source)
                        ).__contramap__(((lambda _coconut_obj: _coconut_obj.items()) if TYPE_CHECKING else _coconut.operator.methodcaller("items"))))  #1025 (line in Coconut source)

                else:  #1019 (line in Coconut source)
                    _coconut_match_check_6 = False  #1016 (line in Coconut source)

        if not _coconut_match_check_6:  #1030 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #1030 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("above" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("args" in _coconut_match_kwargs)):  #1030 (line in Coconut source)
                if _coconut_match_args[1] == _abc.Callable:  #1030 (line in Coconut source)
                    _coconut_match_set_name_above = _coconut_match_args[0]  #1030 (line in Coconut source)
                    _coconut_match_temp_105 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("args")  #1030 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_105  #1030 (line in Coconut source)
                    if not _coconut_match_kwargs:  #1030 (line in Coconut source)
                        _coconut_match_check_6 = True  #1030 (line in Coconut source)
            if _coconut_match_check_6:  #1030 (line in Coconut source)
                above = _coconut_match_set_name_above  #1030 (line in Coconut source)
                args = _coconut_match_set_name_args  #1030 (line in Coconut source)

                return _coconut_tail_call_of(_function)(above, args)  #1030 (line in Coconut source)

        if not _coconut_match_check_6:  #1031 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #1031 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("above" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("args" in _coconut_match_kwargs)):  #1031 (line in Coconut source)
                if _coconut_match_args[1] == Either:  #1031 (line in Coconut source)
                    _coconut_match_set_name_above = _coconut_match_args[0]  #1031 (line in Coconut source)
                    _coconut_match_temp_106 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("args")  #1031 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_106  #1031 (line in Coconut source)
                    if not _coconut_match_kwargs:  #1031 (line in Coconut source)
                        _coconut_match_check_6 = True  #1031 (line in Coconut source)
            if _coconut_match_check_6:  #1031 (line in Coconut source)
                above = _coconut_match_set_name_above  #1031 (line in Coconut source)
                args = _coconut_match_set_name_args  #1031 (line in Coconut source)

                return _coconut_tail_call_of(_generic)(  #1031 (line in Coconut source)
                    InterpretOptions(singletonConstructors=Bare()), above, Either, args)  #1032 (line in Coconut source)

        if not _coconut_match_check_6:  #1034 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #1034 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("above" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("args" in _coconut_match_kwargs)):  #1034 (line in Coconut source)
                _coconut_match_temp_107 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("above")  #1034 (line in Coconut source)
                _coconut_match_temp_108 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("origin")  #1034 (line in Coconut source)
                _coconut_match_temp_109 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("args")  #1034 (line in Coconut source)
                _coconut_match_set_name_above = _coconut_match_temp_107  #1034 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_108  #1034 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_109  #1034 (line in Coconut source)
                if not _coconut_match_kwargs:  #1034 (line in Coconut source)
                    _coconut_match_check_6 = True  #1034 (line in Coconut source)
            if _coconut_match_check_6:  #1034 (line in Coconut source)
                above = _coconut_match_set_name_above  #1034 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #1034 (line in Coconut source)
                args = _coconut_match_set_name_args  #1034 (line in Coconut source)
                if (isinstance)(origin, type) and (issubclass)(origin, Wrapper):  #1037 (line in Coconut source)

                    _coconut_where_decoder_5, _coconut_where_encoder_5 = _both(  #1040 (line in Coconut source)
                        above, next(iter(field_types(origin, args).values())))  #1041 (line in Coconut source)
                    return (_coconut_where_decoder_5.__fmap__(origin), _coconut_where_encoder_5.__contramap__(((lambda _coconut_obj: _coconut_obj.unwrap()) if TYPE_CHECKING else _coconut.operator.methodcaller("unwrap"))))  #1039 (line in Coconut source)

                else:  #1037 (line in Coconut source)
                    _coconut_match_check_6 = False  #1034 (line in Coconut source)

        if not _coconut_match_check_6:  #1043 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #1043 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs):  #1043 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[1]  #1043 (line in Coconut source)
                if not _coconut_match_kwargs:  #1043 (line in Coconut source)
                    _coconut_match_check_6 = True  #1043 (line in Coconut source)
            if _coconut_match_check_6:  #1043 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #1043 (line in Coconut source)
                if (isinstance)(origin, type) and (issubclass)(origin, _enum.Enum):  #1043 (line in Coconut source)

                    return (alternatives(dict.fromkeys(origin.__members__)).__fmap__(lambda name: origin[name]),  #1044 (line in Coconut source)
                        _encoded_alternatives(dict.fromkeys(origin.__members__), lambda x: (x.name, None)))  #1045 (line in Coconut source)
                else:  #1043 (line in Coconut source)
                    _coconut_match_check_6 = False  #1043 (line in Coconut source)

        if not _coconut_match_check_6:  #1047 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #1047 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("above" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("args" in _coconut_match_kwargs)):  #1047 (line in Coconut source)
                _coconut_match_temp_110 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("above")  #1047 (line in Coconut source)
                _coconut_match_temp_111 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("origin")  #1047 (line in Coconut source)
                _coconut_match_temp_112 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("args")  #1047 (line in Coconut source)
                _coconut_match_set_name_above = _coconut_match_temp_110  #1047 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_111  #1047 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_112  #1047 (line in Coconut source)
                if not _coconut_match_kwargs:  #1047 (line in Coconut source)
                    _coconut_match_check_6 = True  #1047 (line in Coconut source)
            if _coconut_match_check_6:  #1047 (line in Coconut source)
                above = _coconut_match_set_name_above  #1047 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #1047 (line in Coconut source)
                args = _coconut_match_set_name_args  #1047 (line in Coconut source)

                return _coconut_tail_call_of(_knotted)(defaultInterpretOptions, above, origin, args)  #1047 (line in Coconut source)



        if _coconut_match_check_6 is False:  #965 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _by_type', _coconut_match_args, _coconut_match_kwargs)  #965 (line in Coconut source)




def _unwritable(tp: T.Any) -> Encoder[T.Any]:  #1050 (line in Coconut source)
    """An encoder for a type that doesn't have one, which is an error only once it's used."""  #1051 (line in Coconut source)
    return Encoder(lambda _: noInstance("ToDhall", tp), Builtin("_"))  #1052 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unwritable)  #1050 (line in Coconut source)


def _defined(above: _Above, origin: T.Any, args: T.Tuple[T.Any, ...]) -> _Both:  #1055 (line in Coconut source)
    """What a type defines, and the rest from its fields."""  #1056 (line in Coconut source)
    _coconut_where_others_0 = lambda: _knotted(defaultInterpretOptions, above, origin, args)  #1065 (line in Coconut source)


    return (  #1057 (line in Coconut source)
        method(  #1058 (line in Coconut source)
            origin, "__fromDhall__"  #1059 (line in Coconut source)
        )() if (defines)(origin, "__fromDhall__") else _coconut_where_others_0()[0],  #1060 (line in Coconut source)
        method(origin, "__toDhall__")() if (defines)(origin, "__toDhall__") else _coconut_where_others_0()[1])  #1061 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_defined)  #1055 (line in Coconut source)


def _record_of(  #1068 (line in Coconut source)
    above: _Above,  #1069 (line in Coconut source)
    types: T.Mapping[str, T.Any],  #1070 (line in Coconut source)
    make: _coconut.typing.Callable[[T.Any], T.Any]  #1071 (line in Coconut source)
    ) -> _Both:  #1072 (line in Coconut source)
    """A record, and a function from a list of its values."""  #1073 (line in Coconut source)
    _coconut_where_both_0 = {name: _both(above, tp) for name, tp in types.items()}  #1078 (line in Coconut source)


    return (  #1074 (line in Coconut source)
        fields({name: x for name, (x, _) in _coconut_where_both_0.items()}, make),  #1075 (line in Coconut source)
        _encoded_fields({name: x for name, (_, x) in _coconut_where_both_0.items()}, ident))  #1076 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_record_of)  #1068 (line in Coconut source)


def _function(above: _Above, args: T.Tuple[T.Any, ...]) -> _Both:  #1081 (line in Coconut source)
    """A function, which takes each of its arguments in turn in Dhall."""  #1082 (line in Coconut source)
    if len(args) != 2 or args[0] is ...:  #1083 (line in Coconut source)
        raise TypeError(  #1084 (line in Coconut source)
            "a function in Dhall needs the types of its arguments and its result")  #1085 (line in Coconut source)
    arguments = [_both(above, arg) for arg in args[0]]  #1087 (line in Coconut source)
    curried_ = reduce(  #1088 (line in Coconut source)
        lambda decoder, both: function(both[1], both[0].expected, decoder),  #1089 (line in Coconut source)
        reversed(arguments),  #1090 (line in Coconut source)
        _both(above, args[1])[0])  #1091 (line in Coconut source)
    return (  #1093 (line in Coconut source)
        curried_ if len(arguments) == 1 else curried_.__fmap__(  #1094 (line in Coconut source)
            lambda func: lambda *xs: reduce(call, xs, func)),  #1095 (line in Coconut source)
        _unwritable("a function"))  #1097 (line in Coconut source)


# Data types and unions:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_function)  #1081 (line in Coconut source)


@_coconut_tco  #1104 (line in Coconut source)
def _constructor(  #1104 (line in Coconut source)
    options: InterpretOptions,  #1105 (line in Coconut source)
    above: _Above,  #1106 (line in Coconut source)
    con: T.Any,  #1107 (line in Coconut source)
    args: T.Tuple[T.Any, ...],  #1108 (line in Coconut source)
    owner: T.Any  #1109 (line in Coconut source)
    ) -> _Both:  #1110 (line in Coconut source)
    """What's in a constructor."""  #1111 (line in Coconut source)
    types = field_types(con, args, owner)  #1112 (line in Coconut source)
    if owner is not None and len(types) == 1 and options.singletonConstructors == Bare():  #1113 (line in Coconut source)
        decoder, encoder = _both(above, next(iter(types.values())))  #1114 (line in Coconut source)
        return (decoder.__fmap__(con), encoder.__contramap__(_coconut.operator.itemgetter((0))))  #1115 (line in Coconut source)
    names = {options.fieldModifier(name): tp for name, tp in types.items()}  #1116 (line in Coconut source)
    return _coconut_tail_call_of(_record_of)(above, names, lambda xs: con(*xs))  #1117 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_constructor)  #1104 (line in Coconut source)


@_coconut_tco  #1120 (line in Coconut source)
def _generic(  #1120 (line in Coconut source)
    options: InterpretOptions,  #1121 (line in Coconut source)
    above: _Above,  #1122 (line in Coconut source)
    origin: T.Any,  #1123 (line in Coconut source)
    args: T.Tuple[T.Any, ...]  #1124 (line in Coconut source)
    ) -> _Both:  #1125 (line in Coconut source)
    """A data type from its fields."""  #1126 (line in Coconut source)
    variants = getattr(origin, "__union_variants__", None)  #1127 (line in Coconut source)
    if variants is None:  #1128 (line in Coconut source)
        if not (hasattr)(origin, "_fields"):  #1129 (line in Coconut source)
            return _coconut_tail_call_of(noInstance)("FromDhall", origin)  #1130 (line in Coconut source)
        return _coconut_tail_call_of(_constructor)(options, above, origin, args, None)  #1131 (line in Coconut source)
    constructors = {options.constructorModifier(con.__name__): con for con in variants}  #1132 (line in Coconut source)
    both = {  #1133 (line in Coconut source)
        name: _constructor(options, above, con, args, origin) if con._fields else None  #1134 (line in Coconut source)
        for name, con in constructors.items()}  #1135 (line in Coconut source)
    names = {con: name for name, con in constructors.items()}  #1137 (line in Coconut source)
    return (  #1138 (line in Coconut source)
        alternatives({  #1139 (line in Coconut source)
            name: x[0] if x is not None else None for name, x in both.items()  #1140 (line in Coconut source)
        }).__fmap__(lambda x: constructors[x]() if (isinstance)(x, str) and x in constructors else x),  #1141 (line in Coconut source)
        _encoded_alternatives(  #1142 (line in Coconut source)
            {name: x[1] if x is not None else None for name, x in both.items()},  #1143 (line in Coconut source)
            lambda x: (names[type(x)], x)))  #1144 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_generic)  #1120 (line in Coconut source)


def _inside(name: str, whole: _coconut.typing.Callable[[], _Both]) -> _Both:  #1149 (line in Coconut source)
    """A type inside of itself: a variable, whose values are made by another one."""  #1150 (line in Coconut source)
    if TYPE_CHECKING:  #1155 (line in Coconut source)
        @_coconut_tco  #1155 (line in Coconut source)
        def _coconut_where_extract_0(e: Expr) -> Extractor[T.Any]:  #1155 (line in Coconut source)

            _coconut_case_fields_36 = _coconut_match_fields(None, App, 'App', 2)  # type: _coconut_matched_fields  #1157 (line in Coconut source)
            _coconut_case_fields_37 = _coconut_match_fields(None, Var, 'Var', 2)  # type: _coconut_matched_fields  #1157 (line in Coconut source)
            if _coconut.isinstance(e, App) and _coconut.bool():  #1157 (line in Coconut source)
                _coconut_case_item_25 = _coconut.fields_of(App)(e)[0]  #1157 (line in Coconut source)
                assert _coconut.isinstance(_coconut_case_item_25, Var)  #1157 (line in Coconut source)
                _coconut_case_item_26 = _coconut.fields_of(Var)(_coconut_case_item_25)[1]  #1157 (line in Coconut source)
                assert _coconut_case_item_26 == 0  #1157 (line in Coconut source)
                x = _coconut.fields_of(App)(e)[1]  #1157 (line in Coconut source)
                return whole()[0].extract(x)  #1157 (line in Coconut source)
            return typeError(Var(name), e)  #1158 (line in Coconut source)


    else:  #1155 (line in Coconut source)
        @_coconut_tco  #1155 (line in Coconut source)
        @_coconut_match_params('0 e', {"e": 'Expr', "return": 'Extractor[T.Any]'}, closure={"Expr": lambda: Expr, "Extractor": lambda: Extractor, "T": lambda: T})  #1155 (line in Coconut source)
        def _coconut_where_extract_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1155 (line in Coconut source)

            _coconut_match_check_7 = False  # type: _coconut.bool  #1155 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1155 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1155 (line in Coconut source)
            if not _coconut_match_check_7:  #1157 (line in Coconut source)
                if _coconut_match_args_len == 1:  #1157 (line in Coconut source)
                    _coconut_match_temp_113 = _coconut_match_args[0]  #1157 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_113, App):  #1157 (line in Coconut source)
                        _coconut_match_temp_114 = _coconut_match_fields(_coconut_match_temp_113, App, 'App', 2)  # type: _coconut_matched_fields  #1157 (line in Coconut source)
                        if _coconut_match_temp_114 is not None:  #1157 (line in Coconut source)
                            _coconut_match_temp_115 = _coconut_match_temp_114[0]  #1157 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_114[1]  #1157 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_115, Var):  #1157 (line in Coconut source)
                                _coconut_match_temp_116 = _coconut_match_fields(_coconut_match_temp_115, Var, 'Var', 2)  # type: _coconut_matched_fields  #1157 (line in Coconut source)
                                if (_coconut_match_temp_116 is not None) and (_coconut_match_temp_116[1] == 0):  #1157 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #1157 (line in Coconut source)
                                        _coconut_match_check_7 = True  #1157 (line in Coconut source)
                if _coconut_match_check_7:  #1157 (line in Coconut source)
                    x = _coconut_match_set_name_x  #1157 (line in Coconut source)

                    return _coconut_tail_call_of(whole()[0].extract)(x)  #1157 (line in Coconut source)

            if not _coconut_match_check_7:  #1158 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("e" in _coconut_match_kwargs)):  #1158 (line in Coconut source)
                    _coconut_match_temp_117 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("e")  #1158 (line in Coconut source)
                    _coconut_match_set_name_e = _coconut_match_temp_117  #1158 (line in Coconut source)
                    if not _coconut_match_kwargs:  #1158 (line in Coconut source)
                        _coconut_match_check_7 = True  #1158 (line in Coconut source)
                if _coconut_match_check_7:  #1158 (line in Coconut source)
                    e = _coconut_match_set_name_e  #1158 (line in Coconut source)

                    return _coconut_tail_call_of(typeError)(Var(name), e)  #1158 (line in Coconut source)



            if _coconut_match_check_7 is False:  #1155 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def extract', _coconut_match_args, _coconut_match_kwargs)  #1155 (line in Coconut source)




    return (  #1151 (line in Coconut source)
        Decoder(_coconut_where_extract_0, Var(name)),  #1152 (line in Coconut source)
        Encoder(lambda x: App(Var(f"make {name}"), whole()[1].embed(x)), Var(name)))  #1153 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_inside)  #1149 (line in Coconut source)


def _knotted(  #1161 (line in Coconut source)
    options: InterpretOptions,  #1162 (line in Coconut source)
    above: _Above,  #1163 (line in Coconut source)
    origin: T.Any,  #1164 (line in Coconut source)
    args: T.Tuple[T.Any, ...]  #1165 (line in Coconut source)
    ) -> _Both:  #1166 (line in Coconut source)
    """
    A data type from its fields. If it's inside of itself, it's a function of a
    type for its values, and of what makes one from a layer:

        ∀(Tree : Type) → ∀(make : < Leaf | Node : { left : Tree, right : Tree } > → Tree) → Tree
    """  #1172 (line in Coconut source)
    name = f"{getattr(origin, '__name__', 'result')}{len(above) or ''}"  #1173 (line in Coconut source)
    make = f"make {name}"  #1174 (line in Coconut source)
    whole = _generic(  #1175 (line in Coconut source)
        options, {**above, _key(origin, args): (name, lambda: whole)}, origin, args)  #1176 (line in Coconut source)
    decoder, encoder = whole  #1178 (line in Coconut source)
    if not freeIn(name, 0, decoder.expected):  #1179 (line in Coconut source)
        return whole  #1180 (line in Coconut source)
    @_coconut_tco  #1181 (line in Coconut source)
    def extract(e: Expr) -> Extractor[T.Any]:  #1181 (line in Coconut source)
        return _coconut_tail_call_of(_inside(name, lambda: whole)[0].extract)(  #1181 (line in Coconut source)
            normalize(App(App(e, Var(name)), Var(make))))  #1182 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(extract, None, lambda: {"Expr": lambda: Expr, "Extractor": lambda: Extractor, "T": lambda: T})  #1181 (line in Coconut source)


    @_coconut_tco  #1184 (line in Coconut source)
    def typed(layer: Expr) -> Expr:  #1184 (line in Coconut source)
        return _coconut_tail_call_of(Pi)(  #1184 (line in Coconut source)
            name, Const("Type"), Pi(make, Pi("_", layer, Var(name)), Var(name)))  #1185 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(typed, None, lambda: {"Expr": lambda: Expr})  #1184 (line in Coconut source)


    return (  #1187 (line in Coconut source)
        Decoder(extract, typed(decoder.expected)),  #1188 (line in Coconut source)
        Encoder(  #1189 (line in Coconut source)
            lambda x: Lam(  #1190 (line in Coconut source)
                name,  #1191 (line in Coconut source)
                Const("Type"),  #1192 (line in Coconut source)
                Lam(  #1193 (line in Coconut source)
                    make,  #1194 (line in Coconut source)
                    Pi("_", encoder.declared, Var(name)),  #1195 (line in Coconut source)
                    App(Var(make), encoder.embed(x)))),  #1196 (line in Coconut source)
            typed(encoder.declared)))  #1199 (line in Coconut source)


# Any type:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_knotted)  #1161 (line in Coconut source)


if TYPE_CHECKING:  #1207 (line in Coconut source)
    @_coconut_tco  #1207 (line in Coconut source)
    def _dynamic(e: Expr) -> Extractor[T.Any]:  #1207 (line in Coconut source)

        _coconut_case_fields_38 = _coconut_match_fields(None, BoolLit, 'BoolLit', 1)  # type: _coconut_matched_fields  #1209 (line in Coconut source)
        _coconut_case_fields_39 = _coconut_match_fields(None, NaturalLit, 'NaturalLit', 1)  # type: _coconut_matched_fields  #1209 (line in Coconut source)
        _coconut_case_fields_40 = _coconut_match_fields(None, IntegerLit, 'IntegerLit', 1)  # type: _coconut_matched_fields  #1209 (line in Coconut source)
        _coconut_case_fields_41 = _coconut_match_fields(None, DoubleLit, 'DoubleLit', 1)  # type: _coconut_matched_fields  #1209 (line in Coconut source)
        _coconut_case_fields_42 = _coconut_match_fields(None, BytesLit, 'BytesLit', 1)  # type: _coconut_matched_fields  #1209 (line in Coconut source)
        _coconut_case_fields_43 = _coconut_match_fields(None, TextLit, 'TextLit', 2)  # type: _coconut_matched_fields  #1209 (line in Coconut source)
        _coconut_case_fields_44 = _coconut_match_fields(None, ListLit, 'ListLit', 2)  # type: _coconut_matched_fields  #1214 (line in Coconut source)
        _coconut_case_fields_45 = _coconut_match_fields(None, RecordLit, 'RecordLit', 1)  # type: _coconut_matched_fields  #1215 (line in Coconut source)
        _coconut_case_fields_46 = _coconut_match_fields(None, Some, 'Some', 1)  # type: _coconut_matched_fields  #1218 (line in Coconut source)
        _coconut_case_fields_47 = _coconut_match_fields(None, App, 'App', 2)  # type: _coconut_matched_fields  #1219 (line in Coconut source)
        _coconut_case_fields_48 = _coconut_match_fields(None, Builtin, 'Builtin', 1)  # type: _coconut_matched_fields  #1219 (line in Coconut source)
        _coconut_case_fields_49 = _coconut_match_fields(None, Field, 'Field', 2)  # type: _coconut_matched_fields  #1220 (line in Coconut source)
        _coconut_case_fields_50 = _coconut_match_fields(None, Union, 'Union', 1)  # type: _coconut_matched_fields  #1220 (line in Coconut source)
        _coconut_case_fields_51 = _coconut_match_fields(None, App, 'App', 2)  # type: _coconut_matched_fields  #1221 (line in Coconut source)
        _coconut_case_fields_52 = _coconut_match_fields(None, Field, 'Field', 2)  # type: _coconut_matched_fields  #1221 (line in Coconut source)
        _coconut_case_fields_53 = _coconut_match_fields(None, Union, 'Union', 1)  # type: _coconut_matched_fields  #1221 (line in Coconut source)
        _coconut_case_fields_54 = _coconut_match_fields(None, DateLiteral, 'DateLiteral', 3)  # type: _coconut_matched_fields  #1222 (line in Coconut source)
        _coconut_case_fields_55 = _coconut_match_fields(None, TimeLiteral, 'TimeLiteral', 4)  # type: _coconut_matched_fields  #1223 (line in Coconut source)
        _coconut_case_fields_56 = _coconut_match_fields(None, TimeZoneLiteral, 'TimeZoneLiteral', 1)  # type: _coconut_matched_fields  #1224 (line in Coconut source)
        if (_coconut.isinstance(e, BoolLit) or _coconut.isinstance(e, NaturalLit) or _coconut.isinstance(e, IntegerLit) or _coconut.isinstance(e, DoubleLit) or _coconut.isinstance(e, BytesLit) or _coconut.isinstance(e,  #1210 (line in Coconut source)
            TextLit)) and _coconut.bool():  #1212 (line in Coconut source)
            _coconut_case_x_2 = _coconut_sentinel  #1209 (line in Coconut source)
            return Success(_coconut_case_x_2)  #1213 (line in Coconut source)
        if _coconut.isinstance(e, ListLit):  #1214 (line in Coconut source)
            items = _coconut_sentinel  #1214 (line in Coconut source)
            return _collected(map(_dynamic, items))  #1214 (line in Coconut source)
        if _coconut.isinstance(e, RecordLit):  #1215 (line in Coconut source)
            xs = _coconut_sentinel  #1215 (line in Coconut source)
            return _collected(map(_dynamic, xs.values())).__fmap__(  #1215 (line in Coconut source)
                lambda values: dict(zip(xs, values)))  #1216 (line in Coconut source)
        if _coconut.isinstance(e, Some):  #1218 (line in Coconut source)
            _coconut_case_x_3 = _coconut_sentinel  #1218 (line in Coconut source)
            return _dynamic(_coconut_case_x_3)  #1218 (line in Coconut source)
        if _coconut.isinstance(e, App) and _coconut.bool():  #1219 (line in Coconut source)
            _coconut_case_item_27 = _coconut.fields_of(App)(e)[0]  #1219 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_27, Builtin)  #1219 (line in Coconut source)
            _coconut_case_item_28 = _coconut.fields_of(Builtin)(_coconut_case_item_27)[0]  #1219 (line in Coconut source)
            assert _coconut_case_item_28 == "None"  #1219 (line in Coconut source)
            return Success(None)  #1219 (line in Coconut source)
        if _coconut.isinstance(e, Field) and _coconut.bool():  #1220 (line in Coconut source)
            name = _coconut_sentinel  #1220 (line in Coconut source)
            _coconut_case_item_29 = _coconut.fields_of(Field)(e)[0]  #1220 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_29, Union)  #1220 (line in Coconut source)
            return Success(name)  #1220 (line in Coconut source)
        if _coconut.isinstance(e, App) and _coconut.bool():  #1221 (line in Coconut source)
            _coconut_case_x_4 = _coconut_sentinel  #1221 (line in Coconut source)
            _coconut_case_item_30 = _coconut.fields_of(App)(e)[0]  #1221 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_30, Field)  #1221 (line in Coconut source)
            _coconut_case_item_31 = _coconut.fields_of(Field)(_coconut_case_item_30)[0]  #1221 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_31, Union)  #1221 (line in Coconut source)
            return _dynamic(_coconut_case_x_4)  #1221 (line in Coconut source)
        if _coconut.isinstance(e, DateLiteral):  #1222 (line in Coconut source)
            _coconut_case_e_2 = _coconut_sentinel  #1222 (line in Coconut source)
            return day.extract(_coconut_case_e_2)  #1222 (line in Coconut source)
        if _coconut.isinstance(e, TimeLiteral):  #1223 (line in Coconut source)
            _coconut_case_e_3 = _coconut_sentinel  #1223 (line in Coconut source)
            return timeOfDay.extract(_coconut_case_e_3)  #1223 (line in Coconut source)
        if _coconut.isinstance(e, TimeZoneLiteral):  #1224 (line in Coconut source)
            _coconut_case_e_4 = _coconut_sentinel  #1224 (line in Coconut source)
            return timeZone.extract(_coconut_case_e_4)  #1224 (line in Coconut source)
        _coconut_case_e_5 = _coconut_sentinel  #1225 (line in Coconut source)
        return typeError(Builtin("_"), _coconut_case_e_5)  #1225 (line in Coconut source)


#: what a T.Any is: a value of Python's own types for any expression that isn't a function or a type
else:  #1207 (line in Coconut source)
    @_coconut_tco  #1207 (line in Coconut source)
    @_coconut_match_params('0 e', {"e": 'Expr', "return": 'Extractor[T.Any]'})  #1207 (line in Coconut source)
    def _dynamic(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1207 (line in Coconut source)

        _coconut_match_check_8 = False  # type: _coconut.bool  #1207 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1207 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1207 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #1207 (line in Coconut source)
        if not _coconut_match_check_8:  #1209 (line in Coconut source)
            if _coconut_match_args_len == 1:  #1209 (line in Coconut source)
                _coconut_match_temp_118 = _coconut_match_args[0]  #1209 (line in Coconut source)
                if not _coconut_match_kwargs:  #1209 (line in Coconut source)
                    _coconut_match_check_8 = True  #1209 (line in Coconut source)
            _coconut_match_temp_119 = False  #1209 (line in Coconut source)
            if _coconut_match_check_8:  #1209 (line in Coconut source)
                _coconut_match_check_8 = False  #1209 (line in Coconut source)
                if not _coconut_match_check_8:  #1209 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_118, BoolLit):  #1209 (line in Coconut source)
                        _coconut_match_temp_120 = _coconut_match_fields(_coconut_match_temp_118, BoolLit, 'BoolLit', 1)  # type: _coconut_matched_fields  #1209 (line in Coconut source)
                        if _coconut_match_temp_120 is not None:  #1209 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_120[0]  #1209 (line in Coconut source)
                            _coconut_match_check_8 = True  #1209 (line in Coconut source)
                    if _coconut_match_check_8:  #1209 (line in Coconut source)
                        x = _coconut_match_set_name_x  #1209 (line in Coconut source)

                if not _coconut_match_check_8:  #1209 (line in Coconut source)
                    _coconut_match_temp_121 = _coconut_match_temp_118  #1209 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_121, NaturalLit):  #1209 (line in Coconut source)
                        _coconut_match_temp_122 = _coconut_match_fields(_coconut_match_temp_121, NaturalLit, 'NaturalLit', 1)  # type: _coconut_matched_fields  #1209 (line in Coconut source)
                        if _coconut_match_temp_122 is not None:  #1209 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_122[0]  #1209 (line in Coconut source)
                            _coconut_match_check_8 = True  #1209 (line in Coconut source)
                    if _coconut_match_check_8:  #1209 (line in Coconut source)
                        x = _coconut_match_set_name_x  #1209 (line in Coconut source)

                if not _coconut_match_check_8:  #1209 (line in Coconut source)
                    _coconut_match_temp_123 = _coconut_match_temp_118  #1209 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_123, IntegerLit):  #1209 (line in Coconut source)
                        _coconut_match_temp_124 = _coconut_match_fields(_coconut_match_temp_123, IntegerLit, 'IntegerLit', 1)  # type: _coconut_matched_fields  #1209 (line in Coconut source)
                        if _coconut_match_temp_124 is not None:  #1209 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_124[0]  #1209 (line in Coconut source)
                            _coconut_match_check_8 = True  #1209 (line in Coconut source)
                    if _coconut_match_check_8:  #1209 (line in Coconut source)
                        x = _coconut_match_set_name_x  #1209 (line in Coconut source)

                if not _coconut_match_check_8:  #1209 (line in Coconut source)
                    _coconut_match_temp_125 = _coconut_match_temp_118  #1209 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_125, DoubleLit):  #1209 (line in Coconut source)
                        _coconut_match_temp_126 = _coconut_match_fields(_coconut_match_temp_125, DoubleLit, 'DoubleLit', 1)  # type: _coconut_matched_fields  #1209 (line in Coconut source)
                        if _coconut_match_temp_126 is not None:  #1209 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_126[0]  #1209 (line in Coconut source)
                            _coconut_match_check_8 = True  #1209 (line in Coconut source)
                    if _coconut_match_check_8:  #1209 (line in Coconut source)
                        x = _coconut_match_set_name_x  #1209 (line in Coconut source)

                if not _coconut_match_check_8:  #1209 (line in Coconut source)
                    _coconut_match_temp_127 = _coconut_match_temp_118  #1209 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_127, BytesLit):  #1209 (line in Coconut source)
                        _coconut_match_temp_128 = _coconut_match_fields(_coconut_match_temp_127, BytesLit, 'BytesLit', 1)  # type: _coconut_matched_fields  #1209 (line in Coconut source)
                        if _coconut_match_temp_128 is not None:  #1209 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_128[0]  #1209 (line in Coconut source)
                            _coconut_match_check_8 = True  #1209 (line in Coconut source)
                    if _coconut_match_check_8:  #1209 (line in Coconut source)
                        x = _coconut_match_set_name_x  #1209 (line in Coconut source)

                if not _coconut_match_check_8:  #1209 (line in Coconut source)
                    _coconut_match_temp_129 = _coconut_match_temp_118  #1209 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_129, TextLit):  #1209 (line in Coconut source)
                        _coconut_match_temp_130 = _coconut_match_fields(_coconut_match_temp_129, TextLit, 'TextLit', 2)  # type: _coconut_matched_fields  #1209 (line in Coconut source)
                        if _coconut_match_temp_130 is not None:  #1209 (line in Coconut source)
                            _coconut_match_temp_131 = _coconut_match_temp_130[0]  #1209 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_130[1]  #1209 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_match_temp_131, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_131, _coconut.list) or _coconut.isinstance(_coconut_match_temp_131, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_131) == 0):  #1209 (line in Coconut source)
                                _coconut_match_check_8 = True  #1209 (line in Coconut source)
                    if _coconut_match_check_8:  #1209 (line in Coconut source)
                        x = _coconut_match_set_name_x  #1209 (line in Coconut source)
                    if _coconut_match_check_8 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_131, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_131, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_131, _coconut.str_like_types)):  #1209 (line in Coconut source)
                        _coconut_match_temp_119 = True  #1209 (line in Coconut source)

            if _coconut_match_check_8:  #1209 (line in Coconut source)
                if _coconut_match_check_8 and not TYPE_CHECKING and (_coconut_match_temp_119):  #1209 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _dynamic\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #1209 (line in Coconut source)

                return _coconut_tail_call_of(Success)(x)  #1213 (line in Coconut source)

        if not _coconut_match_check_8:  #1214 (line in Coconut source)
            if _coconut_match_args_len == 1:  #1214 (line in Coconut source)
                _coconut_match_temp_132 = _coconut_match_args[0]  #1214 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_132, ListLit):  #1214 (line in Coconut source)
                    _coconut_match_temp_133 = _coconut_match_fields(_coconut_match_temp_132, ListLit, 'ListLit', 2)  # type: _coconut_matched_fields  #1214 (line in Coconut source)
                    if _coconut_match_temp_133 is not None:  #1214 (line in Coconut source)
                        _coconut_match_set_name_items = _coconut_match_temp_133[1]  #1214 (line in Coconut source)
                        if not _coconut_match_kwargs:  #1214 (line in Coconut source)
                            _coconut_match_check_8 = True  #1214 (line in Coconut source)
            if _coconut_match_check_8:  #1214 (line in Coconut source)
                items = _coconut_match_set_name_items  #1214 (line in Coconut source)

                return _coconut_tail_call_of(_collected)(map(_dynamic, items))  #1214 (line in Coconut source)

        if not _coconut_match_check_8:  #1215 (line in Coconut source)
            if _coconut_match_args_len == 1:  #1215 (line in Coconut source)
                _coconut_match_temp_134 = _coconut_match_args[0]  #1215 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_134, RecordLit):  #1215 (line in Coconut source)
                    _coconut_match_temp_135 = _coconut_match_fields(_coconut_match_temp_134, RecordLit, 'RecordLit', 1)  # type: _coconut_matched_fields  #1215 (line in Coconut source)
                    if _coconut_match_temp_135 is not None:  #1215 (line in Coconut source)
                        _coconut_match_set_name_xs = _coconut_match_temp_135[0]  #1215 (line in Coconut source)
                        if not _coconut_match_kwargs:  #1215 (line in Coconut source)
                            _coconut_match_check_8 = True  #1215 (line in Coconut source)
            if _coconut_match_check_8:  #1215 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #1215 (line in Coconut source)

                return _coconut_tail_call_of(_collected(map(_dynamic, xs.values())).__fmap__)(  #1215 (line in Coconut source)
                    lambda values: dict(zip(xs, values)))  #1216 (line in Coconut source)

        if not _coconut_match_check_8:  #1218 (line in Coconut source)
            if _coconut_match_args_len == 1:  #1218 (line in Coconut source)
                _coconut_match_temp_136 = _coconut_match_args[0]  #1218 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_136, Some):  #1218 (line in Coconut source)
                    _coconut_match_temp_137 = _coconut_match_fields(_coconut_match_temp_136, Some, 'Some', 1)  # type: _coconut_matched_fields  #1218 (line in Coconut source)
                    if _coconut_match_temp_137 is not None:  #1218 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_137[0]  #1218 (line in Coconut source)
                        if not _coconut_match_kwargs:  #1218 (line in Coconut source)
                            _coconut_match_check_8 = True  #1218 (line in Coconut source)
            if _coconut_match_check_8:  #1218 (line in Coconut source)
                x = _coconut_match_set_name_x  #1218 (line in Coconut source)

                return _coconut_tail_call_of(_dynamic)(x)  #1218 (line in Coconut source)

        if not _coconut_match_check_8:  #1219 (line in Coconut source)
            if _coconut_match_args_len == 1:  #1219 (line in Coconut source)
                _coconut_match_temp_138 = _coconut_match_args[0]  #1219 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_138, App):  #1219 (line in Coconut source)
                    _coconut_match_temp_139 = _coconut_match_fields(_coconut_match_temp_138, App, 'App', 2)  # type: _coconut_matched_fields  #1219 (line in Coconut source)
                    if _coconut_match_temp_139 is not None:  #1219 (line in Coconut source)
                        _coconut_match_temp_140 = _coconut_match_temp_139[0]  #1219 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_140, Builtin):  #1219 (line in Coconut source)
                            _coconut_match_temp_141 = _coconut_match_fields(_coconut_match_temp_140, Builtin, 'Builtin', 1)  # type: _coconut_matched_fields  #1219 (line in Coconut source)
                            if (_coconut_match_temp_141 is not None) and (_coconut_match_temp_141[0] == "None"):  #1219 (line in Coconut source)
                                if not _coconut_match_kwargs:  #1219 (line in Coconut source)
                                    _coconut_match_check_8 = True  #1219 (line in Coconut source)
            if _coconut_match_check_8:  #1219 (line in Coconut source)

                return _coconut_tail_call_of(Success)(None)  #1219 (line in Coconut source)

        if not _coconut_match_check_8:  #1220 (line in Coconut source)
            if _coconut_match_args_len == 1:  #1220 (line in Coconut source)
                _coconut_match_temp_142 = _coconut_match_args[0]  #1220 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_142, Field):  #1220 (line in Coconut source)
                    _coconut_match_temp_143 = _coconut_match_fields(_coconut_match_temp_142, Field, 'Field', 2)  # type: _coconut_matched_fields  #1220 (line in Coconut source)
                    if _coconut_match_temp_143 is not None:  #1220 (line in Coconut source)
                        _coconut_match_temp_144 = _coconut_match_temp_143[0]  #1220 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_143[1]  #1220 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_144, Union):  #1220 (line in Coconut source)
                            _coconut_match_temp_145 = _coconut_match_fields(_coconut_match_temp_144, Union, 'Union', 1)  # type: _coconut_matched_fields  #1220 (line in Coconut source)
                            if _coconut_match_temp_145 is not None:  #1220 (line in Coconut source)
                                if not _coconut_match_kwargs:  #1220 (line in Coconut source)
                                    _coconut_match_check_8 = True  #1220 (line in Coconut source)
            if _coconut_match_check_8:  #1220 (line in Coconut source)
                name = _coconut_match_set_name_name  #1220 (line in Coconut source)

                return _coconut_tail_call_of(Success)(name)  #1220 (line in Coconut source)

        if not _coconut_match_check_8:  #1221 (line in Coconut source)
            if _coconut_match_args_len == 1:  #1221 (line in Coconut source)
                _coconut_match_temp_146 = _coconut_match_args[0]  #1221 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_146, App):  #1221 (line in Coconut source)
                    _coconut_match_temp_147 = _coconut_match_fields(_coconut_match_temp_146, App, 'App', 2)  # type: _coconut_matched_fields  #1221 (line in Coconut source)
                    if _coconut_match_temp_147 is not None:  #1221 (line in Coconut source)
                        _coconut_match_temp_148 = _coconut_match_temp_147[0]  #1221 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_147[1]  #1221 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_148, Field):  #1221 (line in Coconut source)
                            _coconut_match_temp_149 = _coconut_match_fields(_coconut_match_temp_148, Field, 'Field', 2)  # type: _coconut_matched_fields  #1221 (line in Coconut source)
                            if _coconut_match_temp_149 is not None:  #1221 (line in Coconut source)
                                _coconut_match_temp_150 = _coconut_match_temp_149[0]  #1221 (line in Coconut source)
                                if _coconut.isinstance(_coconut_match_temp_150, Union):  #1221 (line in Coconut source)
                                    _coconut_match_temp_151 = _coconut_match_fields(_coconut_match_temp_150, Union, 'Union', 1)  # type: _coconut_matched_fields  #1221 (line in Coconut source)
                                    if _coconut_match_temp_151 is not None:  #1221 (line in Coconut source)
                                        if not _coconut_match_kwargs:  #1221 (line in Coconut source)
                                            _coconut_match_check_8 = True  #1221 (line in Coconut source)
            if _coconut_match_check_8:  #1221 (line in Coconut source)
                x = _coconut_match_set_name_x  #1221 (line in Coconut source)

                return _coconut_tail_call_of(_dynamic)(x)  #1221 (line in Coconut source)

        if not _coconut_match_check_8:  #1222 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #1222 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("e" in _coconut_match_kwargs)):  #1222 (line in Coconut source)
                _coconut_match_temp_152 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("e")  #1222 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_152, DateLiteral):  #1222 (line in Coconut source)
                    _coconut_match_set_name_e = _coconut_match_temp_152  #1222 (line in Coconut source)
                    _coconut_match_temp_153 = _coconut_match_fields(_coconut_match_temp_152, DateLiteral, 'DateLiteral', 3)  # type: _coconut_matched_fields  #1222 (line in Coconut source)
                    if _coconut_match_temp_153 is not None:  #1222 (line in Coconut source)
                        if not _coconut_match_kwargs:  #1222 (line in Coconut source)
                            _coconut_match_check_8 = True  #1222 (line in Coconut source)
            if _coconut_match_check_8:  #1222 (line in Coconut source)
                e = _coconut_match_set_name_e  #1222 (line in Coconut source)

                return _coconut_tail_call_of(day.extract)(e)  #1222 (line in Coconut source)

        if not _coconut_match_check_8:  #1223 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #1223 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("e" in _coconut_match_kwargs)):  #1223 (line in Coconut source)
                _coconut_match_temp_154 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("e")  #1223 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_154, TimeLiteral):  #1223 (line in Coconut source)
                    _coconut_match_set_name_e = _coconut_match_temp_154  #1223 (line in Coconut source)
                    _coconut_match_temp_155 = _coconut_match_fields(_coconut_match_temp_154, TimeLiteral, 'TimeLiteral', 4)  # type: _coconut_matched_fields  #1223 (line in Coconut source)
                    if _coconut_match_temp_155 is not None:  #1223 (line in Coconut source)
                        if not _coconut_match_kwargs:  #1223 (line in Coconut source)
                            _coconut_match_check_8 = True  #1223 (line in Coconut source)
            if _coconut_match_check_8:  #1223 (line in Coconut source)
                e = _coconut_match_set_name_e  #1223 (line in Coconut source)

                return _coconut_tail_call_of(timeOfDay.extract)(e)  #1223 (line in Coconut source)

        if not _coconut_match_check_8:  #1224 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #1224 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("e" in _coconut_match_kwargs)):  #1224 (line in Coconut source)
                _coconut_match_temp_156 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("e")  #1224 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_156, TimeZoneLiteral):  #1224 (line in Coconut source)
                    _coconut_match_set_name_e = _coconut_match_temp_156  #1224 (line in Coconut source)
                    _coconut_match_temp_157 = _coconut_match_fields(_coconut_match_temp_156, TimeZoneLiteral, 'TimeZoneLiteral', 1)  # type: _coconut_matched_fields  #1224 (line in Coconut source)
                    if _coconut_match_temp_157 is not None:  #1224 (line in Coconut source)
                        if not _coconut_match_kwargs:  #1224 (line in Coconut source)
                            _coconut_match_check_8 = True  #1224 (line in Coconut source)
            if _coconut_match_check_8:  #1224 (line in Coconut source)
                e = _coconut_match_set_name_e  #1224 (line in Coconut source)

                return _coconut_tail_call_of(timeZone.extract)(e)  #1224 (line in Coconut source)

        if not _coconut_match_check_8:  #1225 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #1225 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("e" in _coconut_match_kwargs)):  #1225 (line in Coconut source)
                _coconut_match_temp_158 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("e")  #1225 (line in Coconut source)
                _coconut_match_set_name_e = _coconut_match_temp_158  #1225 (line in Coconut source)
                if not _coconut_match_kwargs:  #1225 (line in Coconut source)
                    _coconut_match_check_8 = True  #1225 (line in Coconut source)
            if _coconut_match_check_8:  #1225 (line in Coconut source)
                e = _coconut_match_set_name_e  #1225 (line in Coconut source)

                return _coconut_tail_call_of(typeError)(Builtin("_"), e)  #1225 (line in Coconut source)




        if _coconut_match_check_8 is False:  #1207 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _dynamic', _coconut_match_args, _coconut_match_kwargs)  #1207 (line in Coconut source)




dynamic: Decoder[T.Any] = Decoder(_dynamic, Builtin("_"))  #1229 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1229 (line in Coconut source)


__all__ = [  #1232 (line in Coconut source)
    "InvalidDecoder",  #1233 (line in Coconut source)
    "ExtractError",  #1234 (line in Coconut source)
    "TypeMismatch",  #1235 (line in Coconut source)
    "ExtractionError",  #1236 (line in Coconut source)
    "ExtractErrors",  #1237 (line in Coconut source)
    "Extractor",  #1238 (line in Coconut source)
    "extractError",  #1239 (line in Coconut source)
    "typeError",  #1240 (line in Coconut source)
    "Decoder",  #1241 (line in Coconut source)
    "Encoder",  #1242 (line in Coconut source)
    "accepts",  #1243 (line in Coconut source)
    "bool_",  #1244 (line in Coconut source)
    "natural",  #1245 (line in Coconut source)
    "integer",  #1246 (line in Coconut source)
    "int_",  #1247 (line in Coconut source)
    "double",  #1248 (line in Coconut source)
    "scientific",  #1249 (line in Coconut source)
    "strictText",  #1250 (line in Coconut source)
    "strictBytes",  #1251 (line in Coconut source)
    "day",  #1252 (line in Coconut source)
    "timeOfDay",  #1253 (line in Coconut source)
    "timeZone",  #1254 (line in Coconut source)
    "bounded",  #1255 (line in Coconut source)
    "maybe_",  #1256 (line in Coconut source)
    "list_",  #1257 (line in Coconut source)
    "sequence",  #1258 (line in Coconut source)
    "nonEmpty",  #1259 (line in Coconut source)
    "setIgnoringDuplicates",  #1260 (line in Coconut source)
    "setFromDistinctList",  #1261 (line in Coconut source)
    "map_",  #1262 (line in Coconut source)
    "pairFromMapEntry",  #1263 (line in Coconut source)
    "pair",  #1264 (line in Coconut source)
    "unit",  #1265 (line in Coconut source)
    "localTime",  #1266 (line in Coconut source)
    "zonedTime",  #1267 (line in Coconut source)
    "utcTime",  #1268 (line in Coconut source)
    "function",  #1269 (line in Coconut source)
    "extracted",  #1270 (line in Coconut source)
    "RecordDecoder",  #1271 (line in Coconut source)
    "field",  #1272 (line in Coconut source)
    "record",  #1273 (line in Coconut source)
    "UnionDecoder",  #1274 (line in Coconut source)
    "constructor",  #1275 (line in Coconut source)
    "union_",  #1276 (line in Coconut source)
    "RecordEncoder",  #1277 (line in Coconut source)
    "encodeField",  #1278 (line in Coconut source)
    "encodeFieldWith",  #1279 (line in Coconut source)
    "recordEncoder",  #1280 (line in Coconut source)
    "UnionEncoder",  #1281 (line in Coconut source)
    "encodeConstructor",  #1282 (line in Coconut source)
    "encodeConstructorWith",  #1283 (line in Coconut source)
    "unionEncoder",  #1284 (line in Coconut source)
    "SingletonConstructors",  #1285 (line in Coconut source)
    "Bare",  #1286 (line in Coconut source)
    "Wrapped",  #1287 (line in Coconut source)
    "InterpretOptions",  #1288 (line in Coconut source)
    "defaultInterpretOptions",  #1289 (line in Coconut source)
    "auto",  #1290 (line in Coconut source)
    "inject",  #1291 (line in Coconut source)
    "genericAuto",  #1292 (line in Coconut source)
    "genericAutoWith",  #1293 (line in Coconut source)
    "genericToDhall",  #1294 (line in Coconut source)
    "genericToDhallWith",  #1295 (line in Coconut source)
    "dynamic"]  #1296 (line in Coconut source)
