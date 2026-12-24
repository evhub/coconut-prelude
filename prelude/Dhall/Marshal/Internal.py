#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x7e8801db

# Compiled with Coconut version 3.4.0-post_dev37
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
    _coconut_header_info = ('3.4.0-post_dev37', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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
from prelude.Data.Either.Validation import Failure  #31 (line in Coconut source)
from prelude.Data.Either.Validation import Success  #31 (line in Coconut source)
from prelude.Data.Either.Validation import Validation  #31 (line in Coconut source)
from prelude.Data.Functor.Contravariant.Divisible import divided  #32 (line in Coconut source)
from prelude.Data.Int import FixedInt  #33 (line in Coconut source)
from prelude.Data.List.NonEmpty import NonEmpty  #34 (line in Coconut source)
from prelude.Data.Scientific import fromFloatDigits  #35 (line in Coconut source)
from prelude.Data.Scientific import Scientific  #35 (line in Coconut source)
from prelude.Data.Sequence import Seq  #36 (line in Coconut source)
from prelude.Data.Time import Day  #37 (line in Coconut source)
from prelude.Data.Time import fromGregorian  #37 (line in Coconut source)
from prelude.Data.Time import LocalTime  #37 (line in Coconut source)
from prelude.Data.Time import TimeOfDay  #37 (line in Coconut source)
from prelude.Data.Time import TimeZone  #37 (line in Coconut source)
from prelude.Data.Time import toGregorian  #37 (line in Coconut source)
from prelude.Data.Time import utc  #37 (line in Coconut source)
from prelude.Data.Time import UTCTime  #37 (line in Coconut source)
from prelude.Data.Time import utcToZonedTime  #37 (line in Coconut source)
from prelude.Data.Time import ZonedTime  #37 (line in Coconut source)
from prelude.Data.Time import zonedTimeToUTC  #37 (line in Coconut source)
from prelude.Dhall.Eval import alphaNormalize  #41 (line in Coconut source)
from prelude.Dhall.Eval import normalize  #41 (line in Coconut source)
from prelude.Dhall.Pretty import pretty  #42 (line in Coconut source)
from prelude.Dhall.Syntax import App  #43 (line in Coconut source)
from prelude.Dhall.Syntax import BoolLit  #43 (line in Coconut source)
from prelude.Dhall.Syntax import Builtin  #43 (line in Coconut source)
from prelude.Dhall.Syntax import BytesLit  #43 (line in Coconut source)
from prelude.Dhall.Syntax import Const  #43 (line in Coconut source)
from prelude.Dhall.Syntax import DateLiteral  #43 (line in Coconut source)
from prelude.Dhall.Syntax import DoubleLit  #43 (line in Coconut source)
from prelude.Dhall.Syntax import Expr  #43 (line in Coconut source)
from prelude.Dhall.Syntax import Field  #43 (line in Coconut source)
from prelude.Dhall.Syntax import freeIn  #43 (line in Coconut source)
from prelude.Dhall.Syntax import IntegerLit  #43 (line in Coconut source)
from prelude.Dhall.Syntax import Lam  #43 (line in Coconut source)
from prelude.Dhall.Syntax import ListLit  #43 (line in Coconut source)
from prelude.Dhall.Syntax import NaturalLit  #43 (line in Coconut source)
from prelude.Dhall.Syntax import Op  #43 (line in Coconut source)
from prelude.Dhall.Syntax import overSubExpressions  #43 (line in Coconut source)
from prelude.Dhall.Syntax import Pi  #43 (line in Coconut source)
from prelude.Dhall.Syntax import Record  #43 (line in Coconut source)
from prelude.Dhall.Syntax import RecordLit  #43 (line in Coconut source)
from prelude.Dhall.Syntax import Some  #43 (line in Coconut source)
from prelude.Dhall.Syntax import subExpressions  #43 (line in Coconut source)
from prelude.Dhall.Syntax import TextLit  #43 (line in Coconut source)
from prelude.Dhall.Syntax import TimeLiteral  #43 (line in Coconut source)
from prelude.Dhall.Syntax import TimeZoneLiteral  #43 (line in Coconut source)
from prelude.Dhall.Syntax import Union  #43 (line in Coconut source)
from prelude.Dhall.Syntax import Var  #43 (line in Coconut source)
import prelude.Dhall.Syntax as D  #48 (line in Coconut source)
from prelude.Dhall.TypeCheck import typeOf  #49 (line in Coconut source)
from prelude.Numeric.Natural import Natural  #50 (line in Coconut source)
from prelude.typevars import TypeForm  #51 (line in Coconut source)
from prelude.util import field_types  #52 (line in Coconut source)
from prelude.util import type_parts  #52 (line in Coconut source)




# What can go wrong:


class InvalidDecoder(_coconut.typing.NamedTuple("InvalidDecoder", [("invalidDecoderExpected", 'Expr'), ("invalidDecoderExpression", 'Expr')])):  #62 (line in Coconut source)
    """
    data InvalidDecoder s a = InvalidDecoder { invalidDecoderExpected :: Expr s a, invalidDecoderExpression :: Expr s a }
    -- an expression that isn't what a decoder expects
    """  #66 (line in Coconut source)
    __slots__ = ()  #62 (line in Coconut source)
    _coconut_is_data = True  #62 (line in Coconut source)
    __match_args__ = ('invalidDecoderExpected', 'invalidDecoderExpression')  #62 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #62 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #62 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #62 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #62 (line in Coconut source)
    def __eq__(self, other):  #62 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #62 (line in Coconut source)
    def __hash__(self):  #62 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #62 (line in Coconut source)
    if not TYPE_CHECKING:  #62 (line in Coconut source)
        invalidDecoderExpected: Expr  #62 (line in Coconut source)
        invalidDecoderExpression: Expr  #62 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #62 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #62 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #62 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #62 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #62 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (invalidDecoderExpected, invalidDecoderExpression,) = _coconut.data_field_getters(2)  #62 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #62 (line in Coconut source)

    def __str__(self) -> str:  #67 (line in Coconut source)
        return ("Error: Invalid Dhall.Decoder\n\nThe Decoder provided has the expected dhall type:\n\n"  #68 (line in Coconut source)
            + f"↳ {pretty(self.invalidDecoderExpected)}\n\n"  #69 (line in Coconut source)
            + "and it couldn't extract a value from the expression:\n\n"  #70 (line in Coconut source)
            + f"↳ {pretty(self.invalidDecoderExpression)}")  #71 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('invalidDecoderExpected', 'invalidDecoderExpression'))  #67 (line in Coconut source)

class _coconut_union_ExtractError(_coconut.union_base):  #75 (line in Coconut source)
    """
    data ExtractError s a = TypeMismatch (InvalidDecoder s a) | ExtractError Text
    """  #78 (line in Coconut source)
    __slots__ = ()  #75 (line in Coconut source)
    if TYPE_CHECKING:  #75 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[TypeMismatch], _coconut.typing.Type[ExtractionError]], ...]]'  #75 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_ExtractError]]'  #75 (line in Coconut source)
    else:  #75 (line in Coconut source)
        _coconut_union_variants = ('TypeMismatch', 'ExtractionError')  #75 (line in Coconut source)

    def __str__(self: ExtractError) -> str:  # pyright: ignore[reportGeneralTypeIssues]  #83 (line in Coconut source)
        _coconut_case_match_to_0 = self  #84 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #85 (line in Coconut source)
        if TYPE_CHECKING:  #85 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #85 (line in Coconut source)
            _coconut_match_set_name_mismatch = _coconut_sentinel  #85 (line in Coconut source)
            mismatch = _coconut_sentinel  #85 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, TypeMismatch):  #85 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is TypeMismatch and _coconut.len(_coconut_case_match_to_0) == 1 else _coconut_match_data_fields(_coconut_case_match_to_0, TypeMismatch, 'TypeMismatch', 1)  #85 (line in Coconut source)
            if _coconut_match_temp_0 is not None:  #85 (line in Coconut source)
                _coconut_match_set_name_mismatch = _coconut_match_temp_0[0]  #85 (line in Coconut source)
                _coconut_case_match_check_0 = True  #85 (line in Coconut source)
        if _coconut_case_match_check_0:  #85 (line in Coconut source)
            mismatch = _coconut_match_set_name_mismatch  #85 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #85 (line in Coconut source)
            return str(mismatch)  #85 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #86 (line in Coconut source)
            if TYPE_CHECKING:  #86 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #86 (line in Coconut source)
                _coconut_match_set_name_message = _coconut_sentinel  #86 (line in Coconut source)
                message = _coconut_sentinel  #86 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, ExtractionError):  #86 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is ExtractionError and _coconut.len(_coconut_case_match_to_0) == 1 else _coconut_match_data_fields(_coconut_case_match_to_0, ExtractionError, 'ExtractionError', 1)  #86 (line in Coconut source)
                if _coconut_match_temp_1 is not None:  #86 (line in Coconut source)
                    _coconut_match_set_name_message = _coconut_match_temp_1[0]  #86 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #86 (line in Coconut source)
            if _coconut_case_match_check_0:  #86 (line in Coconut source)
                message = _coconut_match_set_name_message  #86 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #86 (line in Coconut source)
                return message  #86 (line in Coconut source)


        if _coconut_case_match_check_0 is False:  #84 (line in Coconut source)
            if TYPE_CHECKING:  #84 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #84 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_0, TypeMismatch) or _coconut.isinstance(_coconut_case_match_to_0, ExtractionError):  #84 (line in Coconut source)
                    _coconut.match_already_handled()  #84 (line in Coconut source)
                else:  #84 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_0)  #84 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_0)  #84 (line in Coconut source)

        raise _coconut_MatchError('match self:', _coconut_case_match_to_0)  #84 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #75 (line in Coconut source)
_coconut.class_named(_coconut_py_str('ExtractError'))(_coconut_union_ExtractError)  #75 (line in Coconut source)
class TypeMismatch(_coconut_union_ExtractError, _coconut.typing.NamedTuple("TypeMismatch", [("mismatch", 'InvalidDecoder')]), _coconut.union_variant):  #79 (line in Coconut source)
    __slots__ = ()  #79 (line in Coconut source)
    _coconut_is_data = True  #79 (line in Coconut source)
    __match_args__ = ('mismatch',)  #79 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #79 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #79 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #79 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #79 (line in Coconut source)
    def __eq__(self, other):  #79 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #79 (line in Coconut source)
    def __hash__(self):  #79 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #79 (line in Coconut source)
    if not TYPE_CHECKING:  #79 (line in Coconut source)
        mismatch: InvalidDecoder  #79 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #79 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #79 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #79 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #79 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #79 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (mismatch,) = _coconut.data_field_getters(1)  #79 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #79 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('mismatch',))  #79 (line in Coconut source)
class ExtractionError(_coconut_union_ExtractError, _coconut.typing.NamedTuple("ExtractionError", [("message", 'str')]), _coconut.union_variant):  #80 (line in Coconut source)
    __slots__ = ()  #80 (line in Coconut source)
    _coconut_is_data = True  #80 (line in Coconut source)
    __match_args__ = ('message',)  #80 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #80 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #80 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #80 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #80 (line in Coconut source)
    def __eq__(self, other):  #80 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #80 (line in Coconut source)
    def __hash__(self):  #80 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #80 (line in Coconut source)
    if not TYPE_CHECKING:  #80 (line in Coconut source)
        message: str  #80 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #80 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #80 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #80 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #80 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #80 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (message,) = _coconut.data_field_getters(1)  #80 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #80 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('message',))  #80 (line in Coconut source)

if TYPE_CHECKING:  #75 (line in Coconut source)
    ExtractError = TypeMismatch | ExtractionError  #75 (line in Coconut source)
else:  #75 (line in Coconut source)
    _coconut_union_ExtractError.__union_variants__ = (TypeMismatch, ExtractionError)  #75 (line in Coconut source)
    _coconut_union_ExtractError.__union__ = _coconut_union_ExtractError  #75 (line in Coconut source)
    ExtractError = _coconut_union_ExtractError  #75 (line in Coconut source)

class ExtractErrors(Exception):  #89 (line in Coconut source)
    """
    type ExtractErrors s a = DhallErrors (ExtractError s a)
    -- everything that's wrong with an expression
    """  #93 (line in Coconut source)

    def __init__(self, errors: _coconut.typing.Sequence[ExtractError]):  #95 (line in Coconut source)
        super().__init__(errors)  #96 (line in Coconut source)
        self.errors = errors  # NOQA (exceptions have to be mutable)  #97 (line in Coconut source)


    def __str__(self) -> str:  #99 (line in Coconut source)
        return "\n\n".join(map(str, self.errors))  #99 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #99 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #99 (line in Coconut source)

_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #102 (line in Coconut source)
if TYPE_CHECKING:  #102 (line in Coconut source)
    Extractor = _coconut.TypeAliasType("Extractor", 'Validation[_coconut.typing.Sequence[ExtractError], _coconut_typevar_A_0]', type_params=(_coconut_typevar_A_0,))  # type: _coconut.typing.TypeAlias  #102 (line in Coconut source)
else:  #102 (line in Coconut source)
    Extractor = _coconut_type_alias('Extractor', 'Validation[_coconut.typing.Sequence[ExtractError], _coconut_typevar_A_0]', _coconut.globals(), None, None, (_coconut_typevar_A_0,))  #102 (line in Coconut source)



@_coconut_tco  #105 (line in Coconut source)
def extractError(message: str) -> Extractor[T.Any]:  #105 (line in Coconut source)
    """
    extractError :: Text -> Extractor s a b
    """  #108 (line in Coconut source)
    return _coconut_tail_call_of(Failure)([ExtractionError(message),])  #109 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(extractError)  #105 (line in Coconut source)


@_coconut_tco  #112 (line in Coconut source)
def typeError(expected: Expr, actual: Expr) -> Extractor[T.Any]:  #112 (line in Coconut source)
    """
    typeError :: Expector (Expr s a) -> Expr s a -> Extractor s a b
    -- what a decoder gives for an expression that it doesn't expect
    """  #116 (line in Coconut source)
    return _coconut_tail_call_of(Failure)([TypeMismatch(InvalidDecoder(expected, actual)),])  #117 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(typeError)  #112 (line in Coconut source)


@_coconut_tco  #120 (line in Coconut source)
def _collected(results: _coconut.typing.Iterable[Extractor[T.Any]]) -> Extractor[T.List[T.Any]]:  #120 (line in Coconut source)
    """Every result, or every error."""  #121 (line in Coconut source)
    found = [*results,]  #122 (line in Coconut source)
    errors = [err for result in found if (isinstance)(result, Failure) for err in result.e]  #123 (line in Coconut source)
    if errors:  # type: ignore  #124 (line in Coconut source)
        return _coconut_tail_call_of(Failure)(errors)  # type: ignore  #124 (line in Coconut source)
    return _coconut_tail_call_of(Success)([result.a for result in found])  # type: ignore  #124 (line in Coconut source)


# Decoders and encoders:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_collected)  #120 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #130 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #136 (line in Coconut source)
if TYPE_CHECKING:  #130 (line in Coconut source)
    class _coconut_data_fields_Decoder(_coconut.typing.Tuple['_coconut.typing.Callable[[Expr], Extractor[_coconut_typevar_A_1]]', 'Expr'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_1]):  #130 (line in Coconut source)
        __match_args__ = ('extract', 'expected')  #130 (line in Coconut source)
        def __new__(cls, extract: '_coconut.typing.Callable[[Expr], Extractor[_coconut_typevar_A_1]]', expected: 'Expr'):  #130 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #130 (line in Coconut source)
        @_coconut.property  #130 (line in Coconut source)
        def extract(self) -> '_coconut.typing.Callable[[Expr], Extractor[_coconut_typevar_A_1]]':  #130 (line in Coconut source)
            raise _coconut.NotImplementedError()  #130 (line in Coconut source)
        @_coconut.property  #130 (line in Coconut source)
        def expected(self) -> 'Expr':  #130 (line in Coconut source)
            raise _coconut.NotImplementedError()  #130 (line in Coconut source)
else:  #130 (line in Coconut source)
    class _coconut_data_fields_Decoder(_coconut.typing.NamedTuple("Decoder", [("extract", '_coconut.typing.Callable[[Expr], Extractor[_coconut_typevar_A_1]]'), ("expected", 'Expr')]), _coconut.typing.Generic[_coconut_typevar_A_1]):  #130 (line in Coconut source)
        __slots__ = ()  #130 (line in Coconut source)
class Decoder(_coconut_data_fields_Decoder[_coconut_typevar_A_1], _coconut.typing.Generic[_coconut_typevar_A_1]):  #130 (line in Coconut source)
    """
    data Decoder a = Decoder { extract :: Expr Src Void -> Extractor Src Void a, expected :: Expector (Expr Src Void) }
    -- how to get a value from an expression's normal form, and the type that
    --  the expression should have (where a ? between types is for either)
    """  #135 (line in Coconut source)
    __slots__ = ()  #130 (line in Coconut source)
    _coconut_is_data = True  #130 (line in Coconut source)
    __match_args__ = ('extract', 'expected')  #130 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #130 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #130 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #130 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #130 (line in Coconut source)
    def __eq__(self, other):  #130 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #130 (line in Coconut source)
    def __hash__(self):  #130 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #130 (line in Coconut source)
    if not TYPE_CHECKING:  #130 (line in Coconut source)
        extract: _coconut.typing.Callable[[Expr], Extractor[_coconut_typevar_A_1]]  #130 (line in Coconut source)
        expected: Expr  #130 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #130 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #130 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #130 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #130 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #130 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (extract, expected,) = _coconut.data_field_getters(2)  #130 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #130 (line in Coconut source)

    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_1], _coconut_typevar_B_0]) -> Decoder[_coconut_typevar_B_0]:  #136 (line in Coconut source)
        return Decoder(_coconut_base_compose(self.extract, (_coconut.operator.methodcaller("__fmap__", func), 0, False)), self.expected)  #136 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('extract', 'expected'))  #136 (line in Coconut source)

_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #139 (line in Coconut source)
if TYPE_CHECKING:  #139 (line in Coconut source)
    class _coconut_data_fields_Encoder(_coconut.typing.Tuple['_coconut.typing.Callable[[_coconut_typevar_A_2], Expr]', 'Expr'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_2]):  #139 (line in Coconut source)
        __match_args__ = ('embed', 'declared')  #139 (line in Coconut source)
        def __new__(cls, embed: '_coconut.typing.Callable[[_coconut_typevar_A_2], Expr]', declared: 'Expr'):  #139 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #139 (line in Coconut source)
        @_coconut.property  #139 (line in Coconut source)
        def embed(self) -> '_coconut.typing.Callable[[_coconut_typevar_A_2], Expr]':  #139 (line in Coconut source)
            raise _coconut.NotImplementedError()  #139 (line in Coconut source)
        @_coconut.property  #139 (line in Coconut source)
        def declared(self) -> 'Expr':  #139 (line in Coconut source)
            raise _coconut.NotImplementedError()  #139 (line in Coconut source)
else:  #139 (line in Coconut source)
    class _coconut_data_fields_Encoder(_coconut.typing.NamedTuple("Encoder", [("embed", '_coconut.typing.Callable[[_coconut_typevar_A_2], Expr]'), ("declared", 'Expr')]), _coconut.typing.Generic[_coconut_typevar_A_2]):  #139 (line in Coconut source)
        __slots__ = ()  #139 (line in Coconut source)
class Encoder(_coconut_data_fields_Encoder[_coconut_typevar_A_2], _coconut.typing.Generic[_coconut_typevar_A_2]):  #139 (line in Coconut source)
    """
    data Encoder a = Encoder { embed :: a -> Expr Src Void, declared :: Expr Src Void }
    -- how to write a value, and the type of the expression
    """  #143 (line in Coconut source)
    __slots__ = ()  #139 (line in Coconut source)
    _coconut_is_data = True  #139 (line in Coconut source)
    __match_args__ = ('embed', 'declared')  #139 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #139 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #139 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #139 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #139 (line in Coconut source)
    def __eq__(self, other):  #139 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #139 (line in Coconut source)
    def __hash__(self):  #139 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #139 (line in Coconut source)
    if not TYPE_CHECKING:  #139 (line in Coconut source)
        embed: _coconut.typing.Callable[[_coconut_typevar_A_2], Expr]  #139 (line in Coconut source)
        declared: Expr  #139 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #139 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #139 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #139 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #139 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #139 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (embed, declared,) = _coconut.data_field_getters(2)  #139 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #139 (line in Coconut source)

    def __contramap__(self, func: _coconut.typing.Callable[[T.Any], T.Any]) -> Encoder[T.Any]:  #144 (line in Coconut source)
        return Encoder(_coconut_base_compose(func, (self.embed, 0, False)), self.declared)  #144 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('embed', 'declared'))  #144 (line in Coconut source)

@_coconut_tco  #147 (line in Coconut source)
def accepts(expected: Expr, actual: Expr) -> bool:  #147 (line in Coconut source)
    """Whether a type is one that a decoder expects."""  #148 (line in Coconut source)
    return _coconut_tail_call_of(_accepts)(alphaNormalize(expected), alphaNormalize(normalize(actual)))  #149 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(accepts)  #147 (line in Coconut source)


if TYPE_CHECKING:  #152 (line in Coconut source)
    @_coconut_tco  #152 (line in Coconut source)
    def _accepts(expected: Expr, actual: Expr) -> bool:  #152 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Builtin, 'Builtin', 1)  # type: _coconut_matched_fields  #154 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Op, 'Op', 3)  # type: _coconut_matched_fields  #155 (line in Coconut source)
        if _coconut.isinstance(expected, Builtin) and _coconut.bool():  #154 (line in Coconut source)
            _coconut_case_item_0 = _coconut.fields_of(Builtin)(expected)[0]  #154 (line in Coconut source)
            assert _coconut_case_item_0 == "_"  #154 (line in Coconut source)
            return True  #154 (line in Coconut source)
        if _coconut.isinstance(expected, Op) and _coconut.bool():  #155 (line in Coconut source)
            _coconut_case_item_1 = _coconut.fields_of(Op)(expected)[0]  #155 (line in Coconut source)
            assert _coconut_case_item_1 == "?"  #155 (line in Coconut source)
            left = _coconut.fields_of(Op)(expected)[1]  #155 (line in Coconut source)
            right = _coconut.fields_of(Op)(expected)[2]  #155 (line in Coconut source)
            return _accepts(left, actual) or _accepts(right, actual)  #155 (line in Coconut source)
        _coconut_case_expected_0 = _coconut_sentinel  #156 (line in Coconut source)
        return type(_coconut_case_expected_0) is type(actual) and _outline(_coconut_case_expected_0) == _outline(actual) and all(  #157 (line in Coconut source)
            map(_accepts, _parts(_coconut_case_expected_0), _parts(actual)))  #158 (line in Coconut source)


else:  #152 (line in Coconut source)
    @_coconut_tco  #152 (line in Coconut source)
    @_coconut_match_params('0 expected, actual', {"expected": 'Expr', "actual": 'Expr', "return": 'bool'})  #153 (line in Coconut source)
    def _accepts(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #152 (line in Coconut source)

        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #152 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #152 (line in Coconut source)
        while True:  #152 (line in Coconut source)
            _coconut_match_check_0 = False  # type: _coconut.bool  #152 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #152 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #152 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #152 (line in Coconut source)
            if not _coconut_match_check_0:  #154 (line in Coconut source)
                if _coconut_match_args_len == 2:  #154 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0]  #154 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_2, Builtin):  #154 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, Builtin, 'Builtin', 1)  # type: _coconut_matched_fields  #154 (line in Coconut source)
                        if (_coconut_match_temp_3 is not None) and (_coconut_match_temp_3[0] == "_"):  #154 (line in Coconut source)
                            if not _coconut_match_kwargs:  #154 (line in Coconut source)
                                _coconut_match_check_0 = True  #154 (line in Coconut source)
                if _coconut_match_check_0:  #154 (line in Coconut source)

                    return True  #154 (line in Coconut source)

            if not _coconut_match_check_0:  #155 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #155 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("actual" in _coconut_match_kwargs)):  #155 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0]  #155 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("actual")  #155 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_4, Op):  #155 (line in Coconut source)
                        _coconut_match_temp_6 = _coconut_match_fields(_coconut_match_temp_4, Op, 'Op', 3)  # type: _coconut_matched_fields  #155 (line in Coconut source)
                        _coconut_match_set_name_actual = _coconut_match_temp_5  #155 (line in Coconut source)
                        if (_coconut_match_temp_6 is not None) and (_coconut_match_temp_6[0] == "?"):  #155 (line in Coconut source)
                            _coconut_match_set_name_left = _coconut_match_temp_6[1]  #155 (line in Coconut source)
                            _coconut_match_set_name_right = _coconut_match_temp_6[2]  #155 (line in Coconut source)
                            if not _coconut_match_kwargs:  #155 (line in Coconut source)
                                _coconut_match_check_0 = True  #155 (line in Coconut source)
                if _coconut_match_check_0:  #155 (line in Coconut source)
                    left = _coconut_match_set_name_left  #155 (line in Coconut source)
                    right = _coconut_match_set_name_right  #155 (line in Coconut source)
                    actual = _coconut_match_set_name_actual  #155 (line in Coconut source)

                    if TYPE_CHECKING:  #155 (line in Coconut source)
                        return _accepts(left, actual) or _accepts(right, actual)  #155 (line in Coconut source)
                    else:  #155 (line in Coconut source)
                        _coconut_tail_operand_0 = _accepts(left, actual)  #155 (line in Coconut source)
                        if _coconut_tail_operand_0:  #155 (line in Coconut source)
                            return _coconut_tail_operand_0  #155 (line in Coconut source)
                        try:  #155 (line in Coconut source)
                            _coconut_tre_check_0 = _accepts is _coconut_recursive_func_0  #155 (line in Coconut source)
                        except _coconut.NameError:  #155 (line in Coconut source)
                            _coconut_tre_check_0 = False  #155 (line in Coconut source)
                        if _coconut_tre_check_0:  #155 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(right, actual)  #155 (line in Coconut source)
                            continue  #155 (line in Coconut source)
                        else:  #155 (line in Coconut source)
                            return _coconut_tail_call_of(_accepts)(right, actual)  #155 (line in Coconut source)


            if not _coconut_match_check_0:  #156 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #156 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("expected" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("actual" in _coconut_match_kwargs)):  #156 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("expected")  #156 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("actual")  #156 (line in Coconut source)
                    _coconut_match_set_name_expected = _coconut_match_temp_7  #156 (line in Coconut source)
                    _coconut_match_set_name_actual = _coconut_match_temp_8  #156 (line in Coconut source)
                    if not _coconut_match_kwargs:  #156 (line in Coconut source)
                        _coconut_match_check_0 = True  #156 (line in Coconut source)
                if _coconut_match_check_0:  #156 (line in Coconut source)
                    expected = _coconut_match_set_name_expected  #156 (line in Coconut source)
                    actual = _coconut_match_set_name_actual  #156 (line in Coconut source)

                    return type(expected) is type(actual) and _outline(expected) == _outline(actual) and all(  #157 (line in Coconut source)
                        map(_accepts, _parts(expected), _parts(actual)))  #158 (line in Coconut source)



            if _coconut_match_check_0 is False:  #152 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _accepts:', _coconut_match_args, _coconut_match_kwargs)  #152 (line in Coconut source)
            return None  #152 (line in Coconut source)

    _coconut_recursive_func_0 = _accepts  #152 (line in Coconut source)



@_coconut_tco  #162 (line in Coconut source)
def _outline(e: Expr) -> Expr:  #162 (line in Coconut source)
    return _coconut_tail_call_of(overSubExpressions)(const(Const("Type")), e)  #162 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_outline)  #162 (line in Coconut source)


if TYPE_CHECKING:  #165 (line in Coconut source)
    @_coconut_tco  #165 (line in Coconut source)
    def _parts(e: Expr) -> _coconut.typing.Sequence[Expr]:  #165 (line in Coconut source)
        """What's in a type, in the order of its fields' names."""  #165 (line in Coconut source)

        _coconut_case_fields_2 = _coconut_match_fields(None, Record, 'Record', 1)  # type: _coconut_matched_fields  #168 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Union, 'Union', 1)  # type: _coconut_matched_fields  #169 (line in Coconut source)
        if _coconut.isinstance(e, Record):  #168 (line in Coconut source)
            _coconut_case_fields_4 = _coconut.fields_of(Record)(e)[0]  #168 (line in Coconut source)
            return [_coconut_case_fields_4[name] for name in sorted(_coconut_case_fields_4)]  #168 (line in Coconut source)
        if _coconut.isinstance(e, Union):  #169 (line in Coconut source)
            _coconut_case_fields_5 = _coconut.fields_of(Union)(e)[0]  #169 (line in Coconut source)
            return [tp for _, tp in sorted(_coconut_case_fields_5.items(), key=_coconut.operator.itemgetter((0))) if tp is not None]  #169 (line in Coconut source)
        return subExpressions(e)  #170 (line in Coconut source)


# Decoders of Dhall's own types:


else:  #165 (line in Coconut source)
    @_coconut_tco  #165 (line in Coconut source)
    @_coconut_match_params('0 e', {"e": 'Expr', "return": '_coconut.typing.Sequence[Expr]'})  #166 (line in Coconut source)
    def _parts(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #165 (line in Coconut source)
        """What's in a type, in the order of its fields' names."""  #165 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #165 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #165 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #165 (line in Coconut source)
        if not _coconut_match_check_1:  #168 (line in Coconut source)
            if _coconut_match_args_len == 1:  #168 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0]  #168 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_9, Record):  #168 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_fields(_coconut_match_temp_9, Record, 'Record', 1)  # type: _coconut_matched_fields  #168 (line in Coconut source)
                    if _coconut_match_temp_10 is not None:  #168 (line in Coconut source)
                        _coconut_match_set_name_fields = _coconut_match_temp_10[0]  #168 (line in Coconut source)
                        if not _coconut_match_kwargs:  #168 (line in Coconut source)
                            _coconut_match_check_1 = True  #168 (line in Coconut source)
            if _coconut_match_check_1:  #168 (line in Coconut source)
                fields = _coconut_match_set_name_fields  #168 (line in Coconut source)

                return [fields[name] for name in sorted(fields)]  #168 (line in Coconut source)

        if not _coconut_match_check_1:  #169 (line in Coconut source)
            if _coconut_match_args_len == 1:  #169 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0]  #169 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_11, Union):  #169 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_fields(_coconut_match_temp_11, Union, 'Union', 1)  # type: _coconut_matched_fields  #169 (line in Coconut source)
                    if _coconut_match_temp_12 is not None:  #169 (line in Coconut source)
                        _coconut_match_set_name_fields = _coconut_match_temp_12[0]  #169 (line in Coconut source)
                        if not _coconut_match_kwargs:  #169 (line in Coconut source)
                            _coconut_match_check_1 = True  #169 (line in Coconut source)
            if _coconut_match_check_1:  #169 (line in Coconut source)
                fields = _coconut_match_set_name_fields  #169 (line in Coconut source)

                return [tp for _, tp in sorted(fields.items(), key=_coconut.operator.itemgetter((0))) if tp is not None]  #169 (line in Coconut source)

        if not _coconut_match_check_1:  #170 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("e" in _coconut_match_kwargs)):  #170 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("e")  #170 (line in Coconut source)
                _coconut_match_set_name_e = _coconut_match_temp_13  #170 (line in Coconut source)
                if not _coconut_match_kwargs:  #170 (line in Coconut source)
                    _coconut_match_check_1 = True  #170 (line in Coconut source)
            if _coconut_match_check_1:  #170 (line in Coconut source)
                e = _coconut_match_set_name_e  #170 (line in Coconut source)

                return _coconut_tail_call_of(subExpressions)(e)  #170 (line in Coconut source)






        if _coconut_match_check_1 is False:  #165 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _parts:', _coconut_match_args, _coconut_match_kwargs)  #165 (line in Coconut source)




def _decoder_of(expected: Expr, func: _coconut.typing.Callable[[Expr], Maybe[T.Any]]) -> Decoder[T.Any]:  #176 (line in Coconut source)
    """A decoder from a function that gives Nothing for what isn't expected."""  #177 (line in Coconut source)
    return Decoder(lambda e: maybe(typeError(expected, e), Success, func(e)), expected)  #178 (line in Coconut source)


#: bool :: Decoder Bool
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_decoder_of)  #176 (line in Coconut source)


bool_: Decoder[bool] = _decoder_of(D.Bool, lambda e: Just(e.value) if (isinstance)(e, BoolLit) else nothing)  #182 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #182 (line in Coconut source)

#: natural :: Decoder Natural
natural: Decoder[Natural] = _decoder_of(  #185 (line in Coconut source)
    D.Natural, lambda e: Just(Natural(e.value)) if (isinstance)(e, NaturalLit) else nothing)  #186 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #185 (line in Coconut source)

#: integer :: Decoder Integer
integer: Decoder[int] = _decoder_of(D.Integer, lambda e: Just(e.value) if (isinstance)(e, IntegerLit) else nothing)  #190 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #190 (line in Coconut source)

#: either of them, which isn't from dhall
int_: Decoder[int] = _decoder_of(  #193 (line in Coconut source)
    Op("?", D.Natural, D.Integer), lambda e: Just(e.value) if (isinstance)(e, (NaturalLit, IntegerLit)) else nothing)  #194 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #193 (line in Coconut source)

#: double :: Decoder Double
double: Decoder[float] = _decoder_of(D.Double, lambda e: Just(e.value) if (isinstance)(e, DoubleLit) else nothing)  #198 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #198 (line in Coconut source)

#: scientific :: Decoder Scientific
scientific: Decoder[Scientific] = double.__fmap__(fromFloatDigits)  #201 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #201 (line in Coconut source)

#: strictText :: Decoder Text
strictText: Decoder[str] = _decoder_of(  #204 (line in Coconut source)
    D.Text, lambda e: Just(e.end) if (isinstance)(e, TextLit) and not e.chunks else nothing)  #205 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #204 (line in Coconut source)

#: strictBytes :: Decoder ByteString
strictBytes: Decoder[bytes] = _decoder_of(  #209 (line in Coconut source)
    D.Bytes, lambda e: Just(e.value) if (isinstance)(e, BytesLit) else nothing)  #210 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #209 (line in Coconut source)

#: day :: Decoder Day
day: Decoder[Day] = _decoder_of(  #214 (line in Coconut source)
    D.Date, lambda e: Just(fromGregorian(e.year, e.month, e.day)) if (isinstance)(e, DateLiteral) else nothing)  #215 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #214 (line in Coconut source)

#: timeOfDay :: Decoder TimeOfDay
timeOfDay: Decoder[TimeOfDay] = _decoder_of(D.Time, lambda e: (  #219 (line in Coconut source)
    Just(TimeOfDay(e.hour, e.minute, _seconds(e.second, e.fraction))) if (isinstance)(e, TimeLiteral) else nothing))  #220 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #219 (line in Coconut source)

#: timeZone :: Decoder TimeZone
timeZone: Decoder[TimeZone] = _decoder_of(  #224 (line in Coconut source)
    D.TimeZone, lambda e: Just(TimeZone(e.minutes)) if (isinstance)(e, TimeZoneLiteral) else nothing)  #225 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #224 (line in Coconut source)


def _seconds(whole: int, fraction: str) -> T.Any:  #229 (line in Coconut source)
    return whole + _Fraction(f"0.{fraction}") if fraction.strip("0") else whole  #230 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_seconds)  #229 (line in Coconut source)


def bounded(tp: T.Any) -> Decoder[T.Any]:  #233 (line in Coconut source)
    """
    wordHelper :: (Bounded a, Integral a) => Text -> Decoder a
    -- a type of integers from Data.Int or Data.Word
    """  #237 (line in Coconut source)
    _coconut_where_low_0, _coconut_where_high_0 = tp.__minBound__(), tp.__maxBound__()  #239 (line in Coconut source)
    _coconut_where_either_error_0 = lambda result: andThen(result, lambda n: (  #240 (line in Coconut source)
        Success(tp(n)) if _coconut_where_low_0 <= n <=  #241 (line in Coconut source)
        _coconut_where_high_0 else extractError(f"Error: {n} doesn't fit in {tp.__name__}, whose values are from {_coconut_where_low_0} to {_coconut_where_high_0}")))  #242 (line in Coconut source)


    return Decoder(_coconut_base_compose(int_.extract, (_coconut_where_either_error_0, 0, False)), int_.expected)  #238 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(bounded)  #233 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #246 (line in Coconut source)

@_coconut_tco  #246 (line in Coconut source)
def andThen(result: Extractor[_coconut_typevar_A_3], func: _coconut.typing.Callable[[_coconut_typevar_A_3], Extractor[T.Any]]) -> Extractor[T.Any]:  #246 (line in Coconut source)
    """What a function gives for a result, or the errors."""  #247 (line in Coconut source)
    _coconut_case_match_to_1 = result  #248 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #249 (line in Coconut source)
    if TYPE_CHECKING:  #249 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #249 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_sentinel  #249 (line in Coconut source)
        x = _coconut_sentinel  #249 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Success):  #249 (line in Coconut source)
        _coconut_match_temp_14 = _coconut_match_fields(_coconut_case_match_to_1, Success, 'Success', 1)  # type: _coconut_matched_fields  #249 (line in Coconut source)
        if _coconut_match_temp_14 is not None:  #249 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_14[0]  #249 (line in Coconut source)
            _coconut_case_match_check_1 = True  #249 (line in Coconut source)
    if _coconut_case_match_check_1:  #249 (line in Coconut source)
        x = _coconut_match_set_name_x  #249 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #249 (line in Coconut source)
        return _coconut_tail_call_of(func)(x)  #249 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #250 (line in Coconut source)
        if TYPE_CHECKING:  #250 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #250 (line in Coconut source)
            _coconut_match_set_name_errors = _coconut_sentinel  #250 (line in Coconut source)
            errors = _coconut_sentinel  #250 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Failure):  #250 (line in Coconut source)
            _coconut_match_temp_15 = _coconut_match_fields(_coconut_case_match_to_1, Failure, 'Failure', 1)  # type: _coconut_matched_fields  #250 (line in Coconut source)
            if _coconut_match_temp_15 is not None:  #250 (line in Coconut source)
                _coconut_match_set_name_errors = _coconut_match_temp_15[0]  #250 (line in Coconut source)
                _coconut_case_match_check_1 = True  #250 (line in Coconut source)
        if _coconut_case_match_check_1:  #250 (line in Coconut source)
            errors = _coconut_match_set_name_errors  #250 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #250 (line in Coconut source)
            return _coconut_tail_call_of(Failure)(errors)  #250 (line in Coconut source)


# Decoders of what's made from other types:


    if _coconut_case_match_check_1 is False:  #248 (line in Coconut source)
        if TYPE_CHECKING:  #248 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #248 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Success, 1)[0] or Success) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Failure, 1)[0] or Failure):  #248 (line in Coconut source)
                _coconut.match_already_handled()  #248 (line in Coconut source)
            else:  #248 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_1)  #248 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #248 (line in Coconut source)

    raise _coconut_MatchError('match result:', _coconut_case_match_to_1)  #248 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(andThen)  #246 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #256 (line in Coconut source)

def maybe_(decoder: Decoder[_coconut_typevar_A_4]) -> Decoder[Maybe[_coconut_typevar_A_4]]:  #256 (line in Coconut source)
    """
    maybe :: Decoder a -> Decoder (Maybe a)
    """  #259 (line in Coconut source)
    expected = App(D.Optional, decoder.expected)  #260 (line in Coconut source)

    if TYPE_CHECKING:  #262 (line in Coconut source)
        @_coconut_tco  #262 (line in Coconut source)
        def extract(e: Expr) -> Extractor[Maybe[_coconut_typevar_A_4]]:  #262 (line in Coconut source)

            _coconut_case_fields_6 = _coconut_match_fields(None, Some, 'Some', 1)  # type: _coconut_matched_fields  #264 (line in Coconut source)
            _coconut_case_fields_7 = _coconut_match_fields(None, App, 'App', 2)  # type: _coconut_matched_fields  #265 (line in Coconut source)
            _coconut_case_fields_8 = _coconut_match_fields(None, Builtin, 'Builtin', 1)  # type: _coconut_matched_fields  #265 (line in Coconut source)
            if _coconut.isinstance(e, Some):  #264 (line in Coconut source)
                x = _coconut.fields_of(Some)(e)[0]  #264 (line in Coconut source)
                return decoder.extract(x).__fmap__(Just)  #264 (line in Coconut source)
            if _coconut.isinstance(e, App) and _coconut.bool():  #265 (line in Coconut source)
                _coconut_case_item_2 = _coconut.fields_of(App)(e)[0]  #265 (line in Coconut source)
                assert _coconut.isinstance(_coconut_case_item_2, Builtin)  #265 (line in Coconut source)
                _coconut_case_item_3 = _coconut.fields_of(Builtin)(_coconut_case_item_2)[0]  #265 (line in Coconut source)
                assert _coconut_case_item_3 == "None"  #265 (line in Coconut source)
                return Success(nothing)  #265 (line in Coconut source)
            return typeError(expected, e)  #266 (line in Coconut source)

    else:  #262 (line in Coconut source)
        @_coconut_tco  #262 (line in Coconut source)
        @_coconut_match_params('0 e', {"e": 'Expr', "return": 'Extractor[Maybe[_coconut_typevar_A_4]]'}, closure={"Expr": lambda: Expr, "Extractor": lambda: Extractor, "Maybe": lambda: Maybe, "_coconut_typevar_A_4": lambda: _coconut_typevar_A_4})  #263 (line in Coconut source)
        def extract(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #262 (line in Coconut source)

            _coconut_match_check_2 = False  # type: _coconut.bool  #262 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #262 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #262 (line in Coconut source)
            if not _coconut_match_check_2:  #264 (line in Coconut source)
                if _coconut_match_args_len == 1:  #264 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_args[0]  #264 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_16, Some):  #264 (line in Coconut source)
                        _coconut_match_temp_17 = _coconut_match_fields(_coconut_match_temp_16, Some, 'Some', 1)  # type: _coconut_matched_fields  #264 (line in Coconut source)
                        if _coconut_match_temp_17 is not None:  #264 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_17[0]  #264 (line in Coconut source)
                            if not _coconut_match_kwargs:  #264 (line in Coconut source)
                                _coconut_match_check_2 = True  #264 (line in Coconut source)
                if _coconut_match_check_2:  #264 (line in Coconut source)
                    x = _coconut_match_set_name_x  #264 (line in Coconut source)

                    return _coconut_tail_call_of(decoder.extract(x).__fmap__)(Just)  #264 (line in Coconut source)

            if not _coconut_match_check_2:  #265 (line in Coconut source)
                if _coconut_match_args_len == 1:  #265 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_args[0]  #265 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_18, App):  #265 (line in Coconut source)
                        _coconut_match_temp_19 = _coconut_match_fields(_coconut_match_temp_18, App, 'App', 2)  # type: _coconut_matched_fields  #265 (line in Coconut source)
                        if _coconut_match_temp_19 is not None:  #265 (line in Coconut source)
                            _coconut_match_temp_20 = _coconut_match_temp_19[0]  #265 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_20, Builtin):  #265 (line in Coconut source)
                                _coconut_match_temp_21 = _coconut_match_fields(_coconut_match_temp_20, Builtin, 'Builtin', 1)  # type: _coconut_matched_fields  #265 (line in Coconut source)
                                if (_coconut_match_temp_21 is not None) and (_coconut_match_temp_21[0] == "None"):  #265 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #265 (line in Coconut source)
                                        _coconut_match_check_2 = True  #265 (line in Coconut source)
                if _coconut_match_check_2:  #265 (line in Coconut source)

                    return _coconut_tail_call_of(Success)(nothing)  #265 (line in Coconut source)

            if not _coconut_match_check_2:  #266 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("e" in _coconut_match_kwargs)):  #266 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("e")  #266 (line in Coconut source)
                    _coconut_match_set_name_e = _coconut_match_temp_22  #266 (line in Coconut source)
                    if not _coconut_match_kwargs:  #266 (line in Coconut source)
                        _coconut_match_check_2 = True  #266 (line in Coconut source)
                if _coconut_match_check_2:  #266 (line in Coconut source)
                    e = _coconut_match_set_name_e  #266 (line in Coconut source)

                    return _coconut_tail_call_of(typeError)(expected, e)  #266 (line in Coconut source)


            if _coconut_match_check_2 is False:  #262 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def extract:', _coconut_match_args, _coconut_match_kwargs)  #262 (line in Coconut source)




    return Decoder(extract, expected)  #268 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maybe_)  #256 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #271 (line in Coconut source)

def list_(decoder: Decoder[_coconut_typevar_A_5]) -> Decoder[T.List[_coconut_typevar_A_5]]:  #271 (line in Coconut source)
    """
    list :: Decoder a -> Decoder [a]
    """  #274 (line in Coconut source)
    expected = App(D.List, decoder.expected)  #275 (line in Coconut source)
    return Decoder(  #276 (line in Coconut source)
        lambda e: _collected(map(decoder.extract, e.items)) if (isinstance)(e, ListLit) else typeError(expected, e), expected)  #277 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(list_)  #271 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #281 (line in Coconut source)

@_coconut_tco  #281 (line in Coconut source)
def sequence(decoder: Decoder[_coconut_typevar_A_6]) -> Decoder[Seq[_coconut_typevar_A_6]]:  #281 (line in Coconut source)
    """
    sequence :: Decoder a -> Decoder (Seq a)
    """  #284 (line in Coconut source)
    return _coconut_tail_call_of(list_(decoder).__fmap__)(lambda xs: Seq(*xs))  #285 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sequence)  #281 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #288 (line in Coconut source)

def nonEmpty(decoder: Decoder[_coconut_typevar_A_7]) -> Decoder[NonEmpty[_coconut_typevar_A_7]]:  #288 (line in Coconut source)
    """
    nonEmpty :: Decoder a -> Decoder (NonEmpty a)
    """  #291 (line in Coconut source)
    _coconut_where_whole_0 = list_(decoder)  #298 (line in Coconut source)


    return Decoder(  #292 (line in Coconut source)
        _coconut_base_compose(_coconut_where_whole_0.extract, (_coconut_complex_partial(andThen, {1: lambda xs: (  #293 (line in Coconut source)
            Success(NonEmpty(xs[0], xs[1:])) if xs else extractError("Error: a NonEmpty can't be an empty list"))}  #294 (line in Coconut source)
        , 2, ()), 0, False)),  #295 (line in Coconut source)
        _coconut_where_whole_0.expected)  #296 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(nonEmpty)  #288 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #301 (line in Coconut source)

@_coconut_tco  #301 (line in Coconut source)
def setIgnoringDuplicates(decoder: Decoder[_coconut_typevar_A_8]) -> Decoder[T.FrozenSet[_coconut_typevar_A_8]]:  #301 (line in Coconut source)
    """
    setIgnoringDuplicates :: Ord a => Decoder a -> Decoder (Set a)
    """  #304 (line in Coconut source)
    return _coconut_tail_call_of(list_(decoder).__fmap__)(frozenset)  #305 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setIgnoringDuplicates)  #301 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #308 (line in Coconut source)

def setFromDistinctList(decoder: Decoder[_coconut_typevar_A_9]) -> Decoder[T.FrozenSet[_coconut_typevar_A_9]]:  #308 (line in Coconut source)
    """
    setFromDistinctList :: (Ord a, Show a) => Decoder a -> Decoder (Set a)
    -- with an error if there's something in the list twice
    """  #312 (line in Coconut source)
    _coconut_where_whole_1 = list_(decoder)  #320 (line in Coconut source)


    return Decoder(  #313 (line in Coconut source)
        _coconut_base_compose(_coconut_where_whole_1.extract, (_coconut_complex_partial(andThen, {1: lambda xs: (  #314 (line in Coconut source)
            Success(frozenset(xs)) if len(frozenset(xs)) == len(xs)  #315 (line in Coconut source)
            else extractError(f"Error: duplicate elements in a set: {', '.join(sorted({repr(x) for x in xs if xs.count(x) > 1}))}"))}  #316 (line in Coconut source)
        , 2, ()), 0, False)),  #317 (line in Coconut source)
        _coconut_where_whole_1.expected)  #318 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(setFromDistinctList)  #308 (line in Coconut source)


_coconut_typevar_K_0 = _coconut.typing.TypeVar("_coconut_typevar_K_0", infer_variance=True)  #323 (line in Coconut source)
_coconut_typevar_V_0 = _coconut.typing.TypeVar("_coconut_typevar_V_0", infer_variance=True)  #323 (line in Coconut source)

@_coconut_tco  #323 (line in Coconut source)
def map_(keys: Decoder[_coconut_typevar_K_0], values: Decoder[_coconut_typevar_V_0]) -> Decoder[T.Mapping[_coconut_typevar_K_0, _coconut_typevar_V_0]]:  #323 (line in Coconut source)
    """
    map :: Ord k => Decoder k -> Decoder v -> Decoder (Map k v)
    -- from a list of records of a mapKey and a mapValue, as toMap gives
    """  #327 (line in Coconut source)
    return _coconut_tail_call_of(list_(pairFromMapEntry(keys, values)).__fmap__)(lambda entries: frozendict(entries))  #328 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(map_)  #323 (line in Coconut source)


_coconut_typevar_K_1 = _coconut.typing.TypeVar("_coconut_typevar_K_1", infer_variance=True)  #331 (line in Coconut source)
_coconut_typevar_V_1 = _coconut.typing.TypeVar("_coconut_typevar_V_1", infer_variance=True)  #331 (line in Coconut source)

@_coconut_tco  #331 (line in Coconut source)
def pairFromMapEntry(key: Decoder[_coconut_typevar_K_1], value: Decoder[_coconut_typevar_V_1]) -> Decoder[(_coconut.typing.Tuple[_coconut_typevar_K_1, _coconut_typevar_V_1])]:  #331 (line in Coconut source)
    """
    pairFromMapEntry :: Decoder k -> Decoder v -> Decoder (k, v)
    """  #334 (line in Coconut source)
    return _coconut_tail_call_of(fields)({"mapKey": key, "mapValue": value}, tuple)  #335 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pairFromMapEntry)  #331 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #338 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #338 (line in Coconut source)

@_coconut_tco  #338 (line in Coconut source)
def pair(first: Decoder[_coconut_typevar_A_10], second: Decoder[_coconut_typevar_B_1]) -> Decoder[(_coconut.typing.Tuple[_coconut_typevar_A_10, _coconut_typevar_B_1])]:  #338 (line in Coconut source)
    """
    pair :: Decoder a -> Decoder b -> Decoder (a, b)
    """  #341 (line in Coconut source)
    return _coconut_tail_call_of(fields)({"_1": first, "_2": second}, tuple)  #342 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pair)  #338 (line in Coconut source)


def fields(decoders: T.Mapping[str, Decoder[T.Any]], make: _coconut.typing.Callable[[T.List[T.Any]], T.Any]) -> Decoder[T.Any]:  #345 (line in Coconut source)
    """A decoder of a record, from a decoder for each field, and a function of all of the values."""  #346 (line in Coconut source)
    expected = Record({name: decoders[name].expected for name in sorted(decoders)})  #347 (line in Coconut source)
    return Decoder(  #348 (line in Coconut source)
        lambda e: (  #349 (line in Coconut source)
            _collected((decoder.extract(e.fields[name]) for name, decoder in decoders.items())).__fmap__(make)  #350 (line in Coconut source)
            if (isinstance)(e, RecordLit) and e.fields.keys() == decoders.keys() else typeError(expected, e)),  #351 (line in Coconut source)
        expected)  #353 (line in Coconut source)


#: unit :: Decoder ()
if not TYPE_CHECKING: _coconut_lazy_annotate_def(fields)  #345 (line in Coconut source)


unit: Decoder[(_coconut.typing.Tuple[()])] = fields({}, tuple)  #358 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #358 (line in Coconut source)

#: localTime :: Decoder LocalTime
localTime: Decoder[LocalTime] = fields({"date": day, "time": timeOfDay}, lambda xs: LocalTime(*xs))  #361 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #361 (line in Coconut source)

#: zonedTime :: Decoder ZonedTime
if TYPE_CHECKING:  #364 (line in Coconut source)
    _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(ZonedTime(LocalTime(date, time), zone)) for [date, time, zone] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #365 (line in Coconut source)
else:  #364 (line in Coconut source)
    @_coconut_tco  #364 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #364 (line in Coconut source)
    def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #364 (line in Coconut source)
        _coconut_match_check_3 = False  #364 (line in Coconut source)
        if TYPE_CHECKING:  #364 (line in Coconut source)
            _coconut_match_set_name_date = _coconut_sentinel  #364 (line in Coconut source)
            _coconut_match_set_name_time = _coconut_sentinel  #364 (line in Coconut source)
            _coconut_match_set_name_zone = _coconut_sentinel  #364 (line in Coconut source)
            date = _coconut_sentinel  #364 (line in Coconut source)
            time = _coconut_sentinel  #364 (line in Coconut source)
            zone = _coconut_sentinel  #364 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #364 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #364 (line in Coconut source)
        if _coconut_match_args_len == 1:  #364 (line in Coconut source)
            _coconut_match_temp_23 = _coconut_match_args[0]  #364 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_23, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_23, _coconut.list) or _coconut.isinstance(_coconut_match_temp_23, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_23) == 3):  #364 (line in Coconut source)
                _coconut_match_set_name_date = _coconut_match_temp_23[0]  #364 (line in Coconut source)
                _coconut_match_set_name_time = _coconut_match_temp_23[1]  #364 (line in Coconut source)
                _coconut_match_set_name_zone = _coconut_match_temp_23[2]  #364 (line in Coconut source)
                if not _coconut_match_kwargs:  #364 (line in Coconut source)
                    _coconut_match_check_3 = True  #364 (line in Coconut source)
        if _coconut_match_check_3:  #364 (line in Coconut source)
            date = _coconut_match_set_name_date  #364 (line in Coconut source)
            time = _coconut_match_set_name_time  #364 (line in Coconut source)
            zone = _coconut_match_set_name_zone  #364 (line in Coconut source)
        if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_23, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_23, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_23, _coconut.str_like_types)):  #364 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'{"date": day, "time": timeOfDay, "timeZone": timeZone}, (def ([date, time, zone]) => ZonedTime(LocalTime(date, time), zone))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #364 (line in Coconut source)
        if _coconut_match_check_3 is False:  #364 (line in Coconut source)
            raise _coconut_FunctionMatchError('{"date": day, "time": timeOfDay, "timeZone": timeZone}, (def ([date, time, zone]) => ZonedTime(LocalTime(date, time), zone))', _coconut_match_args, _coconut_match_kwargs)  #364 (line in Coconut source)
        return _coconut_tail_call_of(ZonedTime)(LocalTime(date, time), zone)  #365 (line in Coconut source)

zonedTime: Decoder[ZonedTime] = fields(  #364 (line in Coconut source)
    {"date": day, "time": timeOfDay, "timeZone": timeZone}, (((lambda _coconut_lambda_arg_0: ([(ZonedTime(LocalTime(date, time), zone)) for [date, time, zone] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)))  #365 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #364 (line in Coconut source)

#: utcTime :: Decoder UTCTime
utcTime: Decoder[UTCTime] = zonedTime.__fmap__(zonedTimeToUTC)  #369 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #369 (line in Coconut source)


def alternatives(decoders: T.Mapping[str, _coconut.typing.Optional[Decoder[T.Any]]]) -> Decoder[T.Any]:  #372 (line in Coconut source)
    """A decoder of a union: each alternative's value, or its name if it doesn't have one."""  #373 (line in Coconut source)
    expected = Union({name: decoder.expected if decoder is not None else None for name, decoder in sorted(  #374 (line in Coconut source)
        decoders.items(), key=_coconut.operator.itemgetter((0)))})  #375 (line in Coconut source)

    if TYPE_CHECKING:  #378 (line in Coconut source)
        @_coconut_tco  #378 (line in Coconut source)
        def extract(e: Expr) -> Extractor[T.Any]:  #378 (line in Coconut source)

            _coconut_case_fields_9 = _coconut_match_fields(None, Field, 'Field', 2)  # type: _coconut_matched_fields  #380 (line in Coconut source)
            _coconut_case_fields_10 = _coconut_match_fields(None, Union, 'Union', 1)  # type: _coconut_matched_fields  #380 (line in Coconut source)
            _coconut_case_fields_11 = _coconut_match_fields(None, App, 'App', 2)  # type: _coconut_matched_fields  #381 (line in Coconut source)
            _coconut_case_fields_12 = _coconut_match_fields(None, Field, 'Field', 2)  # type: _coconut_matched_fields  #381 (line in Coconut source)
            _coconut_case_fields_13 = _coconut_match_fields(None, Union, 'Union', 1)  # type: _coconut_matched_fields  #381 (line in Coconut source)
            if _coconut.isinstance(e, Field) and _coconut.bool():  #380 (line in Coconut source)
                _coconut_case_item_4 = _coconut.fields_of(Field)(e)[0]  #380 (line in Coconut source)
                assert _coconut.isinstance(_coconut_case_item_4, Union)  #380 (line in Coconut source)
                _coconut_case_name_0 = _coconut.fields_of(Field)(e)[1]  #380 (line in Coconut source)
                if decoders.get(_coconut_case_name_0, 0) is None:  #380 (line in Coconut source)
                    return Success(_coconut_case_name_0)  #380 (line in Coconut source)
            if _coconut.isinstance(e, App) and _coconut.bool():  #382 (line in Coconut source)
                x = _coconut_sentinel  #381 (line in Coconut source)
                _coconut_case_item_5 = _coconut.fields_of(App)(e)[0]  #382 (line in Coconut source)
                assert _coconut.isinstance(_coconut_case_item_5, Field)  #382 (line in Coconut source)
                _coconut_case_item_6 = _coconut.fields_of(Field)(_coconut_case_item_5)[0]  #382 (line in Coconut source)
                assert _coconut.isinstance(_coconut_case_item_6, Union)  #382 (line in Coconut source)
                _coconut_case_name_1 = _coconut.fields_of(Field)(_coconut_case_item_5)[1]  #382 (line in Coconut source)
                if decoders.get(_coconut_case_name_1) is not None:  #382 (line in Coconut source)
                    return T.cast(Decoder, decoders[_coconut_case_name_1]).extract(x)  #383 (line in Coconut source)
            _coconut_case_e_0 = _coconut_sentinel  #384 (line in Coconut source)
            return typeError(expected, _coconut_case_e_0)  #384 (line in Coconut source)

    else:  #378 (line in Coconut source)
        @_coconut_tco  #378 (line in Coconut source)
        @_coconut_match_params('0 e', {"e": 'Expr', "return": 'Extractor[T.Any]'}, closure={"Expr": lambda: Expr, "Extractor": lambda: Extractor, "T": lambda: T})  #379 (line in Coconut source)
        def extract(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #378 (line in Coconut source)

            _coconut_match_check_4 = False  # type: _coconut.bool  #378 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #378 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #378 (line in Coconut source)
            if not _coconut_match_check_4:  #380 (line in Coconut source)
                if _coconut_match_args_len == 1:  #380 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_args[0]  #380 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_24, Field):  #380 (line in Coconut source)
                        _coconut_match_temp_25 = _coconut_match_fields(_coconut_match_temp_24, Field, 'Field', 2)  # type: _coconut_matched_fields  #380 (line in Coconut source)
                        if _coconut_match_temp_25 is not None:  #380 (line in Coconut source)
                            _coconut_match_temp_26 = _coconut_match_temp_25[0]  #380 (line in Coconut source)
                            _coconut_match_set_name_name = _coconut_match_temp_25[1]  #380 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_26, Union):  #380 (line in Coconut source)
                                _coconut_match_temp_27 = _coconut_match_fields(_coconut_match_temp_26, Union, 'Union', 1)  # type: _coconut_matched_fields  #380 (line in Coconut source)
                                if _coconut_match_temp_27 is not None:  #380 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #380 (line in Coconut source)
                                        _coconut_match_check_4 = True  #380 (line in Coconut source)
                if _coconut_match_check_4:  #380 (line in Coconut source)
                    name = _coconut_match_set_name_name  #380 (line in Coconut source)
                    if decoders.get(name, 0) is None:  #380 (line in Coconut source)

                        return _coconut_tail_call_of(Success)(name)  #380 (line in Coconut source)
                    else:  #380 (line in Coconut source)
                        _coconut_match_check_4 = False  #380 (line in Coconut source)

            if not _coconut_match_check_4:  #381 (line in Coconut source)
                if _coconut_match_args_len == 1:  #381 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_args[0]  #381 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_28, App):  #381 (line in Coconut source)
                        _coconut_match_temp_29 = _coconut_match_fields(_coconut_match_temp_28, App, 'App', 2)  # type: _coconut_matched_fields  #381 (line in Coconut source)
                        if _coconut_match_temp_29 is not None:  #381 (line in Coconut source)
                            _coconut_match_temp_30 = _coconut_match_temp_29[0]  #381 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_29[1]  #381 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_30, Field):  #381 (line in Coconut source)
                                _coconut_match_temp_31 = _coconut_match_fields(_coconut_match_temp_30, Field, 'Field', 2)  # type: _coconut_matched_fields  #381 (line in Coconut source)
                                if _coconut_match_temp_31 is not None:  #381 (line in Coconut source)
                                    _coconut_match_temp_32 = _coconut_match_temp_31[0]  #381 (line in Coconut source)
                                    _coconut_match_set_name_name = _coconut_match_temp_31[1]  #381 (line in Coconut source)
                                    if _coconut.isinstance(_coconut_match_temp_32, Union):  #381 (line in Coconut source)
                                        _coconut_match_temp_33 = _coconut_match_fields(_coconut_match_temp_32, Union, 'Union', 1)  # type: _coconut_matched_fields  #381 (line in Coconut source)
                                        if _coconut_match_temp_33 is not None:  #381 (line in Coconut source)
                                            if not _coconut_match_kwargs:  #381 (line in Coconut source)
                                                _coconut_match_check_4 = True  #381 (line in Coconut source)
                if _coconut_match_check_4:  #381 (line in Coconut source)
                    name = _coconut_match_set_name_name  #381 (line in Coconut source)
                    x = _coconut_match_set_name_x  #381 (line in Coconut source)
                    if decoders.get(name) is not None:  #382 (line in Coconut source)

                        return _coconut_tail_call_of(T.cast(Decoder, decoders[name]).extract)(x)  #383 (line in Coconut source)
                    else:  #382 (line in Coconut source)
                        _coconut_match_check_4 = False  #381 (line in Coconut source)

            if not _coconut_match_check_4:  #384 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("e" in _coconut_match_kwargs)):  #384 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("e")  #384 (line in Coconut source)
                    _coconut_match_set_name_e = _coconut_match_temp_34  #384 (line in Coconut source)
                    if not _coconut_match_kwargs:  #384 (line in Coconut source)
                        _coconut_match_check_4 = True  #384 (line in Coconut source)
                if _coconut_match_check_4:  #384 (line in Coconut source)
                    e = _coconut_match_set_name_e  #384 (line in Coconut source)

                    return _coconut_tail_call_of(typeError)(expected, e)  #384 (line in Coconut source)


            if _coconut_match_check_4 is False:  #378 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def extract:', _coconut_match_args, _coconut_match_kwargs)  #378 (line in Coconut source)




    return Decoder(extract, expected)  #386 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(alternatives)  #372 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #389 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #389 (line in Coconut source)

def function(encoder: Encoder[_coconut_typevar_A_11], argument: Expr, decoder: Decoder[_coconut_typevar_B_2]) -> Decoder[_coconut.typing.Callable[[_coconut_typevar_A_11], _coconut_typevar_B_2]]:  #389 (line in Coconut source)
    """
    function :: Encoder a -> Decoder b -> Decoder (a -> b)
    -- argument is the type that the function can take, which for an int isn't
    --  only the one that it's written as
    """  #394 (line in Coconut source)
    return Decoder(lambda e: Success(lambda x: _applied(decoder, e, encoder.embed(x))), Pi("_", argument, decoder.expected))  #395 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(function)  #389 (line in Coconut source)


@_coconut_tco  #398 (line in Coconut source)
def _applied(decoder: Decoder[T.Any], func: Expr, x: Expr) -> T.Any:  #398 (line in Coconut source)
    _coconut_case_match_to_2 = typeOf(func)  #399 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #400 (line in Coconut source)
    if TYPE_CHECKING:  #400 (line in Coconut source)
        _coconut_match_set_name_tp = _coconut_sentinel  #400 (line in Coconut source)
        tp = _coconut_sentinel  #400 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_2, Right):  #400 (line in Coconut source)
        _coconut_match_temp_35 = _coconut_match_fields(_coconut_case_match_to_2, Right, 'Right', 1)  # type: _coconut_matched_fields  #400 (line in Coconut source)
        if _coconut_match_temp_35 is not None:  #400 (line in Coconut source)
            _coconut_match_temp_36 = _coconut_match_temp_35[0]  #400 (line in Coconut source)
            if _coconut.isinstance(_coconut_match_temp_36, Pi):  #400 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_fields(_coconut_match_temp_36, Pi, 'Pi', 3)  # type: _coconut_matched_fields  #400 (line in Coconut source)
                if _coconut_match_temp_37 is not None:  #400 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_match_temp_37[1]  #400 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #400 (line in Coconut source)
    if _coconut_case_match_check_2:  #400 (line in Coconut source)
        tp = _coconut_match_set_name_tp  #400 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #400 (line in Coconut source)
        return _coconut_tail_call_of(extracted)(decoder, normalize(App(func, _fitted(tp, x))))  #400 (line in Coconut source)
    return _coconut_tail_call_of(extracted)(decoder, normalize(App(func, x)))  #401 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_applied)  #398 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #404 (line in Coconut source)

def extracted(decoder: Decoder[_coconut_typevar_A_12], e: Expr) -> _coconut_typevar_A_12:  #404 (line in Coconut source)
    """What a decoder gets from an expression, or an ExtractErrors."""  #405 (line in Coconut source)
    _coconut_case_match_to_3 = decoder.extract(e)  #406 (line in Coconut source)
    _coconut_case_match_check_3 = False  # type: _coconut.bool  #407 (line in Coconut source)
    if TYPE_CHECKING:  #407 (line in Coconut source)
        _coconut_case_match_to_3_orig = _coconut_case_match_to_3  #407 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_sentinel  #407 (line in Coconut source)
        x = _coconut_sentinel  #407 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_3, Success):  #407 (line in Coconut source)
        _coconut_match_temp_38 = _coconut_match_fields(_coconut_case_match_to_3, Success, 'Success', 1)  # type: _coconut_matched_fields  #407 (line in Coconut source)
        if _coconut_match_temp_38 is not None:  #407 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_38[0]  #407 (line in Coconut source)
            _coconut_case_match_check_3 = True  #407 (line in Coconut source)
    if _coconut_case_match_check_3:  #407 (line in Coconut source)
        x = _coconut_match_set_name_x  #407 (line in Coconut source)
    if _coconut_case_match_check_3 is True:  #407 (line in Coconut source)
        return x  #408 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #409 (line in Coconut source)
        if TYPE_CHECKING:  #409 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #409 (line in Coconut source)
            _coconut_match_set_name_errors = _coconut_sentinel  #409 (line in Coconut source)
            errors = _coconut_sentinel  #409 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_3, Failure):  #409 (line in Coconut source)
            _coconut_match_temp_39 = _coconut_match_fields(_coconut_case_match_to_3, Failure, 'Failure', 1)  # type: _coconut_matched_fields  #409 (line in Coconut source)
            if _coconut_match_temp_39 is not None:  #409 (line in Coconut source)
                _coconut_match_set_name_errors = _coconut_match_temp_39[0]  #409 (line in Coconut source)
                _coconut_case_match_check_3 = True  #409 (line in Coconut source)
        if _coconut_case_match_check_3:  #409 (line in Coconut source)
            errors = _coconut_match_set_name_errors  #409 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #409 (line in Coconut source)
            raise ExtractErrors(errors)  #410 (line in Coconut source)


    if _coconut_case_match_check_3 is False:  #406 (line in Coconut source)
        if TYPE_CHECKING:  #406 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #406 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_3, _coconut.unhandled_data_type(Success, 1)[0] or Success) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.unhandled_data_type(Failure, 1)[0] or Failure):  #406 (line in Coconut source)
                _coconut.match_already_handled()  #406 (line in Coconut source)
            else:  #406 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_3)  #406 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_3)  #406 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(extracted)  #404 (line in Coconut source)


if TYPE_CHECKING:  #413 (line in Coconut source)
    @_coconut_tco  #413 (line in Coconut source)
    def _fitted(tp: Expr, e: Expr) -> Expr:  #413 (line in Coconut source)
        """An expression with Naturals for its Integers, where its type has them."""  #413 (line in Coconut source)

        _coconut_case_fields_14 = _coconut_match_fields(None, Builtin, 'Builtin', 1)  # type: _coconut_matched_fields  #416 (line in Coconut source)
        _coconut_case_fields_15 = _coconut_match_fields(None, IntegerLit, 'IntegerLit', 1)  # type: _coconut_matched_fields  #416 (line in Coconut source)
        _coconut_case_fields_16 = _coconut_match_fields(None, App, 'App', 2)  # type: _coconut_matched_fields  #420 (line in Coconut source)
        _coconut_case_fields_17 = _coconut_match_fields(None, Builtin, 'Builtin', 1)  # type: _coconut_matched_fields  #420 (line in Coconut source)
        _coconut_case_fields_18 = _coconut_match_fields(None, ListLit, 'ListLit', 2)  # type: _coconut_matched_fields  #420 (line in Coconut source)
        _coconut_case_fields_19 = _coconut_match_fields(None, App, 'App', 2)  # type: _coconut_matched_fields  #421 (line in Coconut source)
        _coconut_case_fields_20 = _coconut_match_fields(None, Builtin, 'Builtin', 1)  # type: _coconut_matched_fields  #421 (line in Coconut source)
        _coconut_case_fields_21 = _coconut_match_fields(None, ListLit, 'ListLit', 2)  # type: _coconut_matched_fields  #421 (line in Coconut source)
        _coconut_case_fields_22 = _coconut_match_fields(None, App, 'App', 2)  # type: _coconut_matched_fields  #422 (line in Coconut source)
        _coconut_case_fields_23 = _coconut_match_fields(None, Builtin, 'Builtin', 1)  # type: _coconut_matched_fields  #422 (line in Coconut source)
        _coconut_case_fields_24 = _coconut_match_fields(None, Some, 'Some', 1)  # type: _coconut_matched_fields  #422 (line in Coconut source)
        _coconut_case_fields_25 = _coconut_match_fields(None, App, 'App', 2)  # type: _coconut_matched_fields  #423 (line in Coconut source)
        _coconut_case_fields_26 = _coconut_match_fields(None, Builtin, 'Builtin', 1)  # type: _coconut_matched_fields  #423 (line in Coconut source)
        _coconut_case_fields_27 = _coconut_match_fields(None, Record, 'Record', 1)  # type: _coconut_matched_fields  #424 (line in Coconut source)
        _coconut_case_fields_28 = _coconut_match_fields(None, RecordLit, 'RecordLit', 1)  # type: _coconut_matched_fields  #424 (line in Coconut source)
        _coconut_case_fields_29 = _coconut_match_fields(None, Union, 'Union', 1)  # type: _coconut_matched_fields  #425 (line in Coconut source)
        _coconut_case_fields_30 = _coconut_match_fields(None, App, 'App', 2)  # type: _coconut_matched_fields  #425 (line in Coconut source)
        _coconut_case_fields_31 = _coconut_match_fields(None, Field, 'Field', 2)  # type: _coconut_matched_fields  #425 (line in Coconut source)
        _coconut_case_fields_32 = _coconut_match_fields(None, Union, 'Union', 1)  # type: _coconut_matched_fields  #426 (line in Coconut source)
        _coconut_case_fields_33 = _coconut_match_fields(None, Field, 'Field', 2)  # type: _coconut_matched_fields  #426 (line in Coconut source)
        if _coconut.isinstance(tp, Builtin) and _coconut.isinstance(e, IntegerLit) and _coconut.bool():  #416 (line in Coconut source)
            _coconut_case_item_7 = _coconut.fields_of(Builtin)(tp)[0]  #416 (line in Coconut source)
            assert _coconut_case_item_7 == "Natural"  #416 (line in Coconut source)
            n = _coconut.fields_of(IntegerLit)(e)[0]  #416 (line in Coconut source)
            if n < 0:  #417 (line in Coconut source)
                raise ExtractErrors([ExtractionError(f"Error: {n} isn't a Natural"),])  #418 (line in Coconut source)
            return NaturalLit(n)  #419 (line in Coconut source)
        if _coconut.isinstance(tp, App) and _coconut.isinstance(e, ListLit) and _coconut.bool():  #420 (line in Coconut source)
            _coconut_case_item_8 = _coconut.fields_of(App)(tp)[0]  #420 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_8, Builtin)  #420 (line in Coconut source)
            _coconut_case_item_9 = _coconut.fields_of(Builtin)(_coconut_case_item_8)[0]  #420 (line in Coconut source)
            assert _coconut_case_item_9 == "List"  #420 (line in Coconut source)
            _coconut_case_item_10 = _coconut.fields_of(ListLit)(e)[0]  #420 (line in Coconut source)
            assert _coconut_case_item_10 is None  #420 (line in Coconut source)
            _coconut_case_tp_0 = _coconut.fields_of(App)(tp)[1]  #420 (line in Coconut source)
            items = _coconut.fields_of(ListLit)(e)[1]  #420 (line in Coconut source)
            return ListLit(None, tuple((_fitted(_coconut_case_tp_0, x) for x in items)))  #420 (line in Coconut source)
        if _coconut.isinstance(tp, App) and _coconut.isinstance(e, ListLit) and _coconut.bool():  #421 (line in Coconut source)
            _coconut_case_tp_1 = _coconut_sentinel  #421 (line in Coconut source)
            _coconut_case_item_11 = _coconut.fields_of(App)(tp)[0]  #421 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_11, Builtin)  #421 (line in Coconut source)
            _coconut_case_item_12 = _coconut.fields_of(Builtin)(_coconut_case_item_11)[0]  #421 (line in Coconut source)
            assert _coconut_case_item_12 == "List"  #421 (line in Coconut source)
            return ListLit(_coconut_case_tp_1, ())  #421 (line in Coconut source)
        if _coconut.isinstance(tp, App) and _coconut.isinstance(e, Some) and _coconut.bool():  #422 (line in Coconut source)
            _coconut_case_item_13 = _coconut.fields_of(App)(tp)[0]  #422 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_13, Builtin)  #422 (line in Coconut source)
            _coconut_case_item_14 = _coconut.fields_of(Builtin)(_coconut_case_item_13)[0]  #422 (line in Coconut source)
            assert _coconut_case_item_14 == "Optional"  #422 (line in Coconut source)
            _coconut_case_tp_2 = _coconut.fields_of(App)(tp)[1]  #422 (line in Coconut source)
            _coconut_case_x_0 = _coconut.fields_of(Some)(e)[0]  #422 (line in Coconut source)
            return Some(_fitted(_coconut_case_tp_2, _coconut_case_x_0))  #422 (line in Coconut source)
        if _coconut.isinstance(tp, App) and _coconut.bool():  #423 (line in Coconut source)
            _coconut_case_item_15 = _coconut.fields_of(App)(tp)[0]  #423 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_15, Builtin)  #423 (line in Coconut source)
            _coconut_case_item_16 = _coconut.fields_of(Builtin)(_coconut_case_item_15)[0]  #423 (line in Coconut source)
            assert _coconut_case_item_16 == "Optional"  #423 (line in Coconut source)
            _coconut_case_tp_3 = _coconut.fields_of(App)(tp)[1]  #423 (line in Coconut source)
            return App(Builtin("None"), _coconut_case_tp_3)  #423 (line in Coconut source)
        if _coconut.isinstance(tp, Record) and _coconut.isinstance(e, RecordLit):  #424 (line in Coconut source)
            _coconut_case_types_0 = _coconut_sentinel  #424 (line in Coconut source)
            xs = _coconut.fields_of(RecordLit)(e)[0]  #424 (line in Coconut source)
            return RecordLit({name: _fitted(_coconut_case_types_0[name], x) for name, x in xs.items()})  #424 (line in Coconut source)
        if _coconut.isinstance(tp, Union) and _coconut.isinstance(e, App) and _coconut.bool():  #425 (line in Coconut source)
            _coconut_case_tp_4 = _coconut_case_types_1 = _coconut_sentinel  #425 (line in Coconut source)
            _coconut_case_item_17 = _coconut.fields_of(App)(e)[0]  #425 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_17, Field)  #425 (line in Coconut source)
            _coconut_case_name_2 = _coconut.fields_of(Field)(_coconut_case_item_17)[1]  #425 (line in Coconut source)
            _coconut_case_x_1 = _coconut.fields_of(App)(e)[1]  #425 (line in Coconut source)
            return App(Field(_coconut_case_tp_4, _coconut_case_name_2), _fitted(T.cast(Expr, _coconut_case_types_1[_coconut_case_name_2]), _coconut_case_x_1))  #425 (line in Coconut source)
        if _coconut.isinstance(tp, Union) and _coconut.isinstance(e, Field):  #426 (line in Coconut source)
            _coconut_case_tp_5 = _coconut_sentinel  #426 (line in Coconut source)
            _coconut_case_name_3 = _coconut.fields_of(Field)(e)[1]  #426 (line in Coconut source)
            return Field(_coconut_case_tp_5, _coconut_case_name_3)  #426 (line in Coconut source)
        _coconut_case_e_1 = _coconut_sentinel  #427 (line in Coconut source)
        return _coconut_case_e_1  #427 (line in Coconut source)


# Records and unions, a field at a time:


else:  #413 (line in Coconut source)
    @_coconut_tco  #413 (line in Coconut source)
    @_coconut_match_params('0 tp, e', {"tp": 'Expr', "e": 'Expr', "return": 'Expr'})  #414 (line in Coconut source)
    def _fitted(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #413 (line in Coconut source)
        """An expression with Naturals for its Integers, where its type has them."""  #413 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #413 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #413 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #413 (line in Coconut source)
        if not _coconut_match_check_5:  #416 (line in Coconut source)
            if _coconut_match_args_len == 2:  #416 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[0]  #416 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_args[1]  #416 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_40, Builtin)) and (_coconut.isinstance(_coconut_match_temp_41, IntegerLit)):  #416 (line in Coconut source)
                    _coconut_match_temp_42 = _coconut_match_fields(_coconut_match_temp_40, Builtin, 'Builtin', 1)  # type: _coconut_matched_fields  #416 (line in Coconut source)
                    _coconut_match_temp_43 = _coconut_match_fields(_coconut_match_temp_41, IntegerLit, 'IntegerLit', 1)  # type: _coconut_matched_fields  #416 (line in Coconut source)
                    if (_coconut_match_temp_42 is not None) and (_coconut_match_temp_42[0] == "Natural") and (_coconut_match_temp_43 is not None):  #416 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_43[0]  #416 (line in Coconut source)
                        if not _coconut_match_kwargs:  #416 (line in Coconut source)
                            _coconut_match_check_5 = True  #416 (line in Coconut source)
            if _coconut_match_check_5:  #416 (line in Coconut source)
                n = _coconut_match_set_name_n  #416 (line in Coconut source)

                if n < 0:  #417 (line in Coconut source)
                    raise ExtractErrors([ExtractionError(f"Error: {n} isn't a Natural"),])  #418 (line in Coconut source)
                return _coconut_tail_call_of(NaturalLit)(n)  #419 (line in Coconut source)

        if not _coconut_match_check_5:  #420 (line in Coconut source)
            if _coconut_match_args_len == 2:  #420 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_match_args[0]  #420 (line in Coconut source)
                _coconut_match_temp_45 = _coconut_match_args[1]  #420 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_44, App)) and (_coconut.isinstance(_coconut_match_temp_45, ListLit)):  #420 (line in Coconut source)
                    _coconut_match_temp_46 = _coconut_match_fields(_coconut_match_temp_44, App, 'App', 2)  # type: _coconut_matched_fields  #420 (line in Coconut source)
                    _coconut_match_temp_47 = _coconut_match_fields(_coconut_match_temp_45, ListLit, 'ListLit', 2)  # type: _coconut_matched_fields  #420 (line in Coconut source)
                    if (_coconut_match_temp_46 is not None) and (_coconut_match_temp_47 is not None) and (_coconut_match_temp_47[0] is None):  #420 (line in Coconut source)
                        _coconut_match_temp_48 = _coconut_match_temp_46[0]  #420 (line in Coconut source)
                        _coconut_match_set_name_tp = _coconut_match_temp_46[1]  #420 (line in Coconut source)
                        _coconut_match_set_name_items = _coconut_match_temp_47[1]  #420 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_48, Builtin):  #420 (line in Coconut source)
                            _coconut_match_temp_49 = _coconut_match_fields(_coconut_match_temp_48, Builtin, 'Builtin', 1)  # type: _coconut_matched_fields  #420 (line in Coconut source)
                            if (_coconut_match_temp_49 is not None) and (_coconut_match_temp_49[0] == "List"):  #420 (line in Coconut source)
                                if not _coconut_match_kwargs:  #420 (line in Coconut source)
                                    _coconut_match_check_5 = True  #420 (line in Coconut source)
            if _coconut_match_check_5:  #420 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #420 (line in Coconut source)
                items = _coconut_match_set_name_items  #420 (line in Coconut source)

                return _coconut_tail_call_of(ListLit)(None, tuple((_fitted(tp, x) for x in items)))  #420 (line in Coconut source)

        if not _coconut_match_check_5:  #421 (line in Coconut source)
            if not TYPE_CHECKING:  #421 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[0], App)) if _coconut_match_args_len == 2 else False  #421 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #421 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("tp" not in _coconut_match_kwargs):  #421 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_match_args[0]  #421 (line in Coconut source)
                    _coconut_match_temp_50 = _coconut_match_args[0]  #421 (line in Coconut source)
                    _coconut_match_temp_51 = _coconut_match_args[1]  #421 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_temp_50, App)) and (_coconut.isinstance(_coconut_match_temp_51, ListLit)):  #421 (line in Coconut source)
                        _coconut_match_temp_52 = _coconut_match_fields(_coconut_match_temp_50, App, 'App', 2)  # type: _coconut_matched_fields  #421 (line in Coconut source)
                        _coconut_match_temp_53 = _coconut_match_fields(_coconut_match_temp_51, ListLit, 'ListLit', 2)  # type: _coconut_matched_fields  #421 (line in Coconut source)
                        if (_coconut_match_temp_52 is not None) and (_coconut_match_temp_53 is not None):  #421 (line in Coconut source)
                            _coconut_match_temp_54 = _coconut_match_temp_52[0]  #421 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_54, Builtin):  #421 (line in Coconut source)
                                _coconut_match_temp_55 = _coconut_match_fields(_coconut_match_temp_54, Builtin, 'Builtin', 1)  # type: _coconut_matched_fields  #421 (line in Coconut source)
                                if (_coconut_match_temp_55 is not None) and (_coconut_match_temp_55[0] == "List"):  #421 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #421 (line in Coconut source)
                                        _coconut_match_check_5 = True  #421 (line in Coconut source)
                if _coconut_match_check_5:  #421 (line in Coconut source)
                    tp = _coconut_match_set_name_tp  #421 (line in Coconut source)

                    return _coconut_tail_call_of(ListLit)(tp, ())  #421 (line in Coconut source)

        if not _coconut_match_check_5:  #422 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #422 (line in Coconut source)
                if _coconut_match_args_len == 2:  #422 (line in Coconut source)
                    _coconut_match_temp_56 = _coconut_match_args[0]  #422 (line in Coconut source)
                    _coconut_match_temp_57 = _coconut_match_args[1]  #422 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_temp_56, App)) and (_coconut.isinstance(_coconut_match_temp_57, Some)):  #422 (line in Coconut source)
                        _coconut_match_temp_58 = _coconut_match_fields(_coconut_match_temp_56, App, 'App', 2)  # type: _coconut_matched_fields  #422 (line in Coconut source)
                        _coconut_match_temp_59 = _coconut_match_fields(_coconut_match_temp_57, Some, 'Some', 1)  # type: _coconut_matched_fields  #422 (line in Coconut source)
                        if (_coconut_match_temp_58 is not None) and (_coconut_match_temp_59 is not None):  #422 (line in Coconut source)
                            _coconut_match_temp_60 = _coconut_match_temp_58[0]  #422 (line in Coconut source)
                            _coconut_match_set_name_tp = _coconut_match_temp_58[1]  #422 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_59[0]  #422 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_60, Builtin):  #422 (line in Coconut source)
                                _coconut_match_temp_61 = _coconut_match_fields(_coconut_match_temp_60, Builtin, 'Builtin', 1)  # type: _coconut_matched_fields  #422 (line in Coconut source)
                                if (_coconut_match_temp_61 is not None) and (_coconut_match_temp_61[0] == "Optional"):  #422 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #422 (line in Coconut source)
                                        _coconut_match_check_5 = True  #422 (line in Coconut source)
                if _coconut_match_check_5:  #422 (line in Coconut source)
                    tp = _coconut_match_set_name_tp  #422 (line in Coconut source)
                    x = _coconut_match_set_name_x  #422 (line in Coconut source)

                    return _coconut_tail_call_of(Some)(_fitted(tp, x))  #422 (line in Coconut source)

        if not _coconut_match_check_5:  #423 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #423 (line in Coconut source)
                if _coconut_match_args_len == 2:  #423 (line in Coconut source)
                    _coconut_match_temp_62 = _coconut_match_args[0]  #423 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_62, App):  #423 (line in Coconut source)
                        _coconut_match_temp_63 = _coconut_match_fields(_coconut_match_temp_62, App, 'App', 2)  # type: _coconut_matched_fields  #423 (line in Coconut source)
                        if _coconut_match_temp_63 is not None:  #423 (line in Coconut source)
                            _coconut_match_temp_64 = _coconut_match_temp_63[0]  #423 (line in Coconut source)
                            _coconut_match_set_name_tp = _coconut_match_temp_63[1]  #423 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_64, Builtin):  #423 (line in Coconut source)
                                _coconut_match_temp_65 = _coconut_match_fields(_coconut_match_temp_64, Builtin, 'Builtin', 1)  # type: _coconut_matched_fields  #423 (line in Coconut source)
                                if (_coconut_match_temp_65 is not None) and (_coconut_match_temp_65[0] == "Optional"):  #423 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #423 (line in Coconut source)
                                        _coconut_match_check_5 = True  #423 (line in Coconut source)
                if _coconut_match_check_5:  #423 (line in Coconut source)
                    tp = _coconut_match_set_name_tp  #423 (line in Coconut source)

                    return _coconut_tail_call_of(App)(Builtin("None"), tp)  #423 (line in Coconut source)

        if not _coconut_match_check_5:  #424 (line in Coconut source)
            if _coconut_match_args_len == 2:  #424 (line in Coconut source)
                _coconut_match_temp_66 = _coconut_match_args[0]  #424 (line in Coconut source)
                _coconut_match_temp_67 = _coconut_match_args[1]  #424 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_66, Record)) and (_coconut.isinstance(_coconut_match_temp_67, RecordLit)):  #424 (line in Coconut source)
                    _coconut_match_temp_68 = _coconut_match_fields(_coconut_match_temp_66, Record, 'Record', 1)  # type: _coconut_matched_fields  #424 (line in Coconut source)
                    _coconut_match_temp_69 = _coconut_match_fields(_coconut_match_temp_67, RecordLit, 'RecordLit', 1)  # type: _coconut_matched_fields  #424 (line in Coconut source)
                    if (_coconut_match_temp_68 is not None) and (_coconut_match_temp_69 is not None):  #424 (line in Coconut source)
                        _coconut_match_set_name_types = _coconut_match_temp_68[0]  #424 (line in Coconut source)
                        _coconut_match_set_name_xs = _coconut_match_temp_69[0]  #424 (line in Coconut source)
                        if not _coconut_match_kwargs:  #424 (line in Coconut source)
                            _coconut_match_check_5 = True  #424 (line in Coconut source)
            if _coconut_match_check_5:  #424 (line in Coconut source)
                types = _coconut_match_set_name_types  #424 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #424 (line in Coconut source)

                return _coconut_tail_call_of(RecordLit)({name: _fitted(types[name], x) for name, x in xs.items()})  #424 (line in Coconut source)

        if not _coconut_match_check_5:  #425 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("tp" not in _coconut_match_kwargs):  #425 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_args[0]  #425 (line in Coconut source)
                _coconut_match_temp_70 = _coconut_match_args[0]  #425 (line in Coconut source)
                _coconut_match_temp_71 = _coconut_match_args[1]  #425 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_70, Union)) and (_coconut.isinstance(_coconut_match_temp_71, App)):  #425 (line in Coconut source)
                    _coconut_match_temp_72 = _coconut_match_fields(_coconut_match_temp_70, Union, 'Union', 1)  # type: _coconut_matched_fields  #425 (line in Coconut source)
                    _coconut_match_temp_73 = _coconut_match_fields(_coconut_match_temp_71, App, 'App', 2)  # type: _coconut_matched_fields  #425 (line in Coconut source)
                    if (_coconut_match_temp_72 is not None) and (_coconut_match_temp_73 is not None):  #425 (line in Coconut source)
                        _coconut_match_set_name_types = _coconut_match_temp_72[0]  #425 (line in Coconut source)
                        _coconut_match_temp_74 = _coconut_match_temp_73[0]  #425 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_73[1]  #425 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_74, Field):  #425 (line in Coconut source)
                            _coconut_match_temp_75 = _coconut_match_fields(_coconut_match_temp_74, Field, 'Field', 2)  # type: _coconut_matched_fields  #425 (line in Coconut source)
                            if _coconut_match_temp_75 is not None:  #425 (line in Coconut source)
                                _coconut_match_set_name_name = _coconut_match_temp_75[1]  #425 (line in Coconut source)
                                if not _coconut_match_kwargs:  #425 (line in Coconut source)
                                    _coconut_match_check_5 = True  #425 (line in Coconut source)
            if _coconut_match_check_5:  #425 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #425 (line in Coconut source)
                types = _coconut_match_set_name_types  #425 (line in Coconut source)
                name = _coconut_match_set_name_name  #425 (line in Coconut source)
                x = _coconut_match_set_name_x  #425 (line in Coconut source)

                return _coconut_tail_call_of(App)(Field(tp, name), _fitted(T.cast(Expr, types[name]), x))  #425 (line in Coconut source)

        if not _coconut_match_check_5:  #426 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("tp" not in _coconut_match_kwargs):  #426 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_args[0]  #426 (line in Coconut source)
                _coconut_match_temp_76 = _coconut_match_args[0]  #426 (line in Coconut source)
                _coconut_match_temp_77 = _coconut_match_args[1]  #426 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_76, Union)) and (_coconut.isinstance(_coconut_match_temp_77, Field)):  #426 (line in Coconut source)
                    _coconut_match_temp_78 = _coconut_match_fields(_coconut_match_temp_76, Union, 'Union', 1)  # type: _coconut_matched_fields  #426 (line in Coconut source)
                    _coconut_match_temp_79 = _coconut_match_fields(_coconut_match_temp_77, Field, 'Field', 2)  # type: _coconut_matched_fields  #426 (line in Coconut source)
                    if (_coconut_match_temp_78 is not None) and (_coconut_match_temp_79 is not None):  #426 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_79[1]  #426 (line in Coconut source)
                        if not _coconut_match_kwargs:  #426 (line in Coconut source)
                            _coconut_match_check_5 = True  #426 (line in Coconut source)
            if _coconut_match_check_5:  #426 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #426 (line in Coconut source)
                name = _coconut_match_set_name_name  #426 (line in Coconut source)

                return _coconut_tail_call_of(Field)(tp, name)  #426 (line in Coconut source)

        if not _coconut_match_check_5:  #427 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("e" in _coconut_match_kwargs)):  #427 (line in Coconut source)
                _coconut_match_temp_80 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("e")  #427 (line in Coconut source)
                _coconut_match_set_name_e = _coconut_match_temp_80  #427 (line in Coconut source)
                if not _coconut_match_kwargs:  #427 (line in Coconut source)
                    _coconut_match_check_5 = True  #427 (line in Coconut source)
            if _coconut_match_check_5:  #427 (line in Coconut source)
                e = _coconut_match_set_name_e  #427 (line in Coconut source)

                return e  #427 (line in Coconut source)






        if _coconut_match_check_5 is False:  #413 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _fitted:', _coconut_match_args, _coconut_match_kwargs)  #413 (line in Coconut source)




_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #433 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #441 (line in Coconut source)
_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #443 (line in Coconut source)
if TYPE_CHECKING:  #433 (line in Coconut source)
    class _coconut_data_fields_RecordDecoder(_coconut.typing.Tuple['T.Mapping[str, Decoder[T.Any]]', '_coconut.typing.Callable[[T.Mapping[str, T.Any]], _coconut_typevar_A_13]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_13]):  #433 (line in Coconut source)
        __match_args__ = ('decoders', 'make')  #433 (line in Coconut source)
        def __new__(cls, decoders: 'T.Mapping[str, Decoder[T.Any]]', make: '_coconut.typing.Callable[[T.Mapping[str, T.Any]], _coconut_typevar_A_13]'):  #433 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #433 (line in Coconut source)
        @_coconut.property  #433 (line in Coconut source)
        def decoders(self) -> 'T.Mapping[str, Decoder[T.Any]]':  #433 (line in Coconut source)
            raise _coconut.NotImplementedError()  #433 (line in Coconut source)
        @_coconut.property  #433 (line in Coconut source)
        def make(self) -> '_coconut.typing.Callable[[T.Mapping[str, T.Any]], _coconut_typevar_A_13]':  #433 (line in Coconut source)
            raise _coconut.NotImplementedError()  #433 (line in Coconut source)
else:  #433 (line in Coconut source)
    class _coconut_data_fields_RecordDecoder(_coconut.typing.NamedTuple("RecordDecoder", [("decoders", 'T.Mapping[str, Decoder[T.Any]]'), ("make", '_coconut.typing.Callable[[T.Mapping[str, T.Any]], _coconut_typevar_A_13]')]), _coconut.typing.Generic[_coconut_typevar_A_13]):  #433 (line in Coconut source)
        __slots__ = ()  #433 (line in Coconut source)
class RecordDecoder(_coconut_data_fields_RecordDecoder[_coconut_typevar_A_13], _coconut.typing.Generic[_coconut_typevar_A_13]):  #433 (line in Coconut source)
    """
    newtype RecordDecoder a
    -- an Applicative of fields, which record makes a Decoder from:

        record(liftA2(Server, field("host", strictText), field("port", natural)))
    """  #439 (line in Coconut source)
    __slots__ = ()  #433 (line in Coconut source)
    _coconut_is_data = True  #433 (line in Coconut source)
    __match_args__ = ('decoders', 'make')  #433 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #433 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #433 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #433 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #433 (line in Coconut source)
    def __eq__(self, other):  #433 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #433 (line in Coconut source)
    def __hash__(self):  #433 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #433 (line in Coconut source)
    if not TYPE_CHECKING:  #433 (line in Coconut source)
        decoders: T.Mapping[str, Decoder[T.Any]]  #433 (line in Coconut source)
        make: _coconut.typing.Callable[[T.Mapping[str, T.Any]], _coconut_typevar_A_13]  #433 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #433 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #433 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #433 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #433 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #433 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (decoders, make,) = _coconut.data_field_getters(2)  #433 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #433 (line in Coconut source)

    @staticmethod  #440 (line in Coconut source)
    def __pure__(x: _coconut_typevar_B_3) -> RecordDecoder[_coconut_typevar_B_3]:  #441 (line in Coconut source)
        return RecordDecoder({}, const(x))  #441 (line in Coconut source)


    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_13], _coconut_typevar_B_4]) -> RecordDecoder[_coconut_typevar_B_4]:  #443 (line in Coconut source)
        return RecordDecoder(self.decoders, _coconut_base_compose(self.make, (func, 0, False)))  #443 (line in Coconut source)


    def __ap__(self, other: RecordDecoder[T.Any]) -> RecordDecoder[T.Any]:  #445 (line in Coconut source)
        return RecordDecoder(  #445 (line in Coconut source)
            {**self.decoders, **other.decoders}, lambda xs: T.cast(T.Any, self.make(xs))(other.make(xs)))  #446 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('decoders', 'make'))  #445 (line in Coconut source)

_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #450 (line in Coconut source)

def field(name: str, decoder: Decoder[_coconut_typevar_A_14]) -> RecordDecoder[_coconut_typevar_A_14]:  #450 (line in Coconut source)
    """
    field :: Text -> Decoder a -> RecordDecoder a
    """  #453 (line in Coconut source)
    return RecordDecoder({name: decoder}, _coconut.operator.itemgetter((name)))  #454 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(field)  #450 (line in Coconut source)


_coconut_typevar_A_15 = _coconut.typing.TypeVar("_coconut_typevar_A_15", infer_variance=True)  #457 (line in Coconut source)

@_coconut_tco  #457 (line in Coconut source)
def record(decoder: RecordDecoder[_coconut_typevar_A_15]) -> Decoder[_coconut_typevar_A_15]:  #457 (line in Coconut source)
    """
    record :: RecordDecoder a -> Decoder a
    """  #460 (line in Coconut source)
    return _coconut_tail_call_of(fields)(decoder.decoders, lambda xs: decoder.make(dict(zip(decoder.decoders, xs))))  #461 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(record)  #457 (line in Coconut source)


_coconut_typevar_A_16 = _coconut.typing.TypeVar("_coconut_typevar_A_16", infer_variance=True)  #464 (line in Coconut source)
_coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  # type: ignore  #474 (line in Coconut source)
_coconut_typevar_B_6 = _coconut.typing.TypeVar("_coconut_typevar_B_6", infer_variance=True)  #476 (line in Coconut source)
if TYPE_CHECKING:  #464 (line in Coconut source)
    class _coconut_data_fields_UnionDecoder(_coconut.typing.Tuple['T.Mapping[str, Decoder[_coconut_typevar_A_16]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_16]):  #464 (line in Coconut source)
        __match_args__ = ('decoders',)  #464 (line in Coconut source)
        def __new__(cls, decoders: 'T.Mapping[str, Decoder[_coconut_typevar_A_16]]'):  #464 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #464 (line in Coconut source)
        @_coconut.property  #464 (line in Coconut source)
        def decoders(self) -> 'T.Mapping[str, Decoder[_coconut_typevar_A_16]]':  #464 (line in Coconut source)
            raise _coconut.NotImplementedError()  #464 (line in Coconut source)
else:  #464 (line in Coconut source)
    class _coconut_data_fields_UnionDecoder(_coconut.typing.NamedTuple("UnionDecoder", [("decoders", 'T.Mapping[str, Decoder[_coconut_typevar_A_16]]')]), _coconut.typing.Generic[_coconut_typevar_A_16]):  #464 (line in Coconut source)
        __slots__ = ()  #464 (line in Coconut source)
class UnionDecoder(_coconut_data_fields_UnionDecoder[_coconut_typevar_A_16], _coconut.typing.Generic[_coconut_typevar_A_16]):  #464 (line in Coconut source)
    """
    newtype UnionDecoder a
    -- a Monoid of alternatives, which union makes a Decoder from:

        union_(constructor("Left", strictText.__fmap__(Left)) <> constructor("Right", natural.__fmap__(Right)))
    """  #470 (line in Coconut source)
    __slots__ = ()  #464 (line in Coconut source)
    _coconut_is_data = True  #464 (line in Coconut source)
    __match_args__ = ('decoders',)  #464 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #464 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #464 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #464 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #464 (line in Coconut source)
    def __eq__(self, other):  #464 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #464 (line in Coconut source)
    def __hash__(self):  #464 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #464 (line in Coconut source)
    if not TYPE_CHECKING:  #464 (line in Coconut source)
        decoders: T.Mapping[str, Decoder[_coconut_typevar_A_16]]  #464 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #464 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #464 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #464 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #464 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #464 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (decoders,) = _coconut.data_field_getters(1)  #464 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #464 (line in Coconut source)

    @staticmethod  #471 (line in Coconut source)
    def __mempty__() -> UnionDecoder[T.Any]:  #472 (line in Coconut source)
        return UnionDecoder({})  #472 (line in Coconut source)


    def __mappend__(self, other: UnionDecoder[_coconut_typevar_B_5]) -> UnionDecoder[_coconut.typing.Union[_coconut_typevar_A_16, _coconut_typevar_B_5]]:  # type: ignore  #474 (line in Coconut source)
        return UnionDecoder({**other.decoders, **self.decoders})  # type: ignore  #474 (line in Coconut source)


    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_16], _coconut_typevar_B_6]) -> UnionDecoder[_coconut_typevar_B_6]:  #476 (line in Coconut source)
        return UnionDecoder({name: decoder.__fmap__(func) for name, decoder in self.decoders.items()})  #477 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('decoders',))  #477 (line in Coconut source)

_coconut_typevar_A_17 = _coconut.typing.TypeVar("_coconut_typevar_A_17", infer_variance=True)  #480 (line in Coconut source)

def constructor(name: str, decoder: Decoder[_coconut_typevar_A_17]) -> UnionDecoder[_coconut_typevar_A_17]:  #480 (line in Coconut source)
    """
    constructor :: Text -> Decoder a -> UnionDecoder a
    -- an alternative (which doesn't have a value if it's a unit)
    """  #484 (line in Coconut source)
    return UnionDecoder({name: decoder})  #485 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(constructor)  #480 (line in Coconut source)


_coconut_typevar_A_18 = _coconut.typing.TypeVar("_coconut_typevar_A_18", infer_variance=True)  #488 (line in Coconut source)

def union_(decoder: UnionDecoder[_coconut_typevar_A_18]) -> Decoder[_coconut_typevar_A_18]:  #488 (line in Coconut source)
    """
    union :: UnionDecoder a -> Decoder a
    """  #491 (line in Coconut source)
    empties = [name for name, inner in decoder.decoders.items() if inner.expected == Record({})]  #492 (line in Coconut source)
    whole = alternatives({name: None if name in empties else inner for name, inner in decoder.decoders.items()})  #493 (line in Coconut source)

    if TYPE_CHECKING:  #495 (line in Coconut source)
        @_coconut_tco  #495 (line in Coconut source)
        def extract(e: Expr) -> Extractor[_coconut_typevar_A_18]:  #495 (line in Coconut source)

            _coconut_case_fields_34 = _coconut_match_fields(None, Field, 'Field', 2)  # type: _coconut_matched_fields  #497 (line in Coconut source)
            _coconut_case_fields_35 = _coconut_match_fields(None, Union, 'Union', 1)  # type: _coconut_matched_fields  #497 (line in Coconut source)
            if _coconut.isinstance(e, Field) and _coconut.bool():  #497 (line in Coconut source)
                _coconut_case_item_18 = _coconut.fields_of(Field)(e)[0]  #497 (line in Coconut source)
                assert _coconut.isinstance(_coconut_case_item_18, Union)  #497 (line in Coconut source)
                name = _coconut.fields_of(Field)(e)[1]  #497 (line in Coconut source)
                if name in empties:  #497 (line in Coconut source)
                    return decoder.decoders[name].extract(RecordLit({}))  #497 (line in Coconut source)
            return whole.extract(e)  #498 (line in Coconut source)

    else:  #495 (line in Coconut source)
        @_coconut_tco  #495 (line in Coconut source)
        @_coconut_match_params('0 e', {"e": 'Expr', "return": 'Extractor[_coconut_typevar_A_18]'}, closure={"Expr": lambda: Expr, "Extractor": lambda: Extractor, "_coconut_typevar_A_18": lambda: _coconut_typevar_A_18})  #496 (line in Coconut source)
        def extract(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #495 (line in Coconut source)

            _coconut_match_check_6 = False  # type: _coconut.bool  #495 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #495 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #495 (line in Coconut source)
            if not _coconut_match_check_6:  #497 (line in Coconut source)
                if _coconut_match_args_len == 1:  #497 (line in Coconut source)
                    _coconut_match_temp_81 = _coconut_match_args[0]  #497 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_81, Field):  #497 (line in Coconut source)
                        _coconut_match_temp_82 = _coconut_match_fields(_coconut_match_temp_81, Field, 'Field', 2)  # type: _coconut_matched_fields  #497 (line in Coconut source)
                        if _coconut_match_temp_82 is not None:  #497 (line in Coconut source)
                            _coconut_match_temp_83 = _coconut_match_temp_82[0]  #497 (line in Coconut source)
                            _coconut_match_set_name_name = _coconut_match_temp_82[1]  #497 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_83, Union):  #497 (line in Coconut source)
                                _coconut_match_temp_84 = _coconut_match_fields(_coconut_match_temp_83, Union, 'Union', 1)  # type: _coconut_matched_fields  #497 (line in Coconut source)
                                if _coconut_match_temp_84 is not None:  #497 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #497 (line in Coconut source)
                                        _coconut_match_check_6 = True  #497 (line in Coconut source)
                if _coconut_match_check_6:  #497 (line in Coconut source)
                    name = _coconut_match_set_name_name  #497 (line in Coconut source)
                    if name in empties:  #497 (line in Coconut source)

                        return _coconut_tail_call_of(decoder.decoders[name].extract)(RecordLit({}))  #497 (line in Coconut source)
                    else:  #497 (line in Coconut source)
                        _coconut_match_check_6 = False  #497 (line in Coconut source)

            if not _coconut_match_check_6:  #498 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("e" in _coconut_match_kwargs)):  #498 (line in Coconut source)
                    _coconut_match_temp_85 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("e")  #498 (line in Coconut source)
                    _coconut_match_set_name_e = _coconut_match_temp_85  #498 (line in Coconut source)
                    if not _coconut_match_kwargs:  #498 (line in Coconut source)
                        _coconut_match_check_6 = True  #498 (line in Coconut source)
                if _coconut_match_check_6:  #498 (line in Coconut source)
                    e = _coconut_match_set_name_e  #498 (line in Coconut source)

                    return _coconut_tail_call_of(whole.extract)(e)  #498 (line in Coconut source)


            if _coconut_match_check_6 is False:  #495 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def extract:', _coconut_match_args, _coconut_match_kwargs)  #495 (line in Coconut source)




    return Decoder(extract, whole.expected)  #500 (line in Coconut source)


# Encoders:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(union_)  #488 (line in Coconut source)


def _encoder(embed: _coconut.typing.Callable[[T.Any], Expr], declared: Expr) -> Encoder[T.Any]:  #506 (line in Coconut source)
    return Encoder(embed, declared)  #506 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_encoder)  #506 (line in Coconut source)


@_coconut_tco  #509 (line in Coconut source)
def _written_time(t: TimeOfDay) -> Expr:  #509 (line in Coconut source)
    _coconut_where_digits_0 = f"{int(_Fraction(t.todSec) % 1 * 10**12):012}"  #510 (line in Coconut source)


    return _coconut_tail_call_of(TimeLiteral)(t.todHour, t.todMin, int(t.todSec // 1), _coconut_where_digits_0.rstrip("0"))  #509 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_written_time)  #509 (line in Coconut source)


def _encoded_list(inner: Encoder[T.Any]) -> Encoder[T.Any]:  #513 (line in Coconut source)
    declared = App(D.List, inner.declared)  #514 (line in Coconut source)
    return Encoder(lambda xs: (lambda found: ListLit(None if found else declared, found))(tuple(map(inner.embed, xs))), declared)  #515 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_encoded_list)  #513 (line in Coconut source)


def _encoded_maybe(inner: Encoder[T.Any]) -> Encoder[T.Any]:  #518 (line in Coconut source)
    return Encoder(  #518 (line in Coconut source)
        _coconut_partial(maybe, App(Builtin("None"), inner.declared), _coconut_base_compose(inner.embed, (Some, 0, False))), App(D.Optional, inner.declared))  #519 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_encoded_maybe)  #518 (line in Coconut source)


def _encoded_fields(encoders: T.Mapping[str, Encoder[T.Any]], split: _coconut.typing.Callable[[T.Any], _coconut.typing.Iterable[T.Any]]) -> Encoder[T.Any]:  #523 (line in Coconut source)
    """An encoder of a record, from an encoder for each field, and what gives all of the values."""  #524 (line in Coconut source)
    return Encoder(  #525 (line in Coconut source)
        lambda x: RecordLit({name: encoder.embed(y) for (name, encoder), y in zip(encoders.items(), split(x))}),  #526 (line in Coconut source)
        Record({name: encoder.declared for name, encoder in encoders.items()}))  #527 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_encoded_fields)  #523 (line in Coconut source)


def _encoded_alternatives(encoders: T.Mapping[str, _coconut.typing.Optional[Encoder[T.Any]]], split: _coconut.typing.Callable[[T.Any], (_coconut.typing.Tuple[str, T.Any])]) -> Encoder[T.Any]:  #531 (line in Coconut source)
    """An encoder of a union, from an encoder for each alternative, and what gives a value's name, and what's in it."""  #532 (line in Coconut source)
    declared = Union({name: encoder.declared if encoder is not None else None for name, encoder in encoders.items()})  #533 (line in Coconut source)

    @_coconut_tco  #535 (line in Coconut source)
    def embed(x: T.Any) -> Expr:  #535 (line in Coconut source)
        name, value = split(x)  #536 (line in Coconut source)
        encoder = encoders[name]  #537 (line in Coconut source)
        if encoder is None:  #538 (line in Coconut source)
            return _coconut_tail_call_of(Field)(declared, name)  #538 (line in Coconut source)
        return _coconut_tail_call_of(App)(Field(declared, name), encoder.embed(value))  #538 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(embed, None, lambda: {"T": lambda: T, "Expr": lambda: Expr})  #535 (line in Coconut source)


    return Encoder(embed, declared)  #540 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_encoded_alternatives)  #531 (line in Coconut source)


_coconut_typevar_A_19 = _coconut.typing.TypeVar("_coconut_typevar_A_19", infer_variance=True)  #543 (line in Coconut source)
if TYPE_CHECKING:  #543 (line in Coconut source)
    class _coconut_data_fields_RecordEncoder(_coconut.typing.Tuple['T.Mapping[str, Encoder[T.Any]]', '_coconut.typing.Callable[[_coconut_typevar_A_19], _coconut.typing.Sequence[T.Any]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_19]):  #543 (line in Coconut source)
        __match_args__ = ('encoders', 'split')  #543 (line in Coconut source)
        def __new__(cls, encoders: 'T.Mapping[str, Encoder[T.Any]]', split: '_coconut.typing.Callable[[_coconut_typevar_A_19], _coconut.typing.Sequence[T.Any]]'):  #543 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #543 (line in Coconut source)
        @_coconut.property  #543 (line in Coconut source)
        def encoders(self) -> 'T.Mapping[str, Encoder[T.Any]]':  #543 (line in Coconut source)
            raise _coconut.NotImplementedError()  #543 (line in Coconut source)
        @_coconut.property  #543 (line in Coconut source)
        def split(self) -> '_coconut.typing.Callable[[_coconut_typevar_A_19], _coconut.typing.Sequence[T.Any]]':  #543 (line in Coconut source)
            raise _coconut.NotImplementedError()  #543 (line in Coconut source)
else:  #543 (line in Coconut source)
    class _coconut_data_fields_RecordEncoder(_coconut.typing.NamedTuple("RecordEncoder", [("encoders", 'T.Mapping[str, Encoder[T.Any]]'), ("split", '_coconut.typing.Callable[[_coconut_typevar_A_19], _coconut.typing.Sequence[T.Any]]')]), _coconut.typing.Generic[_coconut_typevar_A_19]):  #543 (line in Coconut source)
        __slots__ = ()  #543 (line in Coconut source)
class RecordEncoder(_coconut_data_fields_RecordEncoder[_coconut_typevar_A_19], _coconut.typing.Generic[_coconut_typevar_A_19]):  #543 (line in Coconut source)
    """
    newtype RecordEncoder a
    -- a Divisible of fields, which recordEncoder makes an Encoder from:

        recordEncoder(encodeField(str, "host") >*< encodeField(int, "port"))     # an encoder of pairs
    """  #549 (line in Coconut source)
    __slots__ = ()  #543 (line in Coconut source)
    _coconut_is_data = True  #543 (line in Coconut source)
    __match_args__ = ('encoders', 'split')  #543 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #543 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #543 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #543 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #543 (line in Coconut source)
    def __eq__(self, other):  #543 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #543 (line in Coconut source)
    def __hash__(self):  #543 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #543 (line in Coconut source)
    if not TYPE_CHECKING:  #543 (line in Coconut source)
        encoders: T.Mapping[str, Encoder[T.Any]]  #543 (line in Coconut source)
        split: _coconut.typing.Callable[[_coconut_typevar_A_19], _coconut.typing.Sequence[T.Any]]  #543 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #543 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #543 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #543 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #543 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #543 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (encoders, split,) = _coconut.data_field_getters(2)  #543 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #543 (line in Coconut source)

    def __contramap__(self, func: _coconut.typing.Callable[[T.Any], T.Any]) -> RecordEncoder[T.Any]:  #550 (line in Coconut source)
        return RecordEncoder(  #550 (line in Coconut source)
            self.encoders, _coconut_base_compose(func, (self.split, 0, False)))  #551 (line in Coconut source)


    def __divide__(self, func: _coconut.typing.Callable[[T.Any], (_coconut.typing.Tuple[T.Any, T.Any])], other: RecordEncoder[T.Any]) -> RecordEncoder[T.Any]:  #554 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #555 (line in Coconut source)
        def _coconut_lambda_1(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #555 (line in Coconut source)
            _coconut_match_check_7 = False  #555 (line in Coconut source)
            if TYPE_CHECKING:  #555 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #555 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #555 (line in Coconut source)
                x = _coconut_sentinel  #555 (line in Coconut source)
                y = _coconut_sentinel  #555 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #555 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #555 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #555 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #555 (line in Coconut source)
            if _coconut_match_args_len == 1:  #555 (line in Coconut source)
                _coconut_match_temp_86 = _coconut_match_args[0]  #555 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_86, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_86, _coconut.list) or _coconut.isinstance(_coconut_match_temp_86, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_86) == 2):  #555 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_86[0]  #555 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_86[1]  #555 (line in Coconut source)
                    if not _coconut_match_kwargs:  #555 (line in Coconut source)
                        _coconut_match_check_7 = True  #555 (line in Coconut source)
            if _coconut_match_check_7:  #555 (line in Coconut source)
                x = _coconut_match_set_name_x  #555 (line in Coconut source)
                y = _coconut_match_set_name_y  #555 (line in Coconut source)
            if _coconut_match_check_7 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_86, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_86, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_86, _coconut.str_like_types)):  #555 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'func ..> (def ((x, y)) => [*self.split(x), *other.split(y)]),\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #555 (line in Coconut source)
            if _coconut_match_check_7 is False:  #555 (line in Coconut source)
                raise _coconut_FunctionMatchError('func ..> (def ((x, y)) => [*self.split(x), *other.split(y)]),', _coconut_match_args, _coconut_match_kwargs)  #555 (line in Coconut source)
            return [*self.split(x), *other.split(y)]  #557 (line in Coconut source)

        return RecordEncoder(  #555 (line in Coconut source)
            {**self.encoders, **other.encoders},  #556 (line in Coconut source)
            _coconut_base_compose(func, ((_coconut_lambda_1), 0, False)))  #557 (line in Coconut source)


    @staticmethod  #560 (line in Coconut source)
    def __conquer__() -> RecordEncoder[T.Any]:  #561 (line in Coconut source)
        return RecordEncoder({}, const([]))  #561 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('encoders', 'split'))  #561 (line in Coconut source)

_coconut_typevar_A_20 = _coconut.typing.TypeVar("_coconut_typevar_A_20", infer_variance=True)  #564 (line in Coconut source)

@_coconut_tco  #564 (line in Coconut source)
def encodeField(tp: TypeForm[_coconut_typevar_A_20], name: str) -> RecordEncoder[_coconut_typevar_A_20]:  #564 (line in Coconut source)
    """
    encodeField :: ToDhall a => Text -> RecordEncoder a
    """  #567 (line in Coconut source)
    return _coconut_tail_call_of(encodeFieldWith)(name, inject(tp))  #568 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodeField)  #564 (line in Coconut source)


_coconut_typevar_A_21 = _coconut.typing.TypeVar("_coconut_typevar_A_21", infer_variance=True)  #571 (line in Coconut source)

def encodeFieldWith(name: str, encoder: Encoder[_coconut_typevar_A_21]) -> RecordEncoder[_coconut_typevar_A_21]:  #571 (line in Coconut source)
    """
    encodeFieldWith :: Text -> Encoder a -> RecordEncoder a
    """  #574 (line in Coconut source)
    return RecordEncoder({name: encoder}, lambda x: [x,])  #575 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodeFieldWith)  #571 (line in Coconut source)


_coconut_typevar_A_22 = _coconut.typing.TypeVar("_coconut_typevar_A_22", infer_variance=True)  #578 (line in Coconut source)

@_coconut_tco  #578 (line in Coconut source)
def recordEncoder(encoder: RecordEncoder[_coconut_typevar_A_22]) -> Encoder[_coconut_typevar_A_22]:  #578 (line in Coconut source)
    """
    recordEncoder :: RecordEncoder a -> Encoder a
    """  #581 (line in Coconut source)
    return _coconut_tail_call_of(_encoded_fields)(encoder.encoders, encoder.split)  #582 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(recordEncoder)  #578 (line in Coconut source)


@_coconut_tco  #585 (line in Coconut source)
def _coconut_op_U3e_U2a_U3c(x: RecordEncoder[T.Any], y: RecordEncoder[T.Any]) -> RecordEncoder[T.Any]:  #585 (line in Coconut source)
    """
    (>*<) :: Divisible f => f a -> f b -> f (a, b)
    """  #588 (line in Coconut source)
    return _coconut_tail_call_of(divided)(x, y)  #589 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3e_U2a_U3c)  #585 (line in Coconut source)


_coconut_typevar_A_23 = _coconut.typing.TypeVar("_coconut_typevar_A_23", infer_variance=True)  #592 (line in Coconut source)
if TYPE_CHECKING:  #592 (line in Coconut source)
    class _coconut_data_fields_UnionEncoder(_coconut.typing.Tuple['T.Mapping[str, _coconut.typing.Optional[Encoder[T.Any]]]', '_coconut.typing.Callable[[_coconut_typevar_A_23], (_coconut.typing.Tuple[str, T.Any])]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_23]):  #592 (line in Coconut source)
        __match_args__ = ('encoders', 'split')  #592 (line in Coconut source)
        def __new__(cls, encoders: 'T.Mapping[str, _coconut.typing.Optional[Encoder[T.Any]]]', split: '_coconut.typing.Callable[[_coconut_typevar_A_23], (_coconut.typing.Tuple[str, T.Any])]'):  #592 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #592 (line in Coconut source)
        @_coconut.property  #592 (line in Coconut source)
        def encoders(self) -> 'T.Mapping[str, _coconut.typing.Optional[Encoder[T.Any]]]':  #592 (line in Coconut source)
            raise _coconut.NotImplementedError()  #592 (line in Coconut source)
        @_coconut.property  #592 (line in Coconut source)
        def split(self) -> '_coconut.typing.Callable[[_coconut_typevar_A_23], (_coconut.typing.Tuple[str, T.Any])]':  #592 (line in Coconut source)
            raise _coconut.NotImplementedError()  #592 (line in Coconut source)
else:  #592 (line in Coconut source)
    class _coconut_data_fields_UnionEncoder(_coconut.typing.NamedTuple("UnionEncoder", [("encoders", 'T.Mapping[str, _coconut.typing.Optional[Encoder[T.Any]]]'), ("split", '_coconut.typing.Callable[[_coconut_typevar_A_23], (_coconut.typing.Tuple[str, T.Any])]')]), _coconut.typing.Generic[_coconut_typevar_A_23]):  #592 (line in Coconut source)
        __slots__ = ()  #592 (line in Coconut source)
class UnionEncoder(_coconut_data_fields_UnionEncoder[_coconut_typevar_A_23], _coconut.typing.Generic[_coconut_typevar_A_23]):  #592 (line in Coconut source)
    """
    newtype UnionEncoder a
    -- alternatives, which >|< joins, and unionEncoder makes an Encoder from:

        unionEncoder(encodeConstructor(str, "Name") >|< encodeConstructor(int, "Number"))    # an encoder of Eithers
    """  #598 (line in Coconut source)
    __slots__ = ()  #592 (line in Coconut source)
    _coconut_is_data = True  #592 (line in Coconut source)
    __match_args__ = ('encoders', 'split')  #592 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #592 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #592 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #592 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #592 (line in Coconut source)
    def __eq__(self, other):  #592 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #592 (line in Coconut source)
    def __hash__(self):  #592 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #592 (line in Coconut source)
    if not TYPE_CHECKING:  #592 (line in Coconut source)
        encoders: T.Mapping[str, _coconut.typing.Optional[Encoder[T.Any]]]  #592 (line in Coconut source)
        split: _coconut.typing.Callable[[_coconut_typevar_A_23], (_coconut.typing.Tuple[str, T.Any])]  #592 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #592 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #592 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #592 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #592 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #592 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (encoders, split,) = _coconut.data_field_getters(2)  #592 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #592 (line in Coconut source)

    def __contramap__(self, func: _coconut.typing.Callable[[T.Any], T.Any]) -> UnionEncoder[T.Any]:  #599 (line in Coconut source)
        return UnionEncoder(  #599 (line in Coconut source)
            self.encoders, _coconut_base_compose(func, (self.split, 0, False)))  #600 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('encoders', 'split'))  #599 (line in Coconut source)

_coconut_typevar_A_24 = _coconut.typing.TypeVar("_coconut_typevar_A_24", infer_variance=True)  #604 (line in Coconut source)

@_coconut_tco  #604 (line in Coconut source)
def encodeConstructor(tp: TypeForm[_coconut_typevar_A_24], name: str) -> UnionEncoder[_coconut_typevar_A_24]:  #604 (line in Coconut source)
    """
    encodeConstructor :: ToDhall a => Text -> UnionEncoder a
    """  #607 (line in Coconut source)
    return _coconut_tail_call_of(encodeConstructorWith)(name, inject(tp))  #608 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodeConstructor)  #604 (line in Coconut source)


_coconut_typevar_A_25 = _coconut.typing.TypeVar("_coconut_typevar_A_25", infer_variance=True)  #611 (line in Coconut source)

def encodeConstructorWith(name: str, encoder: Encoder[_coconut_typevar_A_25]) -> UnionEncoder[_coconut_typevar_A_25]:  #611 (line in Coconut source)
    """
    encodeConstructorWith :: Text -> Encoder a -> UnionEncoder a
    -- an alternative (which doesn't have a value if it's a unit)
    """  #615 (line in Coconut source)
    return UnionEncoder({name: None if encoder.declared == Record({}) else encoder}, lambda x: (name, x))  #616 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodeConstructorWith)  #611 (line in Coconut source)


def _coconut_op_U3e_U7c_U3c(x: UnionEncoder[T.Any], y: UnionEncoder[T.Any]) -> UnionEncoder[Either[T.Any, T.Any]]:  #619 (line in Coconut source)
    """
    (>|<) :: UnionEncoder a -> UnionEncoder b -> UnionEncoder (Either a b)
    """  #622 (line in Coconut source)
    return UnionEncoder({**x.encoders, **y.encoders}, _coconut_partial(either, x.split, y.split))  #623 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3e_U7c_U3c)  #619 (line in Coconut source)


_coconut_typevar_A_26 = _coconut.typing.TypeVar("_coconut_typevar_A_26", infer_variance=True)  #626 (line in Coconut source)

@_coconut_tco  #626 (line in Coconut source)
def unionEncoder(encoder: UnionEncoder[_coconut_typevar_A_26]) -> Encoder[_coconut_typevar_A_26]:  #626 (line in Coconut source)
    """
    unionEncoder :: UnionEncoder a -> Encoder a
    """  #629 (line in Coconut source)
    return _coconut_tail_call_of(_encoded_alternatives)(encoder.encoders, encoder.split)  #630 (line in Coconut source)


# By type:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unionEncoder)  #626 (line in Coconut source)


class _coconut_union_SingletonConstructors(_coconut.union_base):  #636 (line in Coconut source)
    """
    data SingletonConstructors = Bare | Wrapped
    -- whether a union's constructor with one field has its value by itself, or
    --  in a record (Haskell's Smart, which wraps it only if the field has a
    --  name, is Wrapped here, since every field does)
    """  #642 (line in Coconut source)
    __slots__ = ()  #636 (line in Coconut source)
    if TYPE_CHECKING:  #636 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Bare], _coconut.typing.Type[Wrapped]], ...]]'  #636 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_SingletonConstructors]]'  #636 (line in Coconut source)
    else:  #636 (line in Coconut source)
        _coconut_union_variants = ('Bare', 'Wrapped')  #636 (line in Coconut source)
_coconut.class_named(_coconut_py_str('SingletonConstructors'))(_coconut_union_SingletonConstructors)  #636 (line in Coconut source)
class Bare(_coconut_union_SingletonConstructors, _coconut.collections.namedtuple("Bare", ()), _coconut.union_variant):  #643 (line in Coconut source)
    __slots__ = ()  #643 (line in Coconut source)
    _coconut_is_data = True  #643 (line in Coconut source)
    __match_args__ = ()  #643 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #643 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #643 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #643 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #643 (line in Coconut source)
    def __eq__(self, other):  #643 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #643 (line in Coconut source)
    def __hash__(self):  #643 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #643 (line in Coconut source)
    if not TYPE_CHECKING:  #643 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #643 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #643 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #643 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #643 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #643 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #643 (line in Coconut source)

class Wrapped(_coconut_union_SingletonConstructors, _coconut.collections.namedtuple("Wrapped", ()), _coconut.union_variant):  #644 (line in Coconut source)
    __slots__ = ()  #644 (line in Coconut source)
    _coconut_is_data = True  #644 (line in Coconut source)
    __match_args__ = ()  #644 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #644 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #644 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #644 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #644 (line in Coconut source)
    def __eq__(self, other):  #644 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #644 (line in Coconut source)
    def __hash__(self):  #644 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #644 (line in Coconut source)
    if not TYPE_CHECKING:  #644 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #644 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #644 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #644 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #644 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #644 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #644 (line in Coconut source)



if TYPE_CHECKING:  #636 (line in Coconut source)
    SingletonConstructors = Bare | Wrapped  #636 (line in Coconut source)
else:  #636 (line in Coconut source)
    _coconut_union_SingletonConstructors.__union_variants__ = (Bare, Wrapped)  #636 (line in Coconut source)
    _coconut_union_SingletonConstructors.__union__ = _coconut_union_SingletonConstructors  #636 (line in Coconut source)
    SingletonConstructors = _coconut_union_SingletonConstructors  #636 (line in Coconut source)

class InterpretOptions(_coconut.typing.NamedTuple("InterpretOptions", [("fieldModifier", '_coconut.typing.Callable[[str], str]'), ("constructorModifier", '_coconut.typing.Callable[[str], str]'), ("singletonConstructors", 'SingletonConstructors')])):  #647 (line in Coconut source)
    """
    data InterpretOptions = InterpretOptions
        { fieldModifier :: Text -> Text, constructorModifier :: Text -> Text, singletonConstructors :: SingletonConstructors }
    -- the names in Dhall for the names of a type's fields and constructors
    """  #656 (line in Coconut source)


#: defaultInterpretOptions :: InterpretOptions
    __slots__ = ()  #647 (line in Coconut source)
    _coconut_is_data = True  #647 (line in Coconut source)
    __match_args__ = ('fieldModifier', 'constructorModifier', 'singletonConstructors')  #647 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #647 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #647 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #647 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #647 (line in Coconut source)
    def __eq__(self, other):  #647 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #647 (line in Coconut source)
    def __hash__(self):  #647 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #647 (line in Coconut source)
    if not TYPE_CHECKING:  #647 (line in Coconut source)
        fieldModifier: _coconut.typing.Callable[[str], str]  #647 (line in Coconut source)
        constructorModifier: _coconut.typing.Callable[[str], str]  #647 (line in Coconut source)
        singletonConstructors: SingletonConstructors  #647 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #647 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #647 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #647 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #647 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #647 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (fieldModifier, constructorModifier, singletonConstructors,) = _coconut.data_field_getters(3)  #647 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #647 (line in Coconut source)
    def __new__(cls,  #647 (line in Coconut source)
        fieldModifier: _coconut.typing.Callable[[str], str]=ident,  #648 (line in Coconut source)
        constructorModifier: _coconut.typing.Callable[[str], str]=ident,  #649 (line in Coconut source)
        singletonConstructors: SingletonConstructors=Wrapped()):  #650 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (fieldModifier, constructorModifier, singletonConstructors))  #647 (line in Coconut source)
    if not TYPE_CHECKING:  #647 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2]}  #647 (line in Coconut source)
        _field_defaults = {"fieldModifier": __new__.__defaults__[0], "constructorModifier": __new__.__defaults__[1], "singletonConstructors": __new__.__defaults__[2]}  #647 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('fieldModifier', 'constructorModifier', 'singletonConstructors'))  #647 (line in Coconut source)

defaultInterpretOptions = InterpretOptions()  #660 (line in Coconut source)

if TYPE_CHECKING:  # to and from the same type  #662 (line in Coconut source)
    _Both = _coconut.TypeAliasType("_Both", '(_coconut.typing.Tuple[Decoder[T.Any], Encoder[T.Any]])')  # type: _coconut.typing.TypeAlias  # to and from the same type  #662 (line in Coconut source)
else:  # to and from the same type  #662 (line in Coconut source)
    _Both = _coconut_type_alias('_Both', '(_coconut.typing.Tuple[Decoder[T.Any], Encoder[T.Any]])', _coconut.globals())  # to and from the same type  #662 (line in Coconut source)

if TYPE_CHECKING:  # the types that this one is inside of, with their variables' names  #663 (line in Coconut source)
    _Above = _coconut.TypeAliasType("_Above", 'T.Mapping[T.Any, (_coconut.typing.Tuple[str, _coconut.typing.Callable[[], _Both]])]')  # type: _coconut.typing.TypeAlias  # the types that this one is inside of, with their variables' names  #663 (line in Coconut source)
else:  # the types that this one is inside of, with their variables' names  #663 (line in Coconut source)
    _Above = _coconut_type_alias('_Above', 'T.Mapping[T.Any, (_coconut.typing.Tuple[str, _coconut.typing.Callable[[], _Both]])]', _coconut.globals())  # the types that this one is inside of, with their variables' names  #663 (line in Coconut source)



_coconut_typevar_A_27 = _coconut.typing.TypeVar("_coconut_typevar_A_27", infer_variance=True)  #666 (line in Coconut source)

def auto(tp: TypeForm[_coconut_typevar_A_27]) -> Decoder[_coconut_typevar_A_27]:  #666 (line in Coconut source)
    """
    auto :: FromDhall a => Decoder a
    """  #669 (line in Coconut source)
    return _both({}, tp)[0]  #670 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(auto)  #666 (line in Coconut source)


_coconut_typevar_A_28 = _coconut.typing.TypeVar("_coconut_typevar_A_28", infer_variance=True)  #673 (line in Coconut source)

def inject(tp: TypeForm[_coconut_typevar_A_28]) -> Encoder[_coconut_typevar_A_28]:  #673 (line in Coconut source)
    """
    inject :: ToDhall a => Encoder a
    """  #676 (line in Coconut source)
    return _both({}, tp)[1]  #677 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(inject)  #673 (line in Coconut source)


_coconut_typevar_A_29 = _coconut.typing.TypeVar("_coconut_typevar_A_29", infer_variance=True)  #680 (line in Coconut source)

@_coconut_tco  #680 (line in Coconut source)
def genericAuto(tp: TypeForm[_coconut_typevar_A_29]) -> Decoder[_coconut_typevar_A_29]:  #680 (line in Coconut source)
    """
    genericAuto :: (Generic a, GenericFromDhall a (Rep a)) => Decoder a
    -- from a type's fields, even if it defines __fromDhall__
    """  #684 (line in Coconut source)
    return _coconut_tail_call_of(genericAutoWith)(defaultInterpretOptions, tp)  #685 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(genericAuto)  #680 (line in Coconut source)


_coconut_typevar_A_30 = _coconut.typing.TypeVar("_coconut_typevar_A_30", infer_variance=True)  #688 (line in Coconut source)

def genericAutoWith(options: InterpretOptions, tp: TypeForm[_coconut_typevar_A_30]) -> Decoder[_coconut_typevar_A_30]:  #688 (line in Coconut source)
    """
    genericAutoWith :: (Generic a, GenericFromDhall a (Rep a)) => InterpretOptions -> Decoder a
    """  #691 (line in Coconut source)
    return _knotted(options, {}, *type_parts(tp))[0]  #692 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(genericAutoWith)  #688 (line in Coconut source)


_coconut_typevar_A_31 = _coconut.typing.TypeVar("_coconut_typevar_A_31", infer_variance=True)  #695 (line in Coconut source)

@_coconut_tco  #695 (line in Coconut source)
def genericToDhall(tp: TypeForm[_coconut_typevar_A_31]) -> Encoder[_coconut_typevar_A_31]:  #695 (line in Coconut source)
    """
    genericToDhall :: (Generic a, GenericToDhall (Rep a)) => Encoder a
    """  #698 (line in Coconut source)
    return _coconut_tail_call_of(genericToDhallWith)(defaultInterpretOptions, tp)  #699 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(genericToDhall)  #695 (line in Coconut source)


_coconut_typevar_A_32 = _coconut.typing.TypeVar("_coconut_typevar_A_32", infer_variance=True)  #702 (line in Coconut source)

def genericToDhallWith(options: InterpretOptions, tp: TypeForm[_coconut_typevar_A_32]) -> Encoder[_coconut_typevar_A_32]:  #702 (line in Coconut source)
    """
    genericToDhallWith :: (Generic a, GenericToDhall (Rep a)) => InterpretOptions -> Encoder a
    """  #705 (line in Coconut source)
    return _knotted(options, {}, *type_parts(tp))[1]  #706 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(genericToDhallWith)  #702 (line in Coconut source)


@_coconut_tco  #709 (line in Coconut source)
def _both(above: _Above, tp: T.Any) -> _Both:  #709 (line in Coconut source)
    return _coconut_tail_call_of(_by_type)(above, *type_parts(tp))  #709 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_both)  #709 (line in Coconut source)


_simple: T.Dict[T.Any, _Both] = {  #712 (line in Coconut source)
    bool: (bool_, _encoder(BoolLit, D.Bool)),  #713 (line in Coconut source)
    Natural: (natural, _encoder(_coconut_base_compose(int, (NaturalLit, 0, False)), D.Natural)),  #714 (line in Coconut source)
    int: (int_, _encoder(IntegerLit, D.Integer)),  #715 (line in Coconut source)
    float: (double, _encoder(_coconut_base_compose(float, (DoubleLit, 0, False)), D.Double)),  #716 (line in Coconut source)
    Scientific: (scientific, _encoder(_coconut_base_compose(float, (DoubleLit, 0, False)), D.Double)),  #717 (line in Coconut source)
    str: (strictText, _encoder(_coconut_partial(TextLit, ()), D.Text)),  #718 (line in Coconut source)
    bytes: (strictBytes, _encoder(BytesLit, D.Bytes)),  #719 (line in Coconut source)
    Day: (day, _encoder(_coconut_base_compose(toGregorian, (DateLiteral, 1, False)), D.Date)),  #720 (line in Coconut source)
    TimeOfDay: (timeOfDay, _encoder(_written_time, D.Time)),  #721 (line in Coconut source)
    TimeZone: (timeZone, _encoder(_coconut_base_compose(((lambda _coconut_obj: _coconut_obj.timeZoneMinutes) if TYPE_CHECKING else _coconut.operator.attrgetter("timeZoneMinutes")), (TimeZoneLiteral, 0, False)), D.TimeZone))}  #722 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #712 (line in Coconut source)

_local_encoder = _encoded_fields({"date": _simple[Day][1], "time": _simple[TimeOfDay][1]}, ident)  #725 (line in Coconut source)
_zoned_encoder = _encoded_fields(  #726 (line in Coconut source)
    {"date": _simple[Day][1], "time": _simple[TimeOfDay][1], "timeZone": _simple[TimeZone][1]},  #727 (line in Coconut source)
    lambda t: [*t.zonedTimeToLocalTime, t.zonedTimeZone])  #728 (line in Coconut source)

_times: T.Dict[T.Any, _Both] = {  #731 (line in Coconut source)
    LocalTime: (localTime, _local_encoder),  #732 (line in Coconut source)
    ZonedTime: (zonedTime, _zoned_encoder),  #733 (line in Coconut source)
    UTCTime: (utcTime, _zoned_encoder.__contramap__(_coconut_partial(utcToZonedTime, utc)))}  #734 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #731 (line in Coconut source)

@_coconut_tco  #737 (line in Coconut source)
def _coconut_where__to_python_time_0(t: TimeOfDay) -> _datetime.time:  #746 (line in Coconut source)
    return _coconut_tail_call_of(_datetime.time)(t.todHour, t.todMin, int(t.todSec // 1), int(t.todSec % 1 * 10**6))  #747 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where__to_python_time_0)  #746 (line in Coconut source)


@_coconut_tco  #749 (line in Coconut source)
def _coconut_where__from_python_time_0(t: _datetime.time) -> TimeOfDay:  #749 (line in Coconut source)
    return _coconut_tail_call_of(TimeOfDay)(t.hour, t.minute, _seconds(t.second, f"{t.microsecond:06}"))  #750 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where__from_python_time_0)  #749 (line in Coconut source)


_python_types: T.Dict[T.Any, (_coconut.typing.Tuple[T.Any, _coconut.typing.Callable[[T.Any], T.Any], _coconut.typing.Callable[[T.Any], T.Any]])] = {  #737 (line in Coconut source)
    _datetime.date: (Day, _coconut_base_compose(toGregorian, (_datetime.date, 1, False)), lambda d: fromGregorian(d.year, d.month, d.day)),  #738 (line in Coconut source)
    _datetime.time: (TimeOfDay, _coconut_where__to_python_time_0, _coconut_where__from_python_time_0),  #739 (line in Coconut source)
    _datetime.timezone: (  #740 (line in Coconut source)
        TimeZone,  #741 (line in Coconut source)
        lambda zone: _datetime.timezone(_datetime.timedelta(minutes=zone.timeZoneMinutes)),  #742 (line in Coconut source)
        lambda zone: TimeZone(zone.utcoffset(None) // _datetime.timedelta(minutes=1)))}  #743 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #737 (line in Coconut source)

def _python_datetime() -> _Both:  #753 (line in Coconut source)
    """A datetime, which has a time zone if the record does."""  #754 (line in Coconut source)
    (date, date_), (time, time_), (zone, zone_) = [  #755 (line in Coconut source)
        _both({}, tp) for tp in (_datetime.date, _datetime.time, _datetime.timezone)]  #756 (line in Coconut source)
    local = fields({"date": date, "time": time}, lambda xs: _datetime.datetime.combine(*xs))  #758 (line in Coconut source)
    zoned = fields({"date": date, "time": time, "timeZone": zone}, lambda xs: _datetime.datetime.combine(*xs))  #759 (line in Coconut source)
    local_ = _encoded_fields({"date": date_, "time": time_}, lambda t: [t.date(), t.time()])  #760 (line in Coconut source)
    zoned_ = _encoded_fields({"date": date_, "time": time_, "timeZone": zone_}, lambda t: [t.date(), t.time(), t.tzinfo])  #761 (line in Coconut source)
    return (  #762 (line in Coconut source)
        Decoder(  #763 (line in Coconut source)
            lambda e: (zoned if (isinstance)(e, RecordLit) and "timeZone" in e.fields else local).extract(e),  #764 (line in Coconut source)
            Op("?", local.expected, zoned.expected)),  #765 (line in Coconut source)
        Encoder(lambda t: (local_ if t.tzinfo is None else zoned_).embed(t), local_.declared))  #767 (line in Coconut source)


#: Collections, with the function that makes one from a decoder of what's in it.
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_python_datetime)  #753 (line in Coconut source)


_collections: T.Dict[T.Any, _coconut.typing.Callable[[Decoder[T.Any]], Decoder[T.Any]]] = {  #772 (line in Coconut source)
    list: list_,  #773 (line in Coconut source)
    T.Sequence: list_,  #774 (line in Coconut source)
    T.Iterable: list_,  #775 (line in Coconut source)
    Seq: sequence,  #776 (line in Coconut source)
    NonEmpty: nonEmpty,  #777 (line in Coconut source)
    set: _coconut_base_compose(list_, (_coconut.operator.methodcaller("__fmap__", set), 0, False)),  #778 (line in Coconut source)
    frozenset: setIgnoringDuplicates,  #779 (line in Coconut source)
    T.AbstractSet: setIgnoringDuplicates}  #780 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #772 (line in Coconut source)
_abstract = {(tp if (__coconut_none_coalesce_0__ := T.get_origin(tp)) is None else __coconut_none_coalesce_0__): con for tp, con in _collections.items()}  #782 (line in Coconut source)


def _key(origin: T.Any, args: T.Tuple[T.Any, ...]) -> T.Any:  #785 (line in Coconut source)
    """What a type is known by (a function's arguments are in a list, which doesn't have a hash)."""  #786 (line in Coconut source)
    return (origin, tuple((tuple(arg) if (isinstance)(arg, list) else arg for arg in args)))  #787 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_key)  #785 (line in Coconut source)


if TYPE_CHECKING:  #790 (line in Coconut source)
    @_coconut_tco  #790 (line in Coconut source)
    def _by_type(above: _Above, origin: T.Any, args: T.Tuple[T.Any, ...]) -> _Both:  #790 (line in Coconut source)

        _coconut_case_origin_0 = origin  #792 (line in Coconut source)
        if _key(_coconut_case_origin_0, args) in above:  #792 (line in Coconut source)
            return _inside(*above[_key(_coconut_case_origin_0, args)])  #792 (line in Coconut source)
        _coconut_case_origin_1 = origin  #793 (line in Coconut source)
        if _coconut_case_origin_1 in _simple:  #793 (line in Coconut source)
            return _simple[_coconut_case_origin_1]  #793 (line in Coconut source)
        _coconut_case_origin_2 = origin  #794 (line in Coconut source)
        if _coconut_case_origin_2 in _times:  #794 (line in Coconut source)
            return _times[_coconut_case_origin_2]  #794 (line in Coconut source)
        _coconut_case_origin_3 = origin  #795 (line in Coconut source)
        if _coconut_case_origin_3 in _python_types:  #795 (line in Coconut source)
            _coconut_where_tp_0, _coconut_where_from__0, _coconut_where_to_0 = _python_types[_coconut_case_origin_3]  #797 (line in Coconut source)
            _coconut_where_decoder_0, _coconut_where_encoder_0 = _both({}, _coconut_where_tp_0)  #798 (line in Coconut source)
            return (_coconut_where_decoder_0.__fmap__(_coconut_where_from__0), _coconut_where_encoder_0.__contramap__(_coconut_where_to_0))  #796 (line in Coconut source)

        if _coconut.bool():  #799 (line in Coconut source)
            return _python_datetime()  #799 (line in Coconut source)
        if _coconut.bool():  #800 (line in Coconut source)
            return (dynamic, _unwritable(T.Any))  #800 (line in Coconut source)
        _coconut_case_origin_4 = origin  #801 (line in Coconut source)
        if (defines)(_coconut_case_origin_4, "__fromDhall__") or (defines)(_coconut_case_origin_4, "__toDhall__"):  #801 (line in Coconut source)
            return _defined(above, _coconut_case_origin_4, args)  #802 (line in Coconut source)
        _coconut_case_origin_5 = _coconut_sentinel  #803 (line in Coconut source)
        if (isinstance)(_coconut_case_origin_5, type) and (issubclass)(_coconut_case_origin_5, FixedInt):  #803 (line in Coconut source)
            return (bounded(_coconut_case_origin_5),  #804 (line in Coconut source)
                _encoder(_coconut_base_compose(int, ((IntegerLit if _coconut_case_origin_5._signed else NaturalLit), 0, False)), D.Integer if _coconut_case_origin_5._signed else D.Natural))  #805 (line in Coconut source)
        _coconut_case_origin_6 = _coconut_sentinel  #807 (line in Coconut source)
        if _coconut_case_origin_6 in (Maybe, Just, Nothing):  #807 (line in Coconut source)
            _coconut_where_decoder_1, _coconut_where_encoder_1 = _both(above, args[0] if args else T.Any)  #809 (line in Coconut source)
            return (maybe_(_coconut_where_decoder_1), _encoded_maybe(_coconut_where_encoder_1))  #808 (line in Coconut source)

        _coconut_case_item_19 = origin  #810 (line in Coconut source)
        if _coconut.bool():  #810 (line in Coconut source)
            if type(None) in args:  #810 (line in Coconut source)
                _coconut_where_decoder_2, _coconut_where_encoder_2 = _both(above, T.Union[tuple((arg for arg in args if arg is not type(None)))])  #812 (line in Coconut source)
                return (maybe_(_coconut_where_decoder_2).__fmap__(_coconut_partial(maybe, None, ident)), _encoded_maybe(_coconut_where_encoder_2).__contramap__(lambda x: nothing if x is None else Just(x)))  #811 (line in Coconut source)

        _coconut_case_origin_7 = _coconut_case_args_0 = _coconut_sentinel  #813 (line in Coconut source)
        if _coconut_case_origin_7 in _abstract:  #813 (line in Coconut source)
            _coconut_where_decoder_3, _coconut_where_encoder_3 = _both(above, _coconut_case_args_0[0] if _coconut_case_args_0 else T.Any)  #815 (line in Coconut source)
            return (_abstract[_coconut_case_origin_7](_coconut_where_decoder_3), _encoded_list(_coconut_where_encoder_3))  #814 (line in Coconut source)

        _coconut_case_item_20 = origin  #816 (line in Coconut source)
        _coconut_case_item_21 = args  #816 (line in Coconut source)
        if _coconut.bool():  #816 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_21, _coconut.abc.Sequence)  #816 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_21) == 2  #816 (line in Coconut source)
            _coconut_case_item_22 = _coconut_case_item_21[1]  # pyright: ignore[reportGeneralTypeIssues]  #816 (line in Coconut source)
            tp = _coconut_case_item_21[0]  # pyright: ignore[reportGeneralTypeIssues]  #816 (line in Coconut source)
            _coconut_where_decoder_4, _coconut_where_encoder_4 = _both(above, tp)  #817 (line in Coconut source)
            return (list_(_coconut_where_decoder_4).__fmap__(tuple), _encoded_list(_coconut_where_encoder_4))  #816 (line in Coconut source)

        _coconut_case_item_23 = origin  #818 (line in Coconut source)
        if _coconut.bool():  #818 (line in Coconut source)
            return _record_of(above, {f"_{i}": arg for i, arg in enumerate(args, 1)}, tuple)  #818 (line in Coconut source)
        _coconut_case_origin_8 = _coconut_case_args_1 = _coconut_sentinel  #819 (line in Coconut source)
        if (isinstance)(_coconut_case_origin_8, type) and (issubclass)(_coconut_case_origin_8, T.Mapping):  #819 (line in Coconut source)
            (_coconut_where_key_0, _coconut_where_key__0), (_coconut_where_value_0, _coconut_where_value__0) = [_both(above, arg) for arg in _coconut_case_args_1 or (str, T.Any)]  #824 (line in Coconut source)
            return (  #820 (line in Coconut source)
                map_(_coconut_where_key_0, _coconut_where_value_0).__fmap__(ident if _coconut_case_origin_8 is _abc.Mapping else _coconut_case_origin_8),  #821 (line in Coconut source)
                _encoded_list(_encoded_fields({"mapKey": _coconut_where_key__0, "mapValue": _coconut_where_value__0}, ident)).__contramap__(((lambda _coconut_obj: _coconut_obj.items()) if TYPE_CHECKING else _coconut.operator.methodcaller("items"))))  #822 (line in Coconut source)

        if _coconut.bool():  #825 (line in Coconut source)
            return _function(above, args)  #825 (line in Coconut source)
        _coconut_case_item_24 = origin  #826 (line in Coconut source)
        if _coconut.bool():  #826 (line in Coconut source)
            return _generic(InterpretOptions(singletonConstructors=Bare()), above, Either, args)  #826 (line in Coconut source)
        _coconut_case_origin_9 = _coconut_case_args_2 = _coconut_sentinel  #827 (line in Coconut source)
        if (isinstance)(_coconut_case_origin_9, type) and (issubclass)(_coconut_case_origin_9, Wrapper):  #827 (line in Coconut source)
            _coconut_where_decoder_5, _coconut_where_encoder_5 = _both(above, next(iter(field_types(_coconut_case_origin_9, _coconut_case_args_2).values())))  #829 (line in Coconut source)
            return (_coconut_where_decoder_5.__fmap__(_coconut_case_origin_9), _coconut_where_encoder_5.__contramap__(((lambda _coconut_obj: _coconut_obj.unwrap()) if TYPE_CHECKING else _coconut.operator.methodcaller("unwrap"))))  #828 (line in Coconut source)

        _coconut_case_origin_10 = _coconut_sentinel  #830 (line in Coconut source)
        if (isinstance)(_coconut_case_origin_10, type) and (issubclass)(_coconut_case_origin_10, _enum.Enum):  #830 (line in Coconut source)
            return (alternatives(dict.fromkeys(_coconut_case_origin_10.__members__)).__fmap__(lambda name: _coconut_case_origin_10[name]),  #831 (line in Coconut source)
                _encoded_alternatives(dict.fromkeys(_coconut_case_origin_10.__members__), lambda x: (x.name, None)))  #832 (line in Coconut source)
        _coconut_case_origin_11 = _coconut_case_args_3 = _coconut_sentinel  #834 (line in Coconut source)
        return _knotted(defaultInterpretOptions, above, _coconut_case_origin_11, _coconut_case_args_3)  #834 (line in Coconut source)


else:  #790 (line in Coconut source)
    @_coconut_tco  #790 (line in Coconut source)
    @_coconut_match_params('0 above, origin, args', {"above": '_Above', "origin": 'T.Any', "args": 'T.Tuple[T.Any, ...]', "return": '_Both'})  #791 (line in Coconut source)
    def _by_type(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #790 (line in Coconut source)

        _coconut_match_check_8 = False  # type: _coconut.bool  #790 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #790 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #790 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #790 (line in Coconut source)
        if not _coconut_match_check_8:  #792 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #792 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("above" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("args" in _coconut_match_kwargs)):  #792 (line in Coconut source)
                _coconut_match_temp_87 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("above")  #792 (line in Coconut source)
                _coconut_match_temp_88 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("origin")  #792 (line in Coconut source)
                _coconut_match_temp_89 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("args")  #792 (line in Coconut source)
                _coconut_match_set_name_above = _coconut_match_temp_87  #792 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_88  #792 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_89  #792 (line in Coconut source)
                if not _coconut_match_kwargs:  #792 (line in Coconut source)
                    _coconut_match_check_8 = True  #792 (line in Coconut source)
            if _coconut_match_check_8:  #792 (line in Coconut source)
                above = _coconut_match_set_name_above  #792 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #792 (line in Coconut source)
                args = _coconut_match_set_name_args  #792 (line in Coconut source)
                if _key(origin, args) in above:  #792 (line in Coconut source)

                    return _coconut_tail_call_of(_inside)(*above[_key(origin, args)])  #792 (line in Coconut source)
                else:  #792 (line in Coconut source)
                    _coconut_match_check_8 = False  #792 (line in Coconut source)

        if not _coconut_match_check_8:  #793 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #793 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs):  #793 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[1]  #793 (line in Coconut source)
                if not _coconut_match_kwargs:  #793 (line in Coconut source)
                    _coconut_match_check_8 = True  #793 (line in Coconut source)
            if _coconut_match_check_8:  #793 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #793 (line in Coconut source)
                if origin in _simple:  #793 (line in Coconut source)

                    return _simple[origin]  #793 (line in Coconut source)
                else:  #793 (line in Coconut source)
                    _coconut_match_check_8 = False  #793 (line in Coconut source)

        if not _coconut_match_check_8:  #794 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #794 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs):  #794 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[1]  #794 (line in Coconut source)
                if not _coconut_match_kwargs:  #794 (line in Coconut source)
                    _coconut_match_check_8 = True  #794 (line in Coconut source)
            if _coconut_match_check_8:  #794 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #794 (line in Coconut source)
                if origin in _times:  #794 (line in Coconut source)

                    return _times[origin]  #794 (line in Coconut source)
                else:  #794 (line in Coconut source)
                    _coconut_match_check_8 = False  #794 (line in Coconut source)

        if not _coconut_match_check_8:  #795 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #795 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs):  #795 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[1]  #795 (line in Coconut source)
                if not _coconut_match_kwargs:  #795 (line in Coconut source)
                    _coconut_match_check_8 = True  #795 (line in Coconut source)
            if _coconut_match_check_8:  #795 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #795 (line in Coconut source)
                if origin in _python_types:  #795 (line in Coconut source)

                    _coconut_where_tp_0, _coconut_where_from__0, _coconut_where_to_0 = _python_types[origin]  #797 (line in Coconut source)
                    _coconut_where_decoder_0, _coconut_where_encoder_0 = _both({}, _coconut_where_tp_0)  #798 (line in Coconut source)
                    return (_coconut_where_decoder_0.__fmap__(_coconut_where_from__0), _coconut_where_encoder_0.__contramap__(_coconut_where_to_0))  #796 (line in Coconut source)

                else:  #795 (line in Coconut source)
                    _coconut_match_check_8 = False  #795 (line in Coconut source)

        if not _coconut_match_check_8:  #799 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #799 (line in Coconut source)
            if _coconut_match_args_len == 3:  #799 (line in Coconut source)
                if _coconut_match_args[1] == _datetime.datetime:  #799 (line in Coconut source)
                    if not _coconut_match_kwargs:  #799 (line in Coconut source)
                        _coconut_match_check_8 = True  #799 (line in Coconut source)
            if _coconut_match_check_8:  #799 (line in Coconut source)

                return _coconut_tail_call_of(_python_datetime)()  #799 (line in Coconut source)

        if not _coconut_match_check_8:  #800 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #800 (line in Coconut source)
            if _coconut_match_args_len == 3:  #800 (line in Coconut source)
                if _coconut_match_args[1] == T.Any:  #800 (line in Coconut source)
                    if not _coconut_match_kwargs:  #800 (line in Coconut source)
                        _coconut_match_check_8 = True  #800 (line in Coconut source)
            if _coconut_match_check_8:  #800 (line in Coconut source)

                return (dynamic, _unwritable(T.Any))  #800 (line in Coconut source)

        if not _coconut_match_check_8:  #801 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #801 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("above" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("args" in _coconut_match_kwargs)):  #801 (line in Coconut source)
                _coconut_match_temp_90 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("above")  #801 (line in Coconut source)
                _coconut_match_temp_91 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("origin")  #801 (line in Coconut source)
                _coconut_match_temp_92 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("args")  #801 (line in Coconut source)
                _coconut_match_set_name_above = _coconut_match_temp_90  #801 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_91  #801 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_92  #801 (line in Coconut source)
                if not _coconut_match_kwargs:  #801 (line in Coconut source)
                    _coconut_match_check_8 = True  #801 (line in Coconut source)
            if _coconut_match_check_8:  #801 (line in Coconut source)
                above = _coconut_match_set_name_above  #801 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #801 (line in Coconut source)
                args = _coconut_match_set_name_args  #801 (line in Coconut source)
                if (defines)(origin, "__fromDhall__") or (defines)(origin, "__toDhall__"):  #801 (line in Coconut source)

                    return _coconut_tail_call_of(_defined)(above, origin, args)  #802 (line in Coconut source)
                else:  #801 (line in Coconut source)
                    _coconut_match_check_8 = False  #801 (line in Coconut source)

        if not _coconut_match_check_8:  #803 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #803 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs):  #803 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[1]  #803 (line in Coconut source)
                if not _coconut_match_kwargs:  #803 (line in Coconut source)
                    _coconut_match_check_8 = True  #803 (line in Coconut source)
            if _coconut_match_check_8:  #803 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #803 (line in Coconut source)
                if (isinstance)(origin, type) and (issubclass)(origin, FixedInt):  #803 (line in Coconut source)

                    return (bounded(origin),  #804 (line in Coconut source)
                        _encoder(_coconut_base_compose(int, ((IntegerLit if origin._signed else NaturalLit), 0, False)), D.Integer if origin._signed else D.Natural))  #805 (line in Coconut source)
                else:  #803 (line in Coconut source)
                    _coconut_match_check_8 = False  #803 (line in Coconut source)

        if not _coconut_match_check_8:  #807 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #807 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("above" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("args" in _coconut_match_kwargs)):  #807 (line in Coconut source)
                _coconut_match_temp_93 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("above")  #807 (line in Coconut source)
                _coconut_match_temp_94 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("origin")  #807 (line in Coconut source)
                _coconut_match_temp_95 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("args")  #807 (line in Coconut source)
                _coconut_match_set_name_above = _coconut_match_temp_93  #807 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_94  #807 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_95  #807 (line in Coconut source)
                if not _coconut_match_kwargs:  #807 (line in Coconut source)
                    _coconut_match_check_8 = True  #807 (line in Coconut source)
            if _coconut_match_check_8:  #807 (line in Coconut source)
                above = _coconut_match_set_name_above  #807 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #807 (line in Coconut source)
                args = _coconut_match_set_name_args  #807 (line in Coconut source)
                if origin in (Maybe, Just, Nothing):  #807 (line in Coconut source)

                    _coconut_where_decoder_1, _coconut_where_encoder_1 = _both(above, args[0] if args else T.Any)  #809 (line in Coconut source)
                    return (maybe_(_coconut_where_decoder_1), _encoded_maybe(_coconut_where_encoder_1))  #808 (line in Coconut source)

                else:  #807 (line in Coconut source)
                    _coconut_match_check_8 = False  #807 (line in Coconut source)

        if not _coconut_match_check_8:  #810 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #810 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("above" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("args" in _coconut_match_kwargs)):  #810 (line in Coconut source)
                if _coconut_match_args[1] == T.Union:  #810 (line in Coconut source)
                    _coconut_match_set_name_above = _coconut_match_args[0]  #810 (line in Coconut source)
                    _coconut_match_temp_96 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("args")  #810 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_96  #810 (line in Coconut source)
                    if not _coconut_match_kwargs:  #810 (line in Coconut source)
                        _coconut_match_check_8 = True  #810 (line in Coconut source)
            if _coconut_match_check_8:  #810 (line in Coconut source)
                above = _coconut_match_set_name_above  #810 (line in Coconut source)
                args = _coconut_match_set_name_args  #810 (line in Coconut source)
                if type(None) in args:  #810 (line in Coconut source)

                    _coconut_where_decoder_2, _coconut_where_encoder_2 = _both(above, T.Union[tuple((arg for arg in args if arg is not type(None)))])  #812 (line in Coconut source)
                    return (maybe_(_coconut_where_decoder_2).__fmap__(_coconut_partial(maybe, None, ident)), _encoded_maybe(_coconut_where_encoder_2).__contramap__(lambda x: nothing if x is None else Just(x)))  #811 (line in Coconut source)

                else:  #810 (line in Coconut source)
                    _coconut_match_check_8 = False  #810 (line in Coconut source)

        if not _coconut_match_check_8:  #813 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #813 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("above" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("args" in _coconut_match_kwargs)):  #813 (line in Coconut source)
                _coconut_match_temp_97 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("above")  #813 (line in Coconut source)
                _coconut_match_temp_98 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("origin")  #813 (line in Coconut source)
                _coconut_match_temp_99 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("args")  #813 (line in Coconut source)
                _coconut_match_set_name_above = _coconut_match_temp_97  #813 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_98  #813 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_99  #813 (line in Coconut source)
                if not _coconut_match_kwargs:  #813 (line in Coconut source)
                    _coconut_match_check_8 = True  #813 (line in Coconut source)
            if _coconut_match_check_8:  #813 (line in Coconut source)
                above = _coconut_match_set_name_above  #813 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #813 (line in Coconut source)
                args = _coconut_match_set_name_args  #813 (line in Coconut source)
                if origin in _abstract:  #813 (line in Coconut source)

                    _coconut_where_decoder_3, _coconut_where_encoder_3 = _both(above, args[0] if args else T.Any)  #815 (line in Coconut source)
                    return (_abstract[origin](_coconut_where_decoder_3), _encoded_list(_coconut_where_encoder_3))  #814 (line in Coconut source)

                else:  #813 (line in Coconut source)
                    _coconut_match_check_8 = False  #813 (line in Coconut source)

        if not _coconut_match_check_8:  #816 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #816 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("above" not in _coconut_match_kwargs):  #816 (line in Coconut source)
                if _coconut_match_args[1] == tuple:  #816 (line in Coconut source)
                    _coconut_match_set_name_above = _coconut_match_args[0]  #816 (line in Coconut source)
                    _coconut_match_temp_100 = _coconut_match_args[2]  #816 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_100, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_100, _coconut.list) or _coconut.isinstance(_coconut_match_temp_100, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_100) == 2):  #816 (line in Coconut source)
                        _coconut_match_set_name_tp = _coconut_match_temp_100[0]  #816 (line in Coconut source)
                        if _coconut_match_temp_100[1] == ...:  #816 (line in Coconut source)
                            if not _coconut_match_kwargs:  #816 (line in Coconut source)
                                _coconut_match_check_8 = True  #816 (line in Coconut source)
            if _coconut_match_check_8:  #816 (line in Coconut source)
                above = _coconut_match_set_name_above  #816 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #816 (line in Coconut source)
                if _coconut_match_check_8 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_100, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_100, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_100, _coconut.str_like_types)):  #816 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _by_type:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #816 (line in Coconut source)

                _coconut_where_decoder_4, _coconut_where_encoder_4 = _both(above, tp)  #817 (line in Coconut source)
                return (list_(_coconut_where_decoder_4).__fmap__(tuple), _encoded_list(_coconut_where_encoder_4))  #816 (line in Coconut source)


        if not _coconut_match_check_8:  #818 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #818 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("above" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("args" in _coconut_match_kwargs)):  #818 (line in Coconut source)
                if _coconut_match_args[1] == tuple:  #818 (line in Coconut source)
                    _coconut_match_set_name_above = _coconut_match_args[0]  #818 (line in Coconut source)
                    _coconut_match_temp_101 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("args")  #818 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_101  #818 (line in Coconut source)
                    if not _coconut_match_kwargs:  #818 (line in Coconut source)
                        _coconut_match_check_8 = True  #818 (line in Coconut source)
            if _coconut_match_check_8:  #818 (line in Coconut source)
                above = _coconut_match_set_name_above  #818 (line in Coconut source)
                args = _coconut_match_set_name_args  #818 (line in Coconut source)

                return _coconut_tail_call_of(_record_of)(above, {f"_{i}": arg for i, arg in enumerate(args, 1)}, tuple)  #818 (line in Coconut source)

        if not _coconut_match_check_8:  #819 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #819 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("above" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("args" in _coconut_match_kwargs)):  #819 (line in Coconut source)
                _coconut_match_temp_102 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("above")  #819 (line in Coconut source)
                _coconut_match_temp_103 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("origin")  #819 (line in Coconut source)
                _coconut_match_temp_104 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("args")  #819 (line in Coconut source)
                _coconut_match_set_name_above = _coconut_match_temp_102  #819 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_103  #819 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_104  #819 (line in Coconut source)
                if not _coconut_match_kwargs:  #819 (line in Coconut source)
                    _coconut_match_check_8 = True  #819 (line in Coconut source)
            if _coconut_match_check_8:  #819 (line in Coconut source)
                above = _coconut_match_set_name_above  #819 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #819 (line in Coconut source)
                args = _coconut_match_set_name_args  #819 (line in Coconut source)
                if (isinstance)(origin, type) and (issubclass)(origin, T.Mapping):  #819 (line in Coconut source)

                    (_coconut_where_key_0, _coconut_where_key__0), (_coconut_where_value_0, _coconut_where_value__0) = [_both(above, arg) for arg in args or (str, T.Any)]  #824 (line in Coconut source)
                    return (map_(_coconut_where_key_0, _coconut_where_value_0).__fmap__(ident if origin is _abc.Mapping else origin),  #821 (line in Coconut source)
                        _encoded_list(_encoded_fields({"mapKey": _coconut_where_key__0, "mapValue": _coconut_where_value__0}, ident)).__contramap__(((lambda _coconut_obj: _coconut_obj.items()) if TYPE_CHECKING else _coconut.operator.methodcaller("items"))))  #822 (line in Coconut source)

                else:  #819 (line in Coconut source)
                    _coconut_match_check_8 = False  #819 (line in Coconut source)

        if not _coconut_match_check_8:  #825 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #825 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("above" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("args" in _coconut_match_kwargs)):  #825 (line in Coconut source)
                if _coconut_match_args[1] == _abc.Callable:  #825 (line in Coconut source)
                    _coconut_match_set_name_above = _coconut_match_args[0]  #825 (line in Coconut source)
                    _coconut_match_temp_105 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("args")  #825 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_105  #825 (line in Coconut source)
                    if not _coconut_match_kwargs:  #825 (line in Coconut source)
                        _coconut_match_check_8 = True  #825 (line in Coconut source)
            if _coconut_match_check_8:  #825 (line in Coconut source)
                above = _coconut_match_set_name_above  #825 (line in Coconut source)
                args = _coconut_match_set_name_args  #825 (line in Coconut source)

                return _coconut_tail_call_of(_function)(above, args)  #825 (line in Coconut source)

        if not _coconut_match_check_8:  #826 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #826 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("above" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("args" in _coconut_match_kwargs)):  #826 (line in Coconut source)
                if _coconut_match_args[1] == Either:  #826 (line in Coconut source)
                    _coconut_match_set_name_above = _coconut_match_args[0]  #826 (line in Coconut source)
                    _coconut_match_temp_106 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("args")  #826 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_106  #826 (line in Coconut source)
                    if not _coconut_match_kwargs:  #826 (line in Coconut source)
                        _coconut_match_check_8 = True  #826 (line in Coconut source)
            if _coconut_match_check_8:  #826 (line in Coconut source)
                above = _coconut_match_set_name_above  #826 (line in Coconut source)
                args = _coconut_match_set_name_args  #826 (line in Coconut source)

                return _coconut_tail_call_of(_generic)(InterpretOptions(singletonConstructors=Bare()), above, Either, args)  #826 (line in Coconut source)

        if not _coconut_match_check_8:  #827 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #827 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("above" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("args" in _coconut_match_kwargs)):  #827 (line in Coconut source)
                _coconut_match_temp_107 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("above")  #827 (line in Coconut source)
                _coconut_match_temp_108 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("origin")  #827 (line in Coconut source)
                _coconut_match_temp_109 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("args")  #827 (line in Coconut source)
                _coconut_match_set_name_above = _coconut_match_temp_107  #827 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_108  #827 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_109  #827 (line in Coconut source)
                if not _coconut_match_kwargs:  #827 (line in Coconut source)
                    _coconut_match_check_8 = True  #827 (line in Coconut source)
            if _coconut_match_check_8:  #827 (line in Coconut source)
                above = _coconut_match_set_name_above  #827 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #827 (line in Coconut source)
                args = _coconut_match_set_name_args  #827 (line in Coconut source)
                if (isinstance)(origin, type) and (issubclass)(origin, Wrapper):  #827 (line in Coconut source)

                    _coconut_where_decoder_5, _coconut_where_encoder_5 = _both(above, next(iter(field_types(origin, args).values())))  #829 (line in Coconut source)
                    return (_coconut_where_decoder_5.__fmap__(origin), _coconut_where_encoder_5.__contramap__(((lambda _coconut_obj: _coconut_obj.unwrap()) if TYPE_CHECKING else _coconut.operator.methodcaller("unwrap"))))  #828 (line in Coconut source)

                else:  #827 (line in Coconut source)
                    _coconut_match_check_8 = False  #827 (line in Coconut source)

        if not _coconut_match_check_8:  #830 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #830 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs):  #830 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[1]  #830 (line in Coconut source)
                if not _coconut_match_kwargs:  #830 (line in Coconut source)
                    _coconut_match_check_8 = True  #830 (line in Coconut source)
            if _coconut_match_check_8:  #830 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #830 (line in Coconut source)
                if (isinstance)(origin, type) and (issubclass)(origin, _enum.Enum):  #830 (line in Coconut source)

                    return (alternatives(dict.fromkeys(origin.__members__)).__fmap__(lambda name: origin[name]),  #831 (line in Coconut source)
                        _encoded_alternatives(dict.fromkeys(origin.__members__), lambda x: (x.name, None)))  #832 (line in Coconut source)
                else:  #830 (line in Coconut source)
                    _coconut_match_check_8 = False  #830 (line in Coconut source)

        if not _coconut_match_check_8:  #834 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #834 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("above" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("args" in _coconut_match_kwargs)):  #834 (line in Coconut source)
                _coconut_match_temp_110 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("above")  #834 (line in Coconut source)
                _coconut_match_temp_111 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("origin")  #834 (line in Coconut source)
                _coconut_match_temp_112 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("args")  #834 (line in Coconut source)
                _coconut_match_set_name_above = _coconut_match_temp_110  #834 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_111  #834 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_112  #834 (line in Coconut source)
                if not _coconut_match_kwargs:  #834 (line in Coconut source)
                    _coconut_match_check_8 = True  #834 (line in Coconut source)
            if _coconut_match_check_8:  #834 (line in Coconut source)
                above = _coconut_match_set_name_above  #834 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #834 (line in Coconut source)
                args = _coconut_match_set_name_args  #834 (line in Coconut source)

                return _coconut_tail_call_of(_knotted)(defaultInterpretOptions, above, origin, args)  #834 (line in Coconut source)



        if _coconut_match_check_8 is False:  #790 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _by_type:', _coconut_match_args, _coconut_match_kwargs)  #790 (line in Coconut source)




def _unwritable(tp: T.Any) -> Encoder[T.Any]:  #837 (line in Coconut source)
    """An encoder for a type that doesn't have one, which is an error only once it's used."""  #838 (line in Coconut source)
    return Encoder(lambda _: noInstance("ToDhall", tp), Builtin("_"))  #839 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unwritable)  #837 (line in Coconut source)


def _defined(above: _Above, origin: T.Any, args: T.Tuple[T.Any, ...]) -> _Both:  #842 (line in Coconut source)
    """What a type defines, and the rest from its fields."""  #843 (line in Coconut source)
    _coconut_where_others_0 = lambda: _knotted(defaultInterpretOptions, above, origin, args)  #848 (line in Coconut source)


    return (  #844 (line in Coconut source)
        method(origin, "__fromDhall__")() if (defines)(origin, "__fromDhall__") else _coconut_where_others_0()[0],  #845 (line in Coconut source)
        method(origin, "__toDhall__")() if (defines)(origin, "__toDhall__") else _coconut_where_others_0()[1])  #846 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_defined)  #842 (line in Coconut source)


def _record_of(above: _Above, types: T.Mapping[str, T.Any], make: _coconut.typing.Callable[[T.Any], T.Any]) -> _Both:  #851 (line in Coconut source)
    """A record, and a function from a list of its values."""  #852 (line in Coconut source)
    _coconut_where_both_0 = {name: _both(above, tp) for name, tp in types.items()}  #854 (line in Coconut source)


    return (fields({name: x for name, (x, _) in _coconut_where_both_0.items()}, make), _encoded_fields({name: x for name, (_, x) in _coconut_where_both_0.items()}, ident))  #853 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_record_of)  #851 (line in Coconut source)


def _function(above: _Above, args: T.Tuple[T.Any, ...]) -> _Both:  #857 (line in Coconut source)
    """A function, which takes each of its arguments in turn in Dhall."""  #858 (line in Coconut source)
    if len(args) != 2 or args[0] is ...:  #859 (line in Coconut source)
        raise TypeError("a function in Dhall needs the types of its arguments and its result")  #860 (line in Coconut source)
    arguments = [_both(above, arg) for arg in args[0]]  #861 (line in Coconut source)
    curried_ = reduce(  #862 (line in Coconut source)
        lambda decoder, both: function(both[1], both[0].expected, decoder), reversed(arguments), _both(above, args[1])[0])  #863 (line in Coconut source)
    return (  #865 (line in Coconut source)
        curried_ if len(arguments) == 1 else curried_.__fmap__(lambda func: lambda *xs: reduce(call, xs, func)),  #866 (line in Coconut source)
        _unwritable("a function"))  #867 (line in Coconut source)


# Data types and unions:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_function)  #857 (line in Coconut source)


@_coconut_tco  #874 (line in Coconut source)
def _constructor(  #874 (line in Coconut source)
    options: InterpretOptions, above: _Above, con: T.Any, args: T.Tuple[T.Any, ...], owner: T.Any  #875 (line in Coconut source)
    ) -> _Both:  #876 (line in Coconut source)
    """What's in a constructor."""  #877 (line in Coconut source)
    types = field_types(con, args, owner)  #878 (line in Coconut source)
    if owner is not None and len(types) == 1 and options.singletonConstructors == Bare():  #879 (line in Coconut source)
        decoder, encoder = _both(above, next(iter(types.values())))  #880 (line in Coconut source)
        return (decoder.__fmap__(con), encoder.__contramap__(_coconut.operator.itemgetter((0))))  #881 (line in Coconut source)
    names = {options.fieldModifier(name): tp for name, tp in types.items()}  #882 (line in Coconut source)
    return _coconut_tail_call_of(_record_of)(above, names, lambda xs: con(*xs))  #883 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_constructor)  #874 (line in Coconut source)


@_coconut_tco  #886 (line in Coconut source)
def _generic(options: InterpretOptions, above: _Above, origin: T.Any, args: T.Tuple[T.Any, ...]) -> _Both:  #886 (line in Coconut source)
    """A data type from its fields."""  #887 (line in Coconut source)
    variants = getattr(origin, "__union_variants__", None)  #888 (line in Coconut source)
    if variants is None:  #889 (line in Coconut source)
        if not (hasattr)(origin, "_fields"):  #890 (line in Coconut source)
            return _coconut_tail_call_of(noInstance)("FromDhall", origin)  #891 (line in Coconut source)
        return _coconut_tail_call_of(_constructor)(options, above, origin, args, None)  #892 (line in Coconut source)
    constructors = {options.constructorModifier(con.__name__): con for con in variants}  #893 (line in Coconut source)
    both = {  #894 (line in Coconut source)
        name: _constructor(options, above, con, args, origin) if con._fields else None  #895 (line in Coconut source)
        for name, con in constructors.items()}  #896 (line in Coconut source)
    names = {con: name for name, con in constructors.items()}  #898 (line in Coconut source)
    return (  #899 (line in Coconut source)
        alternatives({  #900 (line in Coconut source)
            name: x[0] if x is not None else None for name, x in both.items()  #901 (line in Coconut source)
        }).__fmap__(lambda x: constructors[x]() if (isinstance)(x, str) and x in constructors else x),  #902 (line in Coconut source)
        _encoded_alternatives(  #903 (line in Coconut source)
            {name: x[1] if x is not None else None for name, x in both.items()}, lambda x: (names[type(x)], x)))  #904 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_generic)  #886 (line in Coconut source)


def _inside(name: str, whole: _coconut.typing.Callable[[], _Both]) -> _Both:  #909 (line in Coconut source)
    """A type inside of itself: a variable, whose values are made by another one."""  #910 (line in Coconut source)
    if TYPE_CHECKING:  #912 (line in Coconut source)
        @_coconut_tco  #912 (line in Coconut source)
        def _coconut_where_extract_0(e: Expr) -> Extractor[T.Any]:  #912 (line in Coconut source)

            _coconut_case_fields_36 = _coconut_match_fields(None, App, 'App', 2)  # type: _coconut_matched_fields  #914 (line in Coconut source)
            _coconut_case_fields_37 = _coconut_match_fields(None, Var, 'Var', 2)  # type: _coconut_matched_fields  #914 (line in Coconut source)
            if _coconut.isinstance(e, App) and _coconut.bool():  #914 (line in Coconut source)
                _coconut_case_item_25 = _coconut.fields_of(App)(e)[0]  #914 (line in Coconut source)
                assert _coconut.isinstance(_coconut_case_item_25, Var)  #914 (line in Coconut source)
                _coconut_case_item_26 = _coconut.fields_of(Var)(_coconut_case_item_25)[1]  #914 (line in Coconut source)
                assert _coconut_case_item_26 == 0  #914 (line in Coconut source)
                x = _coconut.fields_of(App)(e)[1]  #914 (line in Coconut source)
                return whole()[0].extract(x)  #914 (line in Coconut source)
            return typeError(Var(name), e)  #915 (line in Coconut source)


    else:  #912 (line in Coconut source)
        @_coconut_tco  #912 (line in Coconut source)
        @_coconut_match_params('0 e', {"e": 'Expr', "return": 'Extractor[T.Any]'}, closure={"Expr": lambda: Expr, "Extractor": lambda: Extractor, "T": lambda: T})  #913 (line in Coconut source)
        def _coconut_where_extract_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #912 (line in Coconut source)

            _coconut_match_check_9 = False  # type: _coconut.bool  #912 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #912 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #912 (line in Coconut source)
            if not _coconut_match_check_9:  #914 (line in Coconut source)
                if _coconut_match_args_len == 1:  #914 (line in Coconut source)
                    _coconut_match_temp_113 = _coconut_match_args[0]  #914 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_113, App):  #914 (line in Coconut source)
                        _coconut_match_temp_114 = _coconut_match_fields(_coconut_match_temp_113, App, 'App', 2)  # type: _coconut_matched_fields  #914 (line in Coconut source)
                        if _coconut_match_temp_114 is not None:  #914 (line in Coconut source)
                            _coconut_match_temp_115 = _coconut_match_temp_114[0]  #914 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_114[1]  #914 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_115, Var):  #914 (line in Coconut source)
                                _coconut_match_temp_116 = _coconut_match_fields(_coconut_match_temp_115, Var, 'Var', 2)  # type: _coconut_matched_fields  #914 (line in Coconut source)
                                if (_coconut_match_temp_116 is not None) and (_coconut_match_temp_116[1] == 0):  #914 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #914 (line in Coconut source)
                                        _coconut_match_check_9 = True  #914 (line in Coconut source)
                if _coconut_match_check_9:  #914 (line in Coconut source)
                    x = _coconut_match_set_name_x  #914 (line in Coconut source)

                    return _coconut_tail_call_of(whole()[0].extract)(x)  #914 (line in Coconut source)

            if not _coconut_match_check_9:  #915 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("e" in _coconut_match_kwargs)):  #915 (line in Coconut source)
                    _coconut_match_temp_117 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("e")  #915 (line in Coconut source)
                    _coconut_match_set_name_e = _coconut_match_temp_117  #915 (line in Coconut source)
                    if not _coconut_match_kwargs:  #915 (line in Coconut source)
                        _coconut_match_check_9 = True  #915 (line in Coconut source)
                if _coconut_match_check_9:  #915 (line in Coconut source)
                    e = _coconut_match_set_name_e  #915 (line in Coconut source)

                    return _coconut_tail_call_of(typeError)(Var(name), e)  #915 (line in Coconut source)



            if _coconut_match_check_9 is False:  #912 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def extract:', _coconut_match_args, _coconut_match_kwargs)  #912 (line in Coconut source)




    return (Decoder(_coconut_where_extract_0, Var(name)), Encoder(lambda x: App(Var(f"make {name}"), whole()[1].embed(x)), Var(name)))  #911 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_inside)  #909 (line in Coconut source)


def _knotted(options: InterpretOptions, above: _Above, origin: T.Any, args: T.Tuple[T.Any, ...]) -> _Both:  #918 (line in Coconut source)
    """
    A data type from its fields. If it's inside of itself, it's a function of a
    type for its values, and of what makes one from a layer:

        ∀(Tree : Type) → ∀(make : < Leaf | Node : { left : Tree, right : Tree } > → Tree) → Tree
    """  #924 (line in Coconut source)
    name = f"{getattr(origin, '__name__', 'result')}{len(above) or ''}"  #925 (line in Coconut source)
    make = f"make {name}"  #926 (line in Coconut source)
    whole = _generic(options, {**above, _key(origin, args): (name, lambda: whole)}, origin, args)  #927 (line in Coconut source)
    decoder, encoder = whole  #928 (line in Coconut source)
    if not freeIn(name, 0, decoder.expected):  #929 (line in Coconut source)
        return whole  #930 (line in Coconut source)
    @_coconut_tco  #931 (line in Coconut source)
    def extract(e: Expr) -> Extractor[T.Any]:  #931 (line in Coconut source)
        return _coconut_tail_call_of(_inside(name, lambda: whole)[0].extract)(  #931 (line in Coconut source)
            normalize(App(App(e, Var(name)), Var(make))))  #932 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(extract, None, lambda: {"Expr": lambda: Expr, "Extractor": lambda: Extractor, "T": lambda: T})  #931 (line in Coconut source)


    @_coconut_tco  #934 (line in Coconut source)
    def typed(layer: Expr) -> Expr:  #934 (line in Coconut source)
        return _coconut_tail_call_of(Pi)(name, Const("Type"), Pi(make, Pi("_", layer, Var(name)), Var(name)))  #934 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(typed, None, lambda: {"Expr": lambda: Expr})  #934 (line in Coconut source)


    return (  #935 (line in Coconut source)
        Decoder(extract, typed(decoder.expected)),  #936 (line in Coconut source)
        Encoder(  #937 (line in Coconut source)
            lambda x: Lam(  #938 (line in Coconut source)
                name, Const("Type"), Lam(make, Pi("_", encoder.declared, Var(name)), App(Var(make), encoder.embed(x)))),  #939 (line in Coconut source)
            typed(encoder.declared)))  #941 (line in Coconut source)


# Any type:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_knotted)  #918 (line in Coconut source)


if TYPE_CHECKING:  #949 (line in Coconut source)
    @_coconut_tco  #949 (line in Coconut source)
    def _dynamic(e: Expr) -> Extractor[T.Any]:  #949 (line in Coconut source)

        _coconut_case_fields_38 = _coconut_match_fields(None, BoolLit, 'BoolLit', 1)  # type: _coconut_matched_fields  #951 (line in Coconut source)
        _coconut_case_fields_39 = _coconut_match_fields(None, NaturalLit, 'NaturalLit', 1)  # type: _coconut_matched_fields  #951 (line in Coconut source)
        _coconut_case_fields_40 = _coconut_match_fields(None, IntegerLit, 'IntegerLit', 1)  # type: _coconut_matched_fields  #951 (line in Coconut source)
        _coconut_case_fields_41 = _coconut_match_fields(None, DoubleLit, 'DoubleLit', 1)  # type: _coconut_matched_fields  #951 (line in Coconut source)
        _coconut_case_fields_42 = _coconut_match_fields(None, BytesLit, 'BytesLit', 1)  # type: _coconut_matched_fields  #951 (line in Coconut source)
        _coconut_case_fields_43 = _coconut_match_fields(None, TextLit, 'TextLit', 2)  # type: _coconut_matched_fields  #951 (line in Coconut source)
        _coconut_case_fields_44 = _coconut_match_fields(None, ListLit, 'ListLit', 2)  # type: _coconut_matched_fields  #952 (line in Coconut source)
        _coconut_case_fields_45 = _coconut_match_fields(None, RecordLit, 'RecordLit', 1)  # type: _coconut_matched_fields  #953 (line in Coconut source)
        _coconut_case_fields_46 = _coconut_match_fields(None, Some, 'Some', 1)  # type: _coconut_matched_fields  #954 (line in Coconut source)
        _coconut_case_fields_47 = _coconut_match_fields(None, App, 'App', 2)  # type: _coconut_matched_fields  #955 (line in Coconut source)
        _coconut_case_fields_48 = _coconut_match_fields(None, Builtin, 'Builtin', 1)  # type: _coconut_matched_fields  #955 (line in Coconut source)
        _coconut_case_fields_49 = _coconut_match_fields(None, Field, 'Field', 2)  # type: _coconut_matched_fields  #956 (line in Coconut source)
        _coconut_case_fields_50 = _coconut_match_fields(None, Union, 'Union', 1)  # type: _coconut_matched_fields  #956 (line in Coconut source)
        _coconut_case_fields_51 = _coconut_match_fields(None, App, 'App', 2)  # type: _coconut_matched_fields  #957 (line in Coconut source)
        _coconut_case_fields_52 = _coconut_match_fields(None, Field, 'Field', 2)  # type: _coconut_matched_fields  #957 (line in Coconut source)
        _coconut_case_fields_53 = _coconut_match_fields(None, Union, 'Union', 1)  # type: _coconut_matched_fields  #957 (line in Coconut source)
        _coconut_case_fields_54 = _coconut_match_fields(None, DateLiteral, 'DateLiteral', 3)  # type: _coconut_matched_fields  #958 (line in Coconut source)
        _coconut_case_fields_55 = _coconut_match_fields(None, TimeLiteral, 'TimeLiteral', 4)  # type: _coconut_matched_fields  #959 (line in Coconut source)
        _coconut_case_fields_56 = _coconut_match_fields(None, TimeZoneLiteral, 'TimeZoneLiteral', 1)  # type: _coconut_matched_fields  #960 (line in Coconut source)
        if (_coconut.isinstance(e, BoolLit) or _coconut.isinstance(e, NaturalLit) or _coconut.isinstance(e, IntegerLit) or _coconut.isinstance(e, DoubleLit) or _coconut.isinstance(e, BytesLit) or _coconut.isinstance(e, TextLit)) and _coconut.bool():  #951 (line in Coconut source)
            _coconut_case_x_2 = _coconut_sentinel  #951 (line in Coconut source)
            return Success(_coconut_case_x_2)  #951 (line in Coconut source)
        if _coconut.isinstance(e, ListLit):  #952 (line in Coconut source)
            items = _coconut.fields_of(ListLit)(e)[1]  #952 (line in Coconut source)
            return _collected(map(_dynamic, items))  #952 (line in Coconut source)
        if _coconut.isinstance(e, RecordLit):  #953 (line in Coconut source)
            xs = _coconut.fields_of(RecordLit)(e)[0]  #953 (line in Coconut source)
            return _collected(map(_dynamic, xs.values())).__fmap__(lambda values: dict(zip(xs, values)))  #953 (line in Coconut source)
        if _coconut.isinstance(e, Some):  #954 (line in Coconut source)
            _coconut_case_x_3 = _coconut.fields_of(Some)(e)[0]  #954 (line in Coconut source)
            return _dynamic(_coconut_case_x_3)  #954 (line in Coconut source)
        if _coconut.isinstance(e, App) and _coconut.bool():  #955 (line in Coconut source)
            _coconut_case_item_27 = _coconut.fields_of(App)(e)[0]  #955 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_27, Builtin)  #955 (line in Coconut source)
            _coconut_case_item_28 = _coconut.fields_of(Builtin)(_coconut_case_item_27)[0]  #955 (line in Coconut source)
            assert _coconut_case_item_28 == "None"  #955 (line in Coconut source)
            return Success(None)  #955 (line in Coconut source)
        if _coconut.isinstance(e, Field) and _coconut.bool():  #956 (line in Coconut source)
            name = _coconut_sentinel  #956 (line in Coconut source)
            _coconut_case_item_29 = _coconut.fields_of(Field)(e)[0]  #956 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_29, Union)  #956 (line in Coconut source)
            return Success(name)  #956 (line in Coconut source)
        if _coconut.isinstance(e, App) and _coconut.bool():  #957 (line in Coconut source)
            _coconut_case_x_4 = _coconut_sentinel  #957 (line in Coconut source)
            _coconut_case_item_30 = _coconut.fields_of(App)(e)[0]  #957 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_30, Field)  #957 (line in Coconut source)
            _coconut_case_item_31 = _coconut.fields_of(Field)(_coconut_case_item_30)[0]  #957 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_31, Union)  #957 (line in Coconut source)
            return _dynamic(_coconut_case_x_4)  #957 (line in Coconut source)
        if _coconut.isinstance(e, DateLiteral):  #958 (line in Coconut source)
            _coconut_case_e_2 = _coconut_sentinel  #958 (line in Coconut source)
            return day.extract(_coconut_case_e_2)  #958 (line in Coconut source)
        if _coconut.isinstance(e, TimeLiteral):  #959 (line in Coconut source)
            _coconut_case_e_3 = _coconut_sentinel  #959 (line in Coconut source)
            return timeOfDay.extract(_coconut_case_e_3)  #959 (line in Coconut source)
        if _coconut.isinstance(e, TimeZoneLiteral):  #960 (line in Coconut source)
            _coconut_case_e_4 = _coconut_sentinel  #960 (line in Coconut source)
            return timeZone.extract(_coconut_case_e_4)  #960 (line in Coconut source)
        _coconut_case_e_5 = _coconut_sentinel  #961 (line in Coconut source)
        return typeError(Builtin("_"), _coconut_case_e_5)  #961 (line in Coconut source)


#: what a T.Any is: a value of Python's own types for any expression that isn't a function or a type
else:  #949 (line in Coconut source)
    @_coconut_tco  #949 (line in Coconut source)
    @_coconut_match_params('0 e', {"e": 'Expr', "return": 'Extractor[T.Any]'})  #950 (line in Coconut source)
    def _dynamic(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #949 (line in Coconut source)

        _coconut_match_check_10 = False  # type: _coconut.bool  #949 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #949 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #949 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #949 (line in Coconut source)
        if not _coconut_match_check_10:  #951 (line in Coconut source)
            if _coconut_match_args_len == 1:  #951 (line in Coconut source)
                _coconut_match_temp_118 = _coconut_match_args[0]  #951 (line in Coconut source)
                if not _coconut_match_kwargs:  #951 (line in Coconut source)
                    _coconut_match_check_10 = True  #951 (line in Coconut source)
            _coconut_match_temp_119 = False  #951 (line in Coconut source)
            if _coconut_match_check_10:  #951 (line in Coconut source)
                _coconut_match_check_10 = False  #951 (line in Coconut source)
                if not _coconut_match_check_10:  #951 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_118, BoolLit):  #951 (line in Coconut source)
                        _coconut_match_temp_120 = _coconut_match_fields(_coconut_match_temp_118, BoolLit, 'BoolLit', 1)  # type: _coconut_matched_fields  #951 (line in Coconut source)
                        if _coconut_match_temp_120 is not None:  #951 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_120[0]  #951 (line in Coconut source)
                            _coconut_match_check_10 = True  #951 (line in Coconut source)
                    if _coconut_match_check_10:  #951 (line in Coconut source)
                        x = _coconut_match_set_name_x  #951 (line in Coconut source)

                if not _coconut_match_check_10:  #951 (line in Coconut source)
                    _coconut_match_temp_121 = _coconut_match_temp_118  #951 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_121, NaturalLit):  #951 (line in Coconut source)
                        _coconut_match_temp_122 = _coconut_match_fields(_coconut_match_temp_121, NaturalLit, 'NaturalLit', 1)  # type: _coconut_matched_fields  #951 (line in Coconut source)
                        if _coconut_match_temp_122 is not None:  #951 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_122[0]  #951 (line in Coconut source)
                            _coconut_match_check_10 = True  #951 (line in Coconut source)
                    if _coconut_match_check_10:  #951 (line in Coconut source)
                        x = _coconut_match_set_name_x  #951 (line in Coconut source)

                if not _coconut_match_check_10:  #951 (line in Coconut source)
                    _coconut_match_temp_123 = _coconut_match_temp_118  #951 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_123, IntegerLit):  #951 (line in Coconut source)
                        _coconut_match_temp_124 = _coconut_match_fields(_coconut_match_temp_123, IntegerLit, 'IntegerLit', 1)  # type: _coconut_matched_fields  #951 (line in Coconut source)
                        if _coconut_match_temp_124 is not None:  #951 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_124[0]  #951 (line in Coconut source)
                            _coconut_match_check_10 = True  #951 (line in Coconut source)
                    if _coconut_match_check_10:  #951 (line in Coconut source)
                        x = _coconut_match_set_name_x  #951 (line in Coconut source)

                if not _coconut_match_check_10:  #951 (line in Coconut source)
                    _coconut_match_temp_125 = _coconut_match_temp_118  #951 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_125, DoubleLit):  #951 (line in Coconut source)
                        _coconut_match_temp_126 = _coconut_match_fields(_coconut_match_temp_125, DoubleLit, 'DoubleLit', 1)  # type: _coconut_matched_fields  #951 (line in Coconut source)
                        if _coconut_match_temp_126 is not None:  #951 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_126[0]  #951 (line in Coconut source)
                            _coconut_match_check_10 = True  #951 (line in Coconut source)
                    if _coconut_match_check_10:  #951 (line in Coconut source)
                        x = _coconut_match_set_name_x  #951 (line in Coconut source)

                if not _coconut_match_check_10:  #951 (line in Coconut source)
                    _coconut_match_temp_127 = _coconut_match_temp_118  #951 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_127, BytesLit):  #951 (line in Coconut source)
                        _coconut_match_temp_128 = _coconut_match_fields(_coconut_match_temp_127, BytesLit, 'BytesLit', 1)  # type: _coconut_matched_fields  #951 (line in Coconut source)
                        if _coconut_match_temp_128 is not None:  #951 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_128[0]  #951 (line in Coconut source)
                            _coconut_match_check_10 = True  #951 (line in Coconut source)
                    if _coconut_match_check_10:  #951 (line in Coconut source)
                        x = _coconut_match_set_name_x  #951 (line in Coconut source)

                if not _coconut_match_check_10:  #951 (line in Coconut source)
                    _coconut_match_temp_129 = _coconut_match_temp_118  #951 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_129, TextLit):  #951 (line in Coconut source)
                        _coconut_match_temp_130 = _coconut_match_fields(_coconut_match_temp_129, TextLit, 'TextLit', 2)  # type: _coconut_matched_fields  #951 (line in Coconut source)
                        if _coconut_match_temp_130 is not None:  #951 (line in Coconut source)
                            _coconut_match_temp_131 = _coconut_match_temp_130[0]  #951 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_130[1]  #951 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_match_temp_131, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_131, _coconut.list) or _coconut.isinstance(_coconut_match_temp_131, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_131) == 0):  #951 (line in Coconut source)
                                _coconut_match_check_10 = True  #951 (line in Coconut source)
                    if _coconut_match_check_10:  #951 (line in Coconut source)
                        x = _coconut_match_set_name_x  #951 (line in Coconut source)
                    if _coconut_match_check_10 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_131, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_131, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_131, _coconut.str_like_types)):  #951 (line in Coconut source)
                        _coconut_match_temp_119 = True  #951 (line in Coconut source)


            if _coconut_match_check_10:  #951 (line in Coconut source)
                if _coconut_match_check_10 and not TYPE_CHECKING and (_coconut_match_temp_119):  #951 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _dynamic:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #951 (line in Coconut source)

                return _coconut_tail_call_of(Success)(x)  #951 (line in Coconut source)

        if not _coconut_match_check_10:  #952 (line in Coconut source)
            if _coconut_match_args_len == 1:  #952 (line in Coconut source)
                _coconut_match_temp_132 = _coconut_match_args[0]  #952 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_132, ListLit):  #952 (line in Coconut source)
                    _coconut_match_temp_133 = _coconut_match_fields(_coconut_match_temp_132, ListLit, 'ListLit', 2)  # type: _coconut_matched_fields  #952 (line in Coconut source)
                    if _coconut_match_temp_133 is not None:  #952 (line in Coconut source)
                        _coconut_match_set_name_items = _coconut_match_temp_133[1]  #952 (line in Coconut source)
                        if not _coconut_match_kwargs:  #952 (line in Coconut source)
                            _coconut_match_check_10 = True  #952 (line in Coconut source)
            if _coconut_match_check_10:  #952 (line in Coconut source)
                items = _coconut_match_set_name_items  #952 (line in Coconut source)

                return _coconut_tail_call_of(_collected)(map(_dynamic, items))  #952 (line in Coconut source)

        if not _coconut_match_check_10:  #953 (line in Coconut source)
            if _coconut_match_args_len == 1:  #953 (line in Coconut source)
                _coconut_match_temp_134 = _coconut_match_args[0]  #953 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_134, RecordLit):  #953 (line in Coconut source)
                    _coconut_match_temp_135 = _coconut_match_fields(_coconut_match_temp_134, RecordLit, 'RecordLit', 1)  # type: _coconut_matched_fields  #953 (line in Coconut source)
                    if _coconut_match_temp_135 is not None:  #953 (line in Coconut source)
                        _coconut_match_set_name_xs = _coconut_match_temp_135[0]  #953 (line in Coconut source)
                        if not _coconut_match_kwargs:  #953 (line in Coconut source)
                            _coconut_match_check_10 = True  #953 (line in Coconut source)
            if _coconut_match_check_10:  #953 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #953 (line in Coconut source)

                return _coconut_tail_call_of(_collected(map(_dynamic, xs.values())).__fmap__)(lambda values: dict(zip(xs, values)))  #953 (line in Coconut source)

        if not _coconut_match_check_10:  #954 (line in Coconut source)
            if _coconut_match_args_len == 1:  #954 (line in Coconut source)
                _coconut_match_temp_136 = _coconut_match_args[0]  #954 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_136, Some):  #954 (line in Coconut source)
                    _coconut_match_temp_137 = _coconut_match_fields(_coconut_match_temp_136, Some, 'Some', 1)  # type: _coconut_matched_fields  #954 (line in Coconut source)
                    if _coconut_match_temp_137 is not None:  #954 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_137[0]  #954 (line in Coconut source)
                        if not _coconut_match_kwargs:  #954 (line in Coconut source)
                            _coconut_match_check_10 = True  #954 (line in Coconut source)
            if _coconut_match_check_10:  #954 (line in Coconut source)
                x = _coconut_match_set_name_x  #954 (line in Coconut source)

                return _coconut_tail_call_of(_dynamic)(x)  #954 (line in Coconut source)

        if not _coconut_match_check_10:  #955 (line in Coconut source)
            if _coconut_match_args_len == 1:  #955 (line in Coconut source)
                _coconut_match_temp_138 = _coconut_match_args[0]  #955 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_138, App):  #955 (line in Coconut source)
                    _coconut_match_temp_139 = _coconut_match_fields(_coconut_match_temp_138, App, 'App', 2)  # type: _coconut_matched_fields  #955 (line in Coconut source)
                    if _coconut_match_temp_139 is not None:  #955 (line in Coconut source)
                        _coconut_match_temp_140 = _coconut_match_temp_139[0]  #955 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_140, Builtin):  #955 (line in Coconut source)
                            _coconut_match_temp_141 = _coconut_match_fields(_coconut_match_temp_140, Builtin, 'Builtin', 1)  # type: _coconut_matched_fields  #955 (line in Coconut source)
                            if (_coconut_match_temp_141 is not None) and (_coconut_match_temp_141[0] == "None"):  #955 (line in Coconut source)
                                if not _coconut_match_kwargs:  #955 (line in Coconut source)
                                    _coconut_match_check_10 = True  #955 (line in Coconut source)
            if _coconut_match_check_10:  #955 (line in Coconut source)

                return _coconut_tail_call_of(Success)(None)  #955 (line in Coconut source)

        if not _coconut_match_check_10:  #956 (line in Coconut source)
            if _coconut_match_args_len == 1:  #956 (line in Coconut source)
                _coconut_match_temp_142 = _coconut_match_args[0]  #956 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_142, Field):  #956 (line in Coconut source)
                    _coconut_match_temp_143 = _coconut_match_fields(_coconut_match_temp_142, Field, 'Field', 2)  # type: _coconut_matched_fields  #956 (line in Coconut source)
                    if _coconut_match_temp_143 is not None:  #956 (line in Coconut source)
                        _coconut_match_temp_144 = _coconut_match_temp_143[0]  #956 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_143[1]  #956 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_144, Union):  #956 (line in Coconut source)
                            _coconut_match_temp_145 = _coconut_match_fields(_coconut_match_temp_144, Union, 'Union', 1)  # type: _coconut_matched_fields  #956 (line in Coconut source)
                            if _coconut_match_temp_145 is not None:  #956 (line in Coconut source)
                                if not _coconut_match_kwargs:  #956 (line in Coconut source)
                                    _coconut_match_check_10 = True  #956 (line in Coconut source)
            if _coconut_match_check_10:  #956 (line in Coconut source)
                name = _coconut_match_set_name_name  #956 (line in Coconut source)

                return _coconut_tail_call_of(Success)(name)  #956 (line in Coconut source)

        if not _coconut_match_check_10:  #957 (line in Coconut source)
            if _coconut_match_args_len == 1:  #957 (line in Coconut source)
                _coconut_match_temp_146 = _coconut_match_args[0]  #957 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_146, App):  #957 (line in Coconut source)
                    _coconut_match_temp_147 = _coconut_match_fields(_coconut_match_temp_146, App, 'App', 2)  # type: _coconut_matched_fields  #957 (line in Coconut source)
                    if _coconut_match_temp_147 is not None:  #957 (line in Coconut source)
                        _coconut_match_temp_148 = _coconut_match_temp_147[0]  #957 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_147[1]  #957 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_148, Field):  #957 (line in Coconut source)
                            _coconut_match_temp_149 = _coconut_match_fields(_coconut_match_temp_148, Field, 'Field', 2)  # type: _coconut_matched_fields  #957 (line in Coconut source)
                            if _coconut_match_temp_149 is not None:  #957 (line in Coconut source)
                                _coconut_match_temp_150 = _coconut_match_temp_149[0]  #957 (line in Coconut source)
                                if _coconut.isinstance(_coconut_match_temp_150, Union):  #957 (line in Coconut source)
                                    _coconut_match_temp_151 = _coconut_match_fields(_coconut_match_temp_150, Union, 'Union', 1)  # type: _coconut_matched_fields  #957 (line in Coconut source)
                                    if _coconut_match_temp_151 is not None:  #957 (line in Coconut source)
                                        if not _coconut_match_kwargs:  #957 (line in Coconut source)
                                            _coconut_match_check_10 = True  #957 (line in Coconut source)
            if _coconut_match_check_10:  #957 (line in Coconut source)
                x = _coconut_match_set_name_x  #957 (line in Coconut source)

                return _coconut_tail_call_of(_dynamic)(x)  #957 (line in Coconut source)

        if not _coconut_match_check_10:  #958 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #958 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("e" in _coconut_match_kwargs)):  #958 (line in Coconut source)
                _coconut_match_temp_152 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("e")  #958 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_152, DateLiteral):  #958 (line in Coconut source)
                    _coconut_match_set_name_e = _coconut_match_temp_152  #958 (line in Coconut source)
                    _coconut_match_temp_153 = _coconut_match_fields(_coconut_match_temp_152, DateLiteral, 'DateLiteral', 3)  # type: _coconut_matched_fields  #958 (line in Coconut source)
                    if _coconut_match_temp_153 is not None:  #958 (line in Coconut source)
                        if not _coconut_match_kwargs:  #958 (line in Coconut source)
                            _coconut_match_check_10 = True  #958 (line in Coconut source)
            if _coconut_match_check_10:  #958 (line in Coconut source)
                e = _coconut_match_set_name_e  #958 (line in Coconut source)

                return _coconut_tail_call_of(day.extract)(e)  #958 (line in Coconut source)

        if not _coconut_match_check_10:  #959 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #959 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("e" in _coconut_match_kwargs)):  #959 (line in Coconut source)
                _coconut_match_temp_154 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("e")  #959 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_154, TimeLiteral):  #959 (line in Coconut source)
                    _coconut_match_set_name_e = _coconut_match_temp_154  #959 (line in Coconut source)
                    _coconut_match_temp_155 = _coconut_match_fields(_coconut_match_temp_154, TimeLiteral, 'TimeLiteral', 4)  # type: _coconut_matched_fields  #959 (line in Coconut source)
                    if _coconut_match_temp_155 is not None:  #959 (line in Coconut source)
                        if not _coconut_match_kwargs:  #959 (line in Coconut source)
                            _coconut_match_check_10 = True  #959 (line in Coconut source)
            if _coconut_match_check_10:  #959 (line in Coconut source)
                e = _coconut_match_set_name_e  #959 (line in Coconut source)

                return _coconut_tail_call_of(timeOfDay.extract)(e)  #959 (line in Coconut source)

        if not _coconut_match_check_10:  #960 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #960 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("e" in _coconut_match_kwargs)):  #960 (line in Coconut source)
                _coconut_match_temp_156 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("e")  #960 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_156, TimeZoneLiteral):  #960 (line in Coconut source)
                    _coconut_match_set_name_e = _coconut_match_temp_156  #960 (line in Coconut source)
                    _coconut_match_temp_157 = _coconut_match_fields(_coconut_match_temp_156, TimeZoneLiteral, 'TimeZoneLiteral', 1)  # type: _coconut_matched_fields  #960 (line in Coconut source)
                    if _coconut_match_temp_157 is not None:  #960 (line in Coconut source)
                        if not _coconut_match_kwargs:  #960 (line in Coconut source)
                            _coconut_match_check_10 = True  #960 (line in Coconut source)
            if _coconut_match_check_10:  #960 (line in Coconut source)
                e = _coconut_match_set_name_e  #960 (line in Coconut source)

                return _coconut_tail_call_of(timeZone.extract)(e)  #960 (line in Coconut source)

        if not _coconut_match_check_10:  #961 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #961 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("e" in _coconut_match_kwargs)):  #961 (line in Coconut source)
                _coconut_match_temp_158 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("e")  #961 (line in Coconut source)
                _coconut_match_set_name_e = _coconut_match_temp_158  #961 (line in Coconut source)
                if not _coconut_match_kwargs:  #961 (line in Coconut source)
                    _coconut_match_check_10 = True  #961 (line in Coconut source)
            if _coconut_match_check_10:  #961 (line in Coconut source)
                e = _coconut_match_set_name_e  #961 (line in Coconut source)

                return _coconut_tail_call_of(typeError)(Builtin("_"), e)  #961 (line in Coconut source)




        if _coconut_match_check_10 is False:  #949 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _dynamic:', _coconut_match_args, _coconut_match_kwargs)  #949 (line in Coconut source)




dynamic: Decoder[T.Any] = Decoder(_dynamic, Builtin("_"))  #965 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #965 (line in Coconut source)


__all__ = [  #968 (line in Coconut source)
    "InvalidDecoder",  #969 (line in Coconut source)
    "ExtractError",  #970 (line in Coconut source)
    "TypeMismatch",  #971 (line in Coconut source)
    "ExtractionError",  #972 (line in Coconut source)
    "ExtractErrors",  #973 (line in Coconut source)
    "Extractor",  #974 (line in Coconut source)
    "extractError",  #975 (line in Coconut source)
    "typeError",  #976 (line in Coconut source)
    "Decoder",  #977 (line in Coconut source)
    "Encoder",  #978 (line in Coconut source)
    "accepts",  #979 (line in Coconut source)
    "bool_",  #980 (line in Coconut source)
    "natural",  #981 (line in Coconut source)
    "integer",  #982 (line in Coconut source)
    "int_",  #983 (line in Coconut source)
    "double",  #984 (line in Coconut source)
    "scientific",  #985 (line in Coconut source)
    "strictText",  #986 (line in Coconut source)
    "strictBytes",  #987 (line in Coconut source)
    "day",  #988 (line in Coconut source)
    "timeOfDay",  #989 (line in Coconut source)
    "timeZone",  #990 (line in Coconut source)
    "bounded",  #991 (line in Coconut source)
    "maybe_",  #992 (line in Coconut source)
    "list_",  #993 (line in Coconut source)
    "sequence",  #994 (line in Coconut source)
    "nonEmpty",  #995 (line in Coconut source)
    "setIgnoringDuplicates",  #996 (line in Coconut source)
    "setFromDistinctList",  #997 (line in Coconut source)
    "map_",  #998 (line in Coconut source)
    "pairFromMapEntry",  #999 (line in Coconut source)
    "pair",  #1000 (line in Coconut source)
    "unit",  #1001 (line in Coconut source)
    "localTime",  #1002 (line in Coconut source)
    "zonedTime",  #1003 (line in Coconut source)
    "utcTime",  #1004 (line in Coconut source)
    "function",  #1005 (line in Coconut source)
    "extracted",  #1006 (line in Coconut source)
    "RecordDecoder",  #1007 (line in Coconut source)
    "field",  #1008 (line in Coconut source)
    "record",  #1009 (line in Coconut source)
    "UnionDecoder",  #1010 (line in Coconut source)
    "constructor",  #1011 (line in Coconut source)
    "union_",  #1012 (line in Coconut source)
    "RecordEncoder",  #1013 (line in Coconut source)
    "encodeField",  #1014 (line in Coconut source)
    "encodeFieldWith",  #1015 (line in Coconut source)
    "recordEncoder",  #1016 (line in Coconut source)
    "UnionEncoder",  #1017 (line in Coconut source)
    "encodeConstructor",  #1018 (line in Coconut source)
    "encodeConstructorWith",  #1019 (line in Coconut source)
    "unionEncoder",  #1020 (line in Coconut source)
    "SingletonConstructors",  #1021 (line in Coconut source)
    "Bare",  #1022 (line in Coconut source)
    "Wrapped",  #1023 (line in Coconut source)
    "InterpretOptions",  #1024 (line in Coconut source)
    "defaultInterpretOptions",  #1025 (line in Coconut source)
    "auto",  #1026 (line in Coconut source)
    "inject",  #1027 (line in Coconut source)
    "genericAuto",  #1028 (line in Coconut source)
    "genericAutoWith",  #1029 (line in Coconut source)
    "genericToDhall",  #1030 (line in Coconut source)
    "genericToDhallWith",  #1031 (line in Coconut source)
    "dynamic"]  #1032 (line in Coconut source)
