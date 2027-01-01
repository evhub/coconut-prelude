#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x3e84fc3d

# Compiled with Coconut version 3.4.0-post_dev142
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
        raise _coconut.missing_package(_coconut_imp_err)  #25 (line in Coconut source)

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


class InvalidDecoder(_coconut.NamedTuple("InvalidDecoder", [("invalidDecoderExpected", 'Expr'), ("invalidDecoderExpression", 'Expr')])):  #101 (line in Coconut source)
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
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #101 (line in Coconut source)
    def __hash__(self):  #101 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #101 (line in Coconut source)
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

    def __str__(self) -> str:  #107 (line in Coconut source)
        return ("Error: Invalid Dhall.Decoder\n\nThe Decoder provided has the expected dhall type:\n\n"  #108 (line in Coconut source)
            + f"↳ {pretty(self.invalidDecoderExpected)}\n\n"  #109 (line in Coconut source)
            + "and it couldn't extract a value from the expression:\n\n"  #110 (line in Coconut source)
            + fr"↳ {pretty(self.invalidDecoderExpression)}")  #111 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('invalidDecoderExpected', 'invalidDecoderExpression'))  #107 (line in Coconut source)

class _coconut_union_ExtractError(_coconut.union_base):  #115 (line in Coconut source)
    """
    data ExtractError s a = TypeMismatch (InvalidDecoder s a) | ExtractError Text
    """  #118 (line in Coconut source)
    __slots__ = ()  #115 (line in Coconut source)
    if TYPE_CHECKING:  #115 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[TypeMismatch], _coconut.typing.Type[ExtractionError]], ...]]'  #115 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_ExtractError]]'  #115 (line in Coconut source)
    else:  #115 (line in Coconut source)
        _coconut_union_variants = ('TypeMismatch', 'ExtractionError')  #115 (line in Coconut source)

    def __str__(self: ExtractError) -> str:  # pyright: ignore[reportGeneralTypeIssues]  #123 (line in Coconut source)
        _coconut_case_match_to_0 = self  #124 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #125 (line in Coconut source)
        if TYPE_CHECKING:  #125 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #125 (line in Coconut source)
            _coconut_match_set_name_mismatch = _coconut.unmatched  #125 (line in Coconut source)
            mismatch = _coconut.unmatched  #125 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, TypeMismatch):  #125 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is TypeMismatch and _coconut.len(_coconut_case_match_to_0) == 1 else _coconut_match_data_fields(_coconut_case_match_to_0, TypeMismatch, 'TypeMismatch', 1)  #125 (line in Coconut source)
            if _coconut_match_temp_0 is not None:  #125 (line in Coconut source)
                _coconut_match_set_name_mismatch = _coconut_match_temp_0[0]  #125 (line in Coconut source)
                _coconut_case_match_check_0 = True  #125 (line in Coconut source)
        if _coconut_case_match_check_0:  #125 (line in Coconut source)
            mismatch = _coconut_match_set_name_mismatch  #125 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #125 (line in Coconut source)
            return str(mismatch)  #125 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #126 (line in Coconut source)
            if TYPE_CHECKING:  #126 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #126 (line in Coconut source)
                _coconut_match_set_name_message = _coconut.unmatched  #126 (line in Coconut source)
                message = _coconut.unmatched  #126 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, ExtractionError):  #126 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is ExtractionError and _coconut.len(_coconut_case_match_to_0) == 1 else _coconut_match_data_fields(_coconut_case_match_to_0, ExtractionError, 'ExtractionError', 1)  #126 (line in Coconut source)
                if _coconut_match_temp_1 is not None:  #126 (line in Coconut source)
                    _coconut_match_set_name_message = _coconut_match_temp_1[0]  #126 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #126 (line in Coconut source)
            if _coconut_case_match_check_0:  #126 (line in Coconut source)
                message = _coconut_match_set_name_message  #126 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #126 (line in Coconut source)
                return message  #126 (line in Coconut source)


        if _coconut_case_match_check_0 is False:  #124 (line in Coconut source)
            if TYPE_CHECKING:  #124 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #124 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_0, TypeMismatch) or _coconut.isinstance(_coconut_case_match_to_0, ExtractionError):  #124 (line in Coconut source)
                    _coconut.match_already_handled()  #124 (line in Coconut source)
                else:  #124 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_0)  #124 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_0)  #124 (line in Coconut source)

        raise _coconut_MatchError('match self:', _coconut_case_match_to_0)  #124 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #115 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_ExtractError = _coconut.class_named(_coconut_py_str('ExtractError'))(_coconut_union_ExtractError)  #115 (line in Coconut source)
class TypeMismatch(_coconut_union_ExtractError, _coconut.NamedTuple("TypeMismatch", [("mismatch", 'InvalidDecoder')]), _coconut.union_variant):  #119 (line in Coconut source)
    __slots__ = ()  #119 (line in Coconut source)
    _coconut_is_data = True  #119 (line in Coconut source)
    __match_args__ = ('mismatch',)  #119 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #119 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #119 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #119 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #119 (line in Coconut source)
    def __eq__(self, other):  #119 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #119 (line in Coconut source)
    def __hash__(self):  #119 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #119 (line in Coconut source)
    if not TYPE_CHECKING:  #119 (line in Coconut source)
        mismatch: InvalidDecoder  #119 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #119 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #119 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #119 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #119 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #119 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (mismatch,) = _coconut.data_field_getters(1)  #119 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #119 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('mismatch',))  #119 (line in Coconut source)
class ExtractionError(_coconut_union_ExtractError, _coconut.NamedTuple("ExtractionError", [("message", 'str')]), _coconut.union_variant):  #120 (line in Coconut source)
    __slots__ = ()  #120 (line in Coconut source)
    _coconut_is_data = True  #120 (line in Coconut source)
    __match_args__ = ('message',)  #120 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #120 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #120 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #120 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #120 (line in Coconut source)
    def __eq__(self, other):  #120 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #120 (line in Coconut source)
    def __hash__(self):  #120 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #120 (line in Coconut source)
    if not TYPE_CHECKING:  #120 (line in Coconut source)
        message: str  #120 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #120 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #120 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #120 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #120 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #120 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (message,) = _coconut.data_field_getters(1)  #120 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #120 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('message',))  #120 (line in Coconut source)

if TYPE_CHECKING:  #115 (line in Coconut source)
    ExtractError: _coconut.typing.TypeAlias = TypeMismatch | ExtractionError  #115 (line in Coconut source)
else:  #115 (line in Coconut source)
    _coconut_union_ExtractError.__union_variants__ = (TypeMismatch, ExtractionError)  #115 (line in Coconut source)
    _coconut_union_ExtractError.__union__ = _coconut_union_ExtractError  #115 (line in Coconut source)
    ExtractError = _coconut_union_ExtractError  #115 (line in Coconut source)

class ExtractErrors(Exception):  #129 (line in Coconut source)
    """
    type ExtractErrors s a = DhallErrors (ExtractError s a)
    -- everything that's wrong with an expression
    """  #133 (line in Coconut source)

    def __init__(self, errors: _coconut.typing.Sequence[ExtractError]):  #135 (line in Coconut source)
        super().__init__(errors)  #136 (line in Coconut source)
        self.errors = errors  # NOQA (exceptions have to be mutable)  #137 (line in Coconut source)


    def __str__(self) -> str:  #139 (line in Coconut source)
        return "\n\n".join(_coconut.map(str, self.errors))  #139 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #139 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #139 (line in Coconut source)

_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #142 (line in Coconut source)
if TYPE_CHECKING:  #142 (line in Coconut source)
    Extractor = _coconut.TypeAliasType("Extractor", 'Validation[_coconut.typing.Sequence[ExtractError], _coconut_typevar_A_0]', type_params=(_coconut_typevar_A_0,))  # type: _coconut.typing.TypeAlias  #142 (line in Coconut source)
else:  #142 (line in Coconut source)
    Extractor = _coconut_type_alias('Extractor', 'Validation[_coconut.typing.Sequence[ExtractError], _coconut_typevar_A_0]', _coconut.globals(), None, None, (_coconut_typevar_A_0,))  #142 (line in Coconut source)



@_coconut_tco  #145 (line in Coconut source)
def extractError(message: str) -> Extractor[T.Any]:  #145 (line in Coconut source)
    """
    extractError :: Text -> Extractor s a b
    """  #148 (line in Coconut source)
    return _coconut_tail_call_of(Failure)([ExtractionError(message),])  #149 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(extractError)  #145 (line in Coconut source)


@_coconut_tco  #152 (line in Coconut source)
def typeError(expected: Expr, actual: Expr) -> Extractor[T.Any]:  #152 (line in Coconut source)
    """
    typeError :: Expector (Expr s a) -> Expr s a -> Extractor s a b
    -- what a decoder gives for an expression that it doesn't expect
    """  #156 (line in Coconut source)
    return _coconut_tail_call_of(Failure)([TypeMismatch(InvalidDecoder(expected, actual)),])  #157 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(typeError)  #152 (line in Coconut source)


@_coconut_tco  #160 (line in Coconut source)
def _collected(results: _coconut.typing.Iterable[Extractor[T.Any]]) -> Extractor[T.List[T.Any]]:  #160 (line in Coconut source)
    """Every result, or every error."""  #161 (line in Coconut source)
    found = [*results,]  #162 (line in Coconut source)
    errors = [err for result in found if (isinstance)(result, Failure) for err in result.e]  #163 (line in Coconut source)
    if errors:  # type: ignore  #164 (line in Coconut source)
        return _coconut_tail_call_of(Failure)(errors)  # type: ignore  #164 (line in Coconut source)
    return _coconut_tail_call_of(Success)([result.a for result in found])  # type: ignore  #164 (line in Coconut source)


# Decoders and encoders:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_collected)  #160 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #170 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #177 (line in Coconut source)
if TYPE_CHECKING:  #170 (line in Coconut source)
    class _coconut_data_fields_Decoder(_coconut.typing.Tuple['_coconut.typing.Callable[[Expr], Extractor[_coconut_typevar_A_1]]', 'Expr'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_1]):  #170 (line in Coconut source)
        __match_args__ = ('extract', 'expected')  #170 (line in Coconut source)
        def __new__(cls, extract: '_coconut.typing.Callable[[Expr], Extractor[_coconut_typevar_A_1]]', expected: 'Expr'):  #170 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #170 (line in Coconut source)
        @_coconut.property  #170 (line in Coconut source)
        def extract(self) -> '_coconut.typing.Callable[[Expr], Extractor[_coconut_typevar_A_1]]':  #170 (line in Coconut source)
            raise _coconut.NotImplementedError()  #170 (line in Coconut source)
        @_coconut.property  #170 (line in Coconut source)
        def expected(self) -> 'Expr':  #170 (line in Coconut source)
            raise _coconut.NotImplementedError()  #170 (line in Coconut source)
else:  #170 (line in Coconut source)
    class _coconut_data_fields_Decoder(_coconut.NamedTuple("Decoder", [("extract", '_coconut.typing.Callable[[Expr], Extractor[_coconut_typevar_A_1]]'), ("expected", 'Expr')]), _coconut.typing.Generic[_coconut_typevar_A_1]):  #170 (line in Coconut source)
        __slots__ = ()  #170 (line in Coconut source)
class Decoder(_coconut_data_fields_Decoder[_coconut_typevar_A_1], _coconut.typing.Generic[_coconut_typevar_A_1]):  #170 (line in Coconut source)
    """
    data Decoder a = Decoder { extract :: Expr Src Void -> Extractor Src Void a, expected :: Expector (Expr Src Void) }
    -- how to get a value from an expression's normal form, and the type that
    --  the expression should have (where a ? between types is for either)
    """  #175 (line in Coconut source)

    __slots__ = ()  #170 (line in Coconut source)
    _coconut_is_data = True  #170 (line in Coconut source)
    __match_args__ = ('extract', 'expected')  #170 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #170 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #170 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #170 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #170 (line in Coconut source)
    def __eq__(self, other):  #170 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #170 (line in Coconut source)
    def __hash__(self):  #170 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #170 (line in Coconut source)
    if not TYPE_CHECKING:  #170 (line in Coconut source)
        extract: _coconut.typing.Callable[[Expr], Extractor[_coconut_typevar_A_1]]  #170 (line in Coconut source)
        expected: Expr  #170 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #170 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #170 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #170 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #170 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #170 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #170 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (extract, expected,) = _coconut.data_field_getters(2)  #170 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #170 (line in Coconut source)

    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_1], _coconut_typevar_B_0]) -> Decoder[_coconut_typevar_B_0]:  #177 (line in Coconut source)
        return Decoder(  #177 (line in Coconut source)
            _coconut_base_compose(self.extract, (_coconut.operator.methodcaller("__fmap__", func), 0, False)), self.expected)  #178 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('extract', 'expected'))  #177 (line in Coconut source)

_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #182 (line in Coconut source)
if TYPE_CHECKING:  #182 (line in Coconut source)
    class _coconut_data_fields_Encoder(_coconut.typing.Tuple['_coconut.typing.Callable[[_coconut_typevar_A_2], Expr]', 'Expr'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_2]):  #182 (line in Coconut source)
        __match_args__ = ('embed', 'declared')  #182 (line in Coconut source)
        def __new__(cls, embed: '_coconut.typing.Callable[[_coconut_typevar_A_2], Expr]', declared: 'Expr'):  #182 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #182 (line in Coconut source)
        @_coconut.property  #182 (line in Coconut source)
        def embed(self) -> '_coconut.typing.Callable[[_coconut_typevar_A_2], Expr]':  #182 (line in Coconut source)
            raise _coconut.NotImplementedError()  #182 (line in Coconut source)
        @_coconut.property  #182 (line in Coconut source)
        def declared(self) -> 'Expr':  #182 (line in Coconut source)
            raise _coconut.NotImplementedError()  #182 (line in Coconut source)
else:  #182 (line in Coconut source)
    class _coconut_data_fields_Encoder(_coconut.NamedTuple("Encoder", [("embed", '_coconut.typing.Callable[[_coconut_typevar_A_2], Expr]'), ("declared", 'Expr')]), _coconut.typing.Generic[_coconut_typevar_A_2]):  #182 (line in Coconut source)
        __slots__ = ()  #182 (line in Coconut source)
class Encoder(_coconut_data_fields_Encoder[_coconut_typevar_A_2], _coconut.typing.Generic[_coconut_typevar_A_2]):  #182 (line in Coconut source)
    """
    data Encoder a = Encoder { embed :: a -> Expr Src Void, declared :: Expr Src Void }
    -- how to write a value, and the type of the expression
    """  #186 (line in Coconut source)

    __slots__ = ()  #182 (line in Coconut source)
    _coconut_is_data = True  #182 (line in Coconut source)
    __match_args__ = ('embed', 'declared')  #182 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #182 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #182 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #182 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #182 (line in Coconut source)
    def __eq__(self, other):  #182 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #182 (line in Coconut source)
    def __hash__(self):  #182 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #182 (line in Coconut source)
    if not TYPE_CHECKING:  #182 (line in Coconut source)
        embed: _coconut.typing.Callable[[_coconut_typevar_A_2], Expr]  #182 (line in Coconut source)
        declared: Expr  #182 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #182 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #182 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #182 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #182 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #182 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #182 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (embed, declared,) = _coconut.data_field_getters(2)  #182 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #182 (line in Coconut source)

    def __contramap__(self, func: _coconut.typing.Callable[[T.Any], T.Any]) -> Encoder[T.Any]:  #188 (line in Coconut source)
        return Encoder(  #188 (line in Coconut source)
            _coconut_base_compose(func, (self.embed, 0, False)), self.declared)  #189 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('embed', 'declared'))  #188 (line in Coconut source)

@_coconut_tco  #193 (line in Coconut source)
def accepts(expected: Expr, actual: Expr) -> bool:  #193 (line in Coconut source)
    """Whether a type is one that a decoder expects."""  #194 (line in Coconut source)
    return _coconut_tail_call_of(_accepts)(alphaNormalize(expected), alphaNormalize(normalize(actual)))  #195 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(accepts)  #193 (line in Coconut source)


if TYPE_CHECKING:  #198 (line in Coconut source)
    @_coconut_tco  #198 (line in Coconut source)
    def _accepts(expected: Expr, actual: Expr) -> bool:  #198 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Builtin, 'Builtin', 1)  # type: _coconut_matched_fields  #200 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Op, 'Op', 3)  # type: _coconut_matched_fields  #201 (line in Coconut source)
        if _coconut.isinstance(expected, Builtin) and _coconut.bool():  #200 (line in Coconut source)
            _coconut_case_item_0 = _coconut.data_fields_tuple(_coconut.fields_of(Builtin)(expected))[0]  #200 (line in Coconut source)
            assert _coconut_case_item_0 == "_"  #200 (line in Coconut source)
            return True  #200 (line in Coconut source)
        if _coconut.isinstance(expected, Op) and _coconut.bool():  #201 (line in Coconut source)
            _coconut_case_item_1 = _coconut.data_fields_tuple(_coconut.fields_of(Op)(expected))[0]  #201 (line in Coconut source)
            assert _coconut_case_item_1 == "?"  #201 (line in Coconut source)
            left = _coconut.data_fields_tuple(_coconut.fields_of(Op)(expected))[1]  #201 (line in Coconut source)
            right = _coconut.data_fields_tuple(_coconut.fields_of(Op)(expected))[2]  #201 (line in Coconut source)
            return _accepts(left, actual) or _accepts(  #201 (line in Coconut source)
                right, actual)  #202 (line in Coconut source)
        return type(expected) is type(actual) and _outline(expected) == _outline(actual) and all(  #205 (line in Coconut source)
            map(_accepts, _parts(expected), _parts(actual)))  #206 (line in Coconut source)


else:  #198 (line in Coconut source)
    @_coconut_tco  #198 (line in Coconut source)
    @_coconut_match_params('0 expected, actual', {"expected": 'Expr', "actual": 'Expr', "return": 'bool'})  #198 (line in Coconut source)
    def _accepts(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #198 (line in Coconut source)

        while True:  #198 (line in Coconut source)
            _coconut_match_check_0 = False  # type: _coconut.bool  #198 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #198 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #198 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #198 (line in Coconut source)
            if not _coconut_match_check_0:  #200 (line in Coconut source)
                if _coconut_match_args_len == 2:  #200 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0]  #200 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_2, Builtin if TYPE_CHECKING or _coconut_type(Builtin) is _coconut_type else _coconut_checkable(Builtin)):  #200 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, Builtin, 'Builtin', 1)  # type: _coconut_matched_fields  #200 (line in Coconut source)
                        if (_coconut_match_temp_3 is not None) and (_coconut_match_temp_3[0] == "_"):  #200 (line in Coconut source)
                            if not _coconut_match_kwargs:  #200 (line in Coconut source)
                                _coconut_match_check_0 = True  #200 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #200 (line in Coconut source)
                            _coconut_match_check_0 = None  #200 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_2, Builtin, 'Builtin', 1, ())  #200 (line in Coconut source)
                if _coconut_match_check_0:  #200 (line in Coconut source)

                    return True  #200 (line in Coconut source)

            if not _coconut_match_check_0:  #201 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #201 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("actual" in _coconut_match_kwargs)):  #201 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0]  #201 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("actual")  #201 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_4, Op if TYPE_CHECKING or _coconut_type(Op) is _coconut_type else _coconut_checkable(Op)):  #201 (line in Coconut source)
                        _coconut_match_temp_6 = _coconut_match_fields(_coconut_match_temp_4, Op, 'Op', 3)  # type: _coconut_matched_fields  #201 (line in Coconut source)
                        _coconut_match_set_name_actual = _coconut_match_temp_5  #201 (line in Coconut source)
                        if (_coconut_match_temp_6 is not None) and (_coconut_match_temp_6[0] == "?"):  #201 (line in Coconut source)
                            _coconut_match_set_name_left = _coconut_match_temp_6[1]  #201 (line in Coconut source)
                            _coconut_match_set_name_right = _coconut_match_temp_6[2]  #201 (line in Coconut source)
                            if not _coconut_match_kwargs:  #201 (line in Coconut source)
                                _coconut_match_check_0 = True  #201 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_6 is None:  #201 (line in Coconut source)
                            _coconut_match_check_0 = None  #201 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_4, Op, 'Op', 3, ())  #201 (line in Coconut source)
                if _coconut_match_check_0:  #201 (line in Coconut source)
                    left = _coconut_match_set_name_left  #201 (line in Coconut source)
                    right = _coconut_match_set_name_right  #201 (line in Coconut source)
                    actual = _coconut_match_set_name_actual  #201 (line in Coconut source)

                    if TYPE_CHECKING:  #201 (line in Coconut source)
                        return _accepts(left, actual) or _accepts(  #201 (line in Coconut source)
                            right, actual)  #202 (line in Coconut source)
                    else:  #201 (line in Coconut source)
                        _coconut_tail_operand_0 = _accepts(left, actual)  #201 (line in Coconut source)
                        if _coconut_tail_operand_0:  #201 (line in Coconut source)
                            return _coconut_tail_operand_0  #201 (line in Coconut source)
                        try:  #201 (line in Coconut source)
                            _coconut_tre_check_0 = _accepts is _coconut_recursive_func_0  #201 (line in Coconut source)
                        except _coconut.NameError:  #201 (line in Coconut source)
                            _coconut_tre_check_0 = False  #201 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_tre_check_0:  #201 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = (right, actual,), {}  #201 (line in Coconut source)
                            continue  #201 (line in Coconut source)
                        else:  #201 (line in Coconut source)
                            return _coconut_tail_call_of(_accepts)(  #201 (line in Coconut source)
                                right, actual)  #202 (line in Coconut source)


            if not _coconut_match_check_0:  #204 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #204 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("expected" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("actual" in _coconut_match_kwargs)):  #204 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("expected")  #204 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("actual")  #204 (line in Coconut source)
                    _coconut_match_set_name_expected = _coconut_match_temp_7  #204 (line in Coconut source)
                    _coconut_match_set_name_actual = _coconut_match_temp_8  #204 (line in Coconut source)
                    if not _coconut_match_kwargs:  #204 (line in Coconut source)
                        _coconut_match_check_0 = True  #204 (line in Coconut source)
                if _coconut_match_check_0:  #204 (line in Coconut source)
                    expected = _coconut_match_set_name_expected  #204 (line in Coconut source)
                    actual = _coconut_match_set_name_actual  #204 (line in Coconut source)

                    return type(expected) is type(actual) and _outline(expected) == _outline(actual) and all(  #205 (line in Coconut source)
                        map(_accepts, _parts(expected), _parts(actual)))  #206 (line in Coconut source)



            if not _coconut_match_check_0:  #198 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _accepts', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #198 (line in Coconut source)
            return None  #198 (line in Coconut source)

    _coconut_recursive_func_0 = _accepts  #198 (line in Coconut source)



@_coconut_tco  #210 (line in Coconut source)
def _outline(e: Expr) -> Expr:  #210 (line in Coconut source)
    return _coconut_tail_call_of(overSubExpressions)(const(Const("Type")), e)  #210 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_outline)  #210 (line in Coconut source)


if TYPE_CHECKING:  #213 (line in Coconut source)
    @_coconut_tco  #213 (line in Coconut source)
    def _parts(e: Expr) -> _coconut.typing.Sequence[Expr]:  #213 (line in Coconut source)
        """What's in a type, in the order of its fields' names."""  #213 (line in Coconut source)

        _coconut_case_fields_2 = _coconut_match_fields(None, Record, 'Record', 1)  # type: _coconut_matched_fields  #216 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Union, 'Union', 1)  # type: _coconut_matched_fields  #217 (line in Coconut source)
        if _coconut.isinstance(e, Record):  #216 (line in Coconut source)
            _coconut_case_fields_4 = _coconut.data_fields_tuple(_coconut.fields_of(Record)(e))[0]  #216 (line in Coconut source)
            return [_coconut_case_fields_4[name] for name in sorted(_coconut_case_fields_4)]  #216 (line in Coconut source)
        if _coconut.isinstance(e, Union):  #217 (line in Coconut source)
            _coconut_case_fields_5 = _coconut.data_fields_tuple(_coconut.fields_of(Union)(e))[0]  #217 (line in Coconut source)
            return [tp for _, tp in sorted(_coconut_case_fields_5.items(), key=_coconut.operator.itemgetter((0))) if tp is not None]  #218 (line in Coconut source)
        return subExpressions(e)  #220 (line in Coconut source)


# Decoders of Dhall's own types:


else:  #213 (line in Coconut source)
    @_coconut_tco  #213 (line in Coconut source)
    @_coconut_match_params('0 e', {"e": 'Expr', "return": '_coconut.typing.Sequence[Expr]'})  #213 (line in Coconut source)
    def _parts(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #213 (line in Coconut source)
        """What's in a type, in the order of its fields' names."""  #213 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #213 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #213 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #213 (line in Coconut source)
        if not _coconut_match_check_1:  #216 (line in Coconut source)
            if _coconut_match_args_len == 1:  #216 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0]  #216 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_9, Record if TYPE_CHECKING or _coconut_type(Record) is _coconut_type else _coconut_checkable(Record)):  #216 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_fields(_coconut_match_temp_9, Record, 'Record', 1)  # type: _coconut_matched_fields  #216 (line in Coconut source)
                    if _coconut_match_temp_10 is not None:  #216 (line in Coconut source)
                        _coconut_match_set_name_fields = _coconut_match_temp_10[0]  #216 (line in Coconut source)
                        if not _coconut_match_kwargs:  #216 (line in Coconut source)
                            _coconut_match_check_1 = True  #216 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_10 is None:  #216 (line in Coconut source)
                        _coconut_match_check_1 = None  #216 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_9, Record, 'Record', 1, ())  #216 (line in Coconut source)
            if _coconut_match_check_1:  #216 (line in Coconut source)
                fields = _coconut_match_set_name_fields  #216 (line in Coconut source)

                return [fields[name] for name in sorted(fields)]  #216 (line in Coconut source)

        if not _coconut_match_check_1:  #217 (line in Coconut source)
            if _coconut_match_args_len == 1:  #217 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0]  #217 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_11, Union if TYPE_CHECKING or _coconut_type(Union) is _coconut_type else _coconut_checkable(Union)):  #217 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_fields(_coconut_match_temp_11, Union, 'Union', 1)  # type: _coconut_matched_fields  #217 (line in Coconut source)
                    if _coconut_match_temp_12 is not None:  #217 (line in Coconut source)
                        _coconut_match_set_name_fields = _coconut_match_temp_12[0]  #217 (line in Coconut source)
                        if not _coconut_match_kwargs:  #217 (line in Coconut source)
                            _coconut_match_check_1 = True  #217 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_12 is None:  #217 (line in Coconut source)
                        _coconut_match_check_1 = None  #217 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_11, Union, 'Union', 1, ())  #217 (line in Coconut source)
            if _coconut_match_check_1:  #217 (line in Coconut source)
                fields = _coconut_match_set_name_fields  #217 (line in Coconut source)

                return [tp for _, tp in sorted(fields.items(), key=_coconut.operator.itemgetter((0))) if tp is not None]  #218 (line in Coconut source)

        if not _coconut_match_check_1:  #220 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("e" in _coconut_match_kwargs)):  #220 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("e")  #220 (line in Coconut source)
                _coconut_match_set_name_e = _coconut_match_temp_13  #220 (line in Coconut source)
                if not _coconut_match_kwargs:  #220 (line in Coconut source)
                    _coconut_match_check_1 = True  #220 (line in Coconut source)
            if _coconut_match_check_1:  #220 (line in Coconut source)
                e = _coconut_match_set_name_e  #220 (line in Coconut source)

                return _coconut_tail_call_of(subExpressions)(e)  #220 (line in Coconut source)






        if not _coconut_match_check_1:  #213 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _parts', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #213 (line in Coconut source)




def _decoder_of(expected: Expr, func: _coconut.typing.Callable[[Expr], Maybe[T.Any]]) -> Decoder[T.Any]:  #226 (line in Coconut source)
    """A decoder from a function that gives Nothing for what isn't expected."""  #227 (line in Coconut source)
    return Decoder(lambda e: maybe(typeError(expected, e), Success, func(e)), expected)  #228 (line in Coconut source)


#: bool :: Decoder Bool
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_decoder_of)  #226 (line in Coconut source)


bool_: Decoder[bool] = _decoder_of(  #232 (line in Coconut source)
    D.Bool, lambda e: Just(e.value) if (isinstance)(e, BoolLit) else nothing)  #233 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #232 (line in Coconut source)

#: natural :: Decoder Natural
natural: Decoder[Natural] = _decoder_of(  #237 (line in Coconut source)
    D.Natural, lambda e: Just(Natural(e.value)) if (isinstance)(e, NaturalLit) else nothing)  #238 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #237 (line in Coconut source)

#: integer :: Decoder Integer
integer: Decoder[int] = _decoder_of(  #242 (line in Coconut source)
    D.Integer, lambda e: Just(e.value) if (isinstance)(e, IntegerLit) else nothing)  #243 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #242 (line in Coconut source)

#: either of them, which isn't from dhall
int_: Decoder[int] = _decoder_of(  #247 (line in Coconut source)
    Op("?", D.Natural, D.Integer),  #248 (line in Coconut source)
    lambda e: Just(e.value) if (isinstance)(e, (NaturalLit, IntegerLit)) else nothing)  #249 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #247 (line in Coconut source)

#: double :: Decoder Double
double: Decoder[float] = _decoder_of(  #253 (line in Coconut source)
    D.Double, lambda e: Just(e.value) if (isinstance)(e, DoubleLit) else nothing)  #254 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #253 (line in Coconut source)

#: scientific :: Decoder Scientific
scientific: Decoder[Scientific] = double.__fmap__(fromFloatDigits)  #258 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #258 (line in Coconut source)

#: strictText :: Decoder Text
strictText: Decoder[str] = _decoder_of(  #261 (line in Coconut source)
    D.Text, lambda e: Just(e.end) if (isinstance)(e, TextLit) and not e.chunks else nothing)  #262 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #261 (line in Coconut source)

#: strictBytes :: Decoder ByteString
strictBytes: Decoder[bytes] = _decoder_of(  #266 (line in Coconut source)
    D.Bytes, lambda e: Just(e.value) if (isinstance)(e, BytesLit) else nothing)  #267 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #266 (line in Coconut source)

#: day :: Decoder Day
day: Decoder[Day] = _decoder_of(  #271 (line in Coconut source)
    D.Date,  #272 (line in Coconut source)
    lambda e: Just(  #273 (line in Coconut source)
        fromGregorian(e.year, e.month, e.day)  #274 (line in Coconut source)
    ) if (isinstance)(e, DateLiteral) else nothing)  #275 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #271 (line in Coconut source)

#: timeOfDay :: Decoder TimeOfDay
timeOfDay: Decoder[TimeOfDay] = _decoder_of(D.Time, lambda e: (  #279 (line in Coconut source)
    Just(TimeOfDay(e.hour, e.minute, _seconds(e.second, e.fraction)))  #280 (line in Coconut source)
    if (isinstance)(e, TimeLiteral)  #281 (line in Coconut source)
    else nothing))  #282 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #279 (line in Coconut source)

#: timeZone :: Decoder TimeZone
timeZone: Decoder[TimeZone] = _decoder_of(  #286 (line in Coconut source)
    D.TimeZone,  #287 (line in Coconut source)
    lambda e: Just(TimeZone(e.minutes)) if (isinstance)(e, TimeZoneLiteral) else nothing)  #288 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #286 (line in Coconut source)


def _seconds(whole: int, fraction: str) -> T.Any:  #292 (line in Coconut source)
    return whole + _Fraction(f"0.{fraction}") if fraction.strip("0") else whole  #293 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_seconds)  #292 (line in Coconut source)


def bounded(tp: T.Any) -> Decoder[T.Any]:  #296 (line in Coconut source)
    """
    wordHelper :: (Bounded a, Integral a) => Text -> Decoder a
    -- a type of integers from Data.Int or Data.Word
    """  #300 (line in Coconut source)
    _coconut_where_low_0, _coconut_where_high_0 = tp.__minBound__(), tp.__maxBound__()  #302 (line in Coconut source)
    _coconut_where_either_error_0 = lambda result: andThen(result, lambda n: (  #303 (line in Coconut source)
        Success(tp(n)) if _coconut_where_low_0 <= n <=  #304 (line in Coconut source)
        _coconut_where_high_0 else extractError(  #305 (line in Coconut source)
            f"Error: {n} doesn't fit in {tp.__name__}, whose values are from {_coconut_where_low_0} to {_coconut_where_high_0}")))  #306 (line in Coconut source)


    return Decoder(_coconut_base_compose(int_.extract, (_coconut_where_either_error_0, 0, False)), int_.expected)  #301 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(bounded)  #296 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #311 (line in Coconut source)

@_coconut_tco  #312 (line in Coconut source)
def andThen(result: Extractor[_coconut_typevar_A_3], func: _coconut.typing.Callable[[_coconut_typevar_A_3], Extractor[T.Any]]) -> Extractor[T.Any]:  #311 (line in Coconut source)
    """What a function gives for a result, or the errors."""  #312 (line in Coconut source)
    _coconut_case_match_to_1 = result  #313 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #314 (line in Coconut source)
    if TYPE_CHECKING:  #314 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #314 (line in Coconut source)
        _coconut_match_set_name_x = _coconut.unmatched  #314 (line in Coconut source)
        x = _coconut.unmatched  #314 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Success if TYPE_CHECKING or _coconut_type(Success) is _coconut_type else _coconut_checkable(Success)):  #314 (line in Coconut source)
        _coconut_match_temp_14 = _coconut_match_fields(_coconut_case_match_to_1, Success, 'Success', 1)  # type: _coconut_matched_fields  #314 (line in Coconut source)
        if _coconut_match_temp_14 is not None:  #314 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_14[0]  #314 (line in Coconut source)
            _coconut_case_match_check_1 = True  #314 (line in Coconut source)
    if _coconut_case_match_check_1:  #314 (line in Coconut source)
        x = _coconut_match_set_name_x  #314 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #314 (line in Coconut source)
        return _coconut_tail_call_of(func)(x)  #314 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #315 (line in Coconut source)
        if TYPE_CHECKING:  #315 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #315 (line in Coconut source)
            _coconut_match_set_name_errors = _coconut.unmatched  #315 (line in Coconut source)
            errors = _coconut.unmatched  #315 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Failure if TYPE_CHECKING or _coconut_type(Failure) is _coconut_type else _coconut_checkable(Failure)):  #315 (line in Coconut source)
            _coconut_match_temp_15 = _coconut_match_fields(_coconut_case_match_to_1, Failure, 'Failure', 1)  # type: _coconut_matched_fields  #315 (line in Coconut source)
            if _coconut_match_temp_15 is not None:  #315 (line in Coconut source)
                _coconut_match_set_name_errors = _coconut_match_temp_15[0]  #315 (line in Coconut source)
                _coconut_case_match_check_1 = True  #315 (line in Coconut source)
        if _coconut_case_match_check_1:  #315 (line in Coconut source)
            errors = _coconut_match_set_name_errors  #315 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #315 (line in Coconut source)
            return _coconut_tail_call_of(Failure)(errors)  #315 (line in Coconut source)


    # Decoders of what's made from other types:


    if _coconut_case_match_check_1 is False:  #313 (line in Coconut source)
        if TYPE_CHECKING:  #313 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #313 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Success, 1)[0] or Success) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Failure, 1)[0] or Failure):  #313 (line in Coconut source)
                _coconut.match_already_handled()  #313 (line in Coconut source)
            else:  #313 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_1)  #313 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #313 (line in Coconut source)

    raise _coconut_MatchError('match result:', _coconut_case_match_to_1)  #313 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(andThen)  #311 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #321 (line in Coconut source)

def maybe_(decoder: Decoder[_coconut_typevar_A_4]) -> Decoder[Maybe[_coconut_typevar_A_4]]:  #321 (line in Coconut source)
    """
    maybe :: Decoder a -> Decoder (Maybe a)
    """  #324 (line in Coconut source)
    expected = App(D.Optional, decoder.expected)  #325 (line in Coconut source)

    if TYPE_CHECKING:  #327 (line in Coconut source)
        @_coconut_tco  #327 (line in Coconut source)
        def extract(e: Expr) -> Extractor[Maybe[_coconut_typevar_A_4]]:  #327 (line in Coconut source)

            _coconut_case_fields_6 = _coconut_match_fields(None, Some, 'Some', 1)  # type: _coconut_matched_fields  #329 (line in Coconut source)
            _coconut_case_fields_7 = _coconut_match_fields(None, App, 'App', 2)  # type: _coconut_matched_fields  #330 (line in Coconut source)
            _coconut_case_fields_8 = _coconut_match_fields(None, Builtin, 'Builtin', 1)  # type: _coconut_matched_fields  #330 (line in Coconut source)
            if _coconut.isinstance(e, Some):  #329 (line in Coconut source)
                x = _coconut.data_fields_tuple(_coconut.fields_of(Some)(e))[0]  #329 (line in Coconut source)
                return decoder.extract(x).__fmap__(Just)  #329 (line in Coconut source)
            if _coconut.isinstance(e, App) and _coconut.bool():  #330 (line in Coconut source)
                _coconut_case_item_2 = _coconut.data_fields_tuple(_coconut.fields_of(App)(e))[0]  #330 (line in Coconut source)
                assert _coconut.isinstance(_coconut_case_item_2, Builtin)  #330 (line in Coconut source)
                _coconut_case_item_3 = _coconut.data_fields_tuple(_coconut.fields_of(Builtin)(_coconut_case_item_2))[0]  #330 (line in Coconut source)
                assert _coconut_case_item_3 == "None"  #330 (line in Coconut source)
                return Success(nothing)  #330 (line in Coconut source)
            _coconut_case_e_0 = _coconut_sentinel  #331 (line in Coconut source)
            return typeError(expected, _coconut_case_e_0)  #331 (line in Coconut source)

    else:  #327 (line in Coconut source)
        @_coconut_tco  #327 (line in Coconut source)
        @_coconut_match_params('0 e', {"e": 'Expr', "return": 'Extractor[Maybe[_coconut_typevar_A_4]]'}, closure={"Expr": lambda: Expr, "Extractor": lambda: Extractor, "Maybe": lambda: Maybe, "_coconut_typevar_A_4": lambda: _coconut_typevar_A_4})  #327 (line in Coconut source)
        def extract(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #327 (line in Coconut source)

            _coconut_match_check_2 = False  # type: _coconut.bool  #327 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #327 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #327 (line in Coconut source)
            if not _coconut_match_check_2:  #329 (line in Coconut source)
                if _coconut_match_args_len == 1:  #329 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_args[0]  #329 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_16, Some if TYPE_CHECKING or _coconut_type(Some) is _coconut_type else _coconut_checkable(Some)):  #329 (line in Coconut source)
                        _coconut_match_temp_17 = _coconut_match_fields(_coconut_match_temp_16, Some, 'Some', 1)  # type: _coconut_matched_fields  #329 (line in Coconut source)
                        if _coconut_match_temp_17 is not None:  #329 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_17[0]  #329 (line in Coconut source)
                            if not _coconut_match_kwargs:  #329 (line in Coconut source)
                                _coconut_match_check_2 = True  #329 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_17 is None:  #329 (line in Coconut source)
                            _coconut_match_check_2 = None  #329 (line in Coconut source)
                            _coconut_match_left_out_2 = (_coconut_match_temp_16, Some, 'Some', 1, ())  #329 (line in Coconut source)
                if _coconut_match_check_2:  #329 (line in Coconut source)
                    x = _coconut_match_set_name_x  #329 (line in Coconut source)

                    return _coconut_tail_call_of(decoder.extract(x).__fmap__)(Just)  #329 (line in Coconut source)

            if not _coconut_match_check_2:  #330 (line in Coconut source)
                if _coconut_match_args_len == 1:  #330 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_args[0]  #330 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_18, App if TYPE_CHECKING or _coconut_type(App) is _coconut_type else _coconut_checkable(App)):  #330 (line in Coconut source)
                        _coconut_match_temp_19 = _coconut_match_fields(_coconut_match_temp_18, App, 'App', 2)  # type: _coconut_matched_fields  #330 (line in Coconut source)
                        if _coconut_match_temp_19 is not None:  #330 (line in Coconut source)
                            _coconut_match_temp_20 = _coconut_match_temp_19[0]  #330 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_20, Builtin if TYPE_CHECKING or _coconut_type(Builtin) is _coconut_type else _coconut_checkable(Builtin)):  #330 (line in Coconut source)
                                _coconut_match_temp_21 = _coconut_match_fields(_coconut_match_temp_20, Builtin, 'Builtin', 1)  # type: _coconut_matched_fields  #330 (line in Coconut source)
                                if (_coconut_match_temp_21 is not None) and (_coconut_match_temp_21[0] == "None"):  #330 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #330 (line in Coconut source)
                                        _coconut_match_check_2 = True  #330 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_21 is None:  #330 (line in Coconut source)
                                    _coconut_match_check_2 = None  #330 (line in Coconut source)
                                    _coconut_match_left_out_2 = (_coconut_match_temp_20, Builtin, 'Builtin', 1, ())  #330 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_19 is None:  #330 (line in Coconut source)
                            _coconut_match_check_2 = None  #330 (line in Coconut source)
                            _coconut_match_left_out_2 = (_coconut_match_temp_18, App, 'App', 2, ())  #330 (line in Coconut source)
                if _coconut_match_check_2:  #330 (line in Coconut source)

                    return _coconut_tail_call_of(Success)(nothing)  #330 (line in Coconut source)

            if not _coconut_match_check_2:  #331 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("e" in _coconut_match_kwargs)):  #331 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("e")  #331 (line in Coconut source)
                    _coconut_match_set_name_e = _coconut_match_temp_22  #331 (line in Coconut source)
                    if not _coconut_match_kwargs:  #331 (line in Coconut source)
                        _coconut_match_check_2 = True  #331 (line in Coconut source)
                if _coconut_match_check_2:  #331 (line in Coconut source)
                    e = _coconut_match_set_name_e  #331 (line in Coconut source)

                    return _coconut_tail_call_of(typeError)(expected, e)  #331 (line in Coconut source)


            if not _coconut_match_check_2:  #327 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def extract', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_2)  #327 (line in Coconut source)




    return Decoder(extract, expected)  #333 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maybe_)  #321 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #336 (line in Coconut source)

def list_(decoder: Decoder[_coconut_typevar_A_5]) -> Decoder[T.List[_coconut_typevar_A_5]]:  #336 (line in Coconut source)
    """
    list :: Decoder a -> Decoder [a]
    """  #339 (line in Coconut source)
    expected = App(D.List, decoder.expected)  #340 (line in Coconut source)
    return Decoder(  #341 (line in Coconut source)
        lambda e: _collected(  #342 (line in Coconut source)
            map(decoder.extract, e.items)  #343 (line in Coconut source)
        ) if (isinstance)(e, ListLit) else typeError(expected, e),  #344 (line in Coconut source)
        expected)  #345 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(list_)  #336 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #349 (line in Coconut source)

@_coconut_tco  #352 (line in Coconut source)
def sequence(decoder: Decoder[_coconut_typevar_A_6]) -> Decoder[Seq[_coconut_typevar_A_6]]:  #349 (line in Coconut source)
    """
    sequence :: Decoder a -> Decoder (Seq a)
    """  #352 (line in Coconut source)
    return _coconut_tail_call_of(list_(decoder).__fmap__)(lambda xs: Seq(*xs))  #353 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sequence)  #349 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #356 (line in Coconut source)

def nonEmpty(decoder: Decoder[_coconut_typevar_A_7]) -> Decoder[NonEmpty[_coconut_typevar_A_7]]:  #356 (line in Coconut source)
    """
    nonEmpty :: Decoder a -> Decoder (NonEmpty a)
    """  #359 (line in Coconut source)
    _coconut_where_whole_0 = list_(decoder)  #368 (line in Coconut source)


    return Decoder(  #360 (line in Coconut source)
        _coconut_base_compose(_coconut_where_whole_0.extract, (_coconut_complex_partial(andThen, {1: lambda xs: (  #361 (line in Coconut source)
            Success(NonEmpty(xs[0], xs[1:]))  #362 (line in Coconut source)
            if xs  #363 (line in Coconut source)
            else extractError("Error: a NonEmpty can't be an empty list"))}  #364 (line in Coconut source)
        , 2, ()), 0, False)),  #365 (line in Coconut source)
        _coconut_where_whole_0.expected)  #366 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(nonEmpty)  #356 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #371 (line in Coconut source)

@_coconut_tco  #374 (line in Coconut source)
def setIgnoringDuplicates(decoder: Decoder[_coconut_typevar_A_8]) -> Decoder[T.FrozenSet[_coconut_typevar_A_8]]:  #371 (line in Coconut source)
    """
    setIgnoringDuplicates :: Ord a => Decoder a -> Decoder (Set a)
    """  #374 (line in Coconut source)
    return _coconut_tail_call_of(list_(decoder).__fmap__)(frozenset)  #375 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setIgnoringDuplicates)  #371 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #378 (line in Coconut source)

def setFromDistinctList(decoder: Decoder[_coconut_typevar_A_9]) -> Decoder[T.FrozenSet[_coconut_typevar_A_9]]:  #378 (line in Coconut source)
    """
    setFromDistinctList :: (Ord a, Show a) => Decoder a -> Decoder (Set a)
    -- with an error if there's something in the list twice
    """  #382 (line in Coconut source)
    _coconut_where_whole_1 = list_(decoder)  #392 (line in Coconut source)


    return Decoder(  #383 (line in Coconut source)
        _coconut_base_compose(_coconut_where_whole_1.extract, (_coconut_complex_partial(andThen, {1: lambda xs: (  #384 (line in Coconut source)
            Success(frozenset(xs)) if len(frozenset(xs)) == len(xs)  #385 (line in Coconut source)
            else extractError(  #386 (line in Coconut source)
                f"Error: duplicate elements in a set: {', '.join(sorted({repr(x) for x in xs if xs.count(x) > 1}))}"))}  #387 (line in Coconut source)
        , 2, ()), 0, False)),  #389 (line in Coconut source)
        _coconut_where_whole_1.expected)  #390 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(setFromDistinctList)  #378 (line in Coconut source)


_coconut_typevar_K_0 = _coconut.typing.TypeVar("_coconut_typevar_K_0", infer_variance=True)  #395 (line in Coconut source)
_coconut_typevar_V_0 = _coconut.typing.TypeVar("_coconut_typevar_V_0", infer_variance=True)  #395 (line in Coconut source)

@_coconut_tco  #399 (line in Coconut source)
def map_(keys: Decoder[_coconut_typevar_K_0], values: Decoder[_coconut_typevar_V_0]) -> Decoder[T.Mapping[_coconut_typevar_K_0, _coconut_typevar_V_0]]:  #395 (line in Coconut source)
    """
    map :: Ord k => Decoder k -> Decoder v -> Decoder (Map k v)
    -- from a list of records of a mapKey and a mapValue, as toMap gives
    """  #399 (line in Coconut source)
    return _coconut_tail_call_of(list_(pairFromMapEntry(keys, values)).__fmap__)(lambda entries: frozendict(entries))  #400 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(map_)  #395 (line in Coconut source)


_coconut_typevar_K_1 = _coconut.typing.TypeVar("_coconut_typevar_K_1", infer_variance=True)  #403 (line in Coconut source)
_coconut_typevar_V_1 = _coconut.typing.TypeVar("_coconut_typevar_V_1", infer_variance=True)  #403 (line in Coconut source)

@_coconut_tco  #406 (line in Coconut source)
def pairFromMapEntry(key: Decoder[_coconut_typevar_K_1], value: Decoder[_coconut_typevar_V_1]) -> Decoder[(_coconut.typing.Tuple[_coconut_typevar_K_1, _coconut_typevar_V_1])]:  #403 (line in Coconut source)
    """
    pairFromMapEntry :: Decoder k -> Decoder v -> Decoder (k, v)
    """  #406 (line in Coconut source)
    return _coconut_tail_call_of(fields)({"mapKey": key, "mapValue": value}, tuple)  #407 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pairFromMapEntry)  #403 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #410 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #410 (line in Coconut source)

@_coconut_tco  #413 (line in Coconut source)
def pair(first: Decoder[_coconut_typevar_A_10], second: Decoder[_coconut_typevar_B_1]) -> Decoder[(_coconut.typing.Tuple[_coconut_typevar_A_10, _coconut_typevar_B_1])]:  #410 (line in Coconut source)
    """
    pair :: Decoder a -> Decoder b -> Decoder (a, b)
    """  #413 (line in Coconut source)
    return _coconut_tail_call_of(fields)({"_1": first, "_2": second}, tuple)  #414 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pair)  #410 (line in Coconut source)


def fields(  #417 (line in Coconut source)
    decoders: T.Mapping[str, Decoder[T.Any]],  #418 (line in Coconut source)
    make: _coconut.typing.Callable[[T.List[T.Any]], T.Any]  #419 (line in Coconut source)
    ) -> Decoder[T.Any]:  #420 (line in Coconut source)
    """A decoder of a record, from a decoder for each field, and a function of all of the values."""  #421 (line in Coconut source)
    expected = Record({name: decoders[name].expected for name in sorted(decoders)})  #422 (line in Coconut source)
    return Decoder(  #423 (line in Coconut source)
        lambda e: (  #424 (line in Coconut source)
            _collected(  #425 (line in Coconut source)
                (decoder.extract(e.fields[name]) for name, decoder in decoders.items())  #426 (line in Coconut source)
            ).__fmap__(make)  #427 (line in Coconut source)
            if (isinstance)(e, RecordLit) and e.fields.keys() == decoders.keys() else typeError(  #428 (line in Coconut source)
                expected, e)),  #429 (line in Coconut source)
        expected)  #432 (line in Coconut source)


#: unit :: Decoder ()
if not TYPE_CHECKING: _coconut_lazy_annotate_def(fields)  #417 (line in Coconut source)


unit: Decoder[(_coconut.typing.Tuple[()])] = fields({}, tuple)  #437 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #437 (line in Coconut source)

#: localTime :: Decoder LocalTime
localTime: Decoder[LocalTime] = fields(  #440 (line in Coconut source)
    {"date": day, "time": timeOfDay}, lambda xs: LocalTime(*xs))  #441 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #440 (line in Coconut source)

#: zonedTime :: Decoder ZonedTime
if TYPE_CHECKING:  #445 (line in Coconut source)
    _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(ZonedTime(LocalTime(date, time), zone)) for [date, time, zone] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #447 (line in Coconut source)
else:  #445 (line in Coconut source)
    @_coconut_tco  #445 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #445 (line in Coconut source)
    def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #445 (line in Coconut source)
        if TYPE_CHECKING:  #445 (line in Coconut source)
            _coconut_match_set_name_date = _coconut.unmatched  #445 (line in Coconut source)
            _coconut_match_set_name_time = _coconut.unmatched  #445 (line in Coconut source)
            _coconut_match_set_name_zone = _coconut.unmatched  #445 (line in Coconut source)
            date = _coconut.unmatched  #447 (line in Coconut source)
            time = _coconut.unmatched  #447 (line in Coconut source)
            zone = _coconut.unmatched  #447 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #445 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #445 (line in Coconut source)
        if not (_coconut_match_args_len == 1):  #445 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ([date, time, zone])', _coconut_match_args, _coconut_match_kwargs)  #445 (line in Coconut source)
        _coconut_match_temp_23 = _coconut_match_args[0]  #445 (line in Coconut source)
        if not (((_coconut.isinstance(_coconut_match_temp_23, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_23, _coconut.list) or _coconut.isinstance(_coconut_match_temp_23, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_23, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_23) == 3)):  #445 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ([date, time, zone])', _coconut_match_args, _coconut_match_kwargs)  #445 (line in Coconut source)
        _coconut_match_set_name_date = _coconut_match_temp_23[0]  #445 (line in Coconut source)
        _coconut_match_set_name_time = _coconut_match_temp_23[1]  #445 (line in Coconut source)
        _coconut_match_set_name_zone = _coconut_match_temp_23[2]  #445 (line in Coconut source)
        if _coconut_match_kwargs:  #445 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ([date, time, zone])', _coconut_match_args, _coconut_match_kwargs)  #445 (line in Coconut source)
        date = _coconut_match_set_name_date  #445 (line in Coconut source)
        time = _coconut_match_set_name_time  #445 (line in Coconut source)
        zone = _coconut_match_set_name_zone  #445 (line in Coconut source)
        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_23, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_23, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_23, _coconut.str_like_types)):  #445 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ([date, time, zone])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #445 (line in Coconut source)
        return _coconut_tail_call_of(ZonedTime)(LocalTime(date, time), zone)  #447 (line in Coconut source)

zonedTime: Decoder[ZonedTime] = fields(  #445 (line in Coconut source)
    {"date": day, "time": timeOfDay, "timeZone": timeZone},  #446 (line in Coconut source)
    (((lambda _coconut_lambda_arg_0: ([(ZonedTime(LocalTime(date, time), zone)) for [date, time, zone] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)))  #447 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #445 (line in Coconut source)

#: utcTime :: Decoder UTCTime
utcTime: Decoder[UTCTime] = zonedTime.__fmap__(zonedTimeToUTC)  #451 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #451 (line in Coconut source)


def alternatives(decoders: T.Mapping[str, _coconut.typing.Optional[Decoder[T.Any]]]) -> Decoder[T.Any]:  #454 (line in Coconut source)
    """A decoder of a union: each alternative's value, or its name if it doesn't have one."""  #455 (line in Coconut source)
    expected = Union({name: decoder.expected if decoder is not None else None for name, decoder in sorted(  #456 (line in Coconut source)
        decoders.items(), key=_coconut.operator.itemgetter((0)))})  #457 (line in Coconut source)

    if TYPE_CHECKING:  #460 (line in Coconut source)
        @_coconut_tco  #460 (line in Coconut source)
        def extract(e: Expr) -> Extractor[T.Any]:  #460 (line in Coconut source)

            _coconut_case_fields_9 = _coconut_match_fields(None, Field, 'Field', 2)  # type: _coconut_matched_fields  #462 (line in Coconut source)
            _coconut_case_fields_10 = _coconut_match_fields(None, Union, 'Union', 1)  # type: _coconut_matched_fields  #462 (line in Coconut source)
            _coconut_case_fields_11 = _coconut_match_fields(None, App, 'App', 2)  # type: _coconut_matched_fields  #463 (line in Coconut source)
            _coconut_case_fields_12 = _coconut_match_fields(None, Field, 'Field', 2)  # type: _coconut_matched_fields  #463 (line in Coconut source)
            _coconut_case_fields_13 = _coconut_match_fields(None, Union, 'Union', 1)  # type: _coconut_matched_fields  #463 (line in Coconut source)
            if _coconut.isinstance(e, Field) and _coconut.bool():  #462 (line in Coconut source)
                _coconut_case_item_4 = _coconut.data_fields_tuple(_coconut.fields_of(Field)(e))[0]  #462 (line in Coconut source)
                assert _coconut.isinstance(_coconut_case_item_4, Union)  #462 (line in Coconut source)
                _coconut_case_name_0 = _coconut.data_fields_tuple(_coconut.fields_of(Field)(e))[1]  #462 (line in Coconut source)
                if decoders.get(_coconut_case_name_0, 0) is None:  #462 (line in Coconut source)
                    return Success(_coconut_case_name_0)  #462 (line in Coconut source)
            if _coconut.isinstance(e, App) and _coconut.bool():  #464 (line in Coconut source)
                x = _coconut_sentinel  #463 (line in Coconut source)
                _coconut_case_item_5 = _coconut.data_fields_tuple(_coconut.fields_of(App)(e))[0]  #464 (line in Coconut source)
                assert _coconut.isinstance(_coconut_case_item_5, Field)  #464 (line in Coconut source)
                _coconut_case_item_6 = _coconut.data_fields_tuple(_coconut.fields_of(Field)(_coconut_case_item_5))[0]  #464 (line in Coconut source)
                assert _coconut.isinstance(_coconut_case_item_6, Union)  #464 (line in Coconut source)
                _coconut_case_name_1 = _coconut.data_fields_tuple(_coconut.fields_of(Field)(_coconut_case_item_5))[1]  #464 (line in Coconut source)
                if decoders.get(_coconut_case_name_1) is not None:  #465 (line in Coconut source)
                    return T.cast(Decoder, decoders[_coconut_case_name_1]).extract(x)  #466 (line in Coconut source)
            return typeError(expected, e)  #467 (line in Coconut source)

    else:  #460 (line in Coconut source)
        @_coconut_tco  #460 (line in Coconut source)
        @_coconut_match_params('0 e', {"e": 'Expr', "return": 'Extractor[T.Any]'}, closure={"Expr": lambda: Expr, "Extractor": lambda: Extractor, "T": lambda: T})  #460 (line in Coconut source)
        def extract(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #460 (line in Coconut source)

            _coconut_match_check_3 = False  # type: _coconut.bool  #460 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #460 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #460 (line in Coconut source)
            if not _coconut_match_check_3:  #462 (line in Coconut source)
                if _coconut_match_args_len == 1:  #462 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_args[0]  #462 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_24, Field if TYPE_CHECKING or _coconut_type(Field) is _coconut_type else _coconut_checkable(Field)):  #462 (line in Coconut source)
                        _coconut_match_temp_25 = _coconut_match_fields(_coconut_match_temp_24, Field, 'Field', 2)  # type: _coconut_matched_fields  #462 (line in Coconut source)
                        if _coconut_match_temp_25 is not None:  #462 (line in Coconut source)
                            _coconut_match_temp_26 = _coconut_match_temp_25[0]  #462 (line in Coconut source)
                            _coconut_match_set_name_name = _coconut_match_temp_25[1]  #462 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_26, Union if TYPE_CHECKING or _coconut_type(Union) is _coconut_type else _coconut_checkable(Union)):  #462 (line in Coconut source)
                                _coconut_match_temp_27 = _coconut_match_fields(_coconut_match_temp_26, Union, 'Union', 1)  # type: _coconut_matched_fields  #462 (line in Coconut source)
                                if _coconut_match_temp_27 is not None:  #462 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #462 (line in Coconut source)
                                        _coconut_match_check_3 = True  #462 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_27 is None:  #462 (line in Coconut source)
                                    _coconut_match_check_3 = None  #462 (line in Coconut source)
                                    _coconut_match_left_out_3 = (_coconut_match_temp_26, Union, 'Union', 1, ())  #462 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_25 is None:  #462 (line in Coconut source)
                            _coconut_match_check_3 = None  #462 (line in Coconut source)
                            _coconut_match_left_out_3 = (_coconut_match_temp_24, Field, 'Field', 2, ())  #462 (line in Coconut source)
                if _coconut_match_check_3:  #462 (line in Coconut source)
                    name = _coconut_match_set_name_name  #462 (line in Coconut source)
                    if decoders.get(name, 0) is None:  #462 (line in Coconut source)

                        return _coconut_tail_call_of(Success)(name)  #462 (line in Coconut source)
                    else:  #462 (line in Coconut source)
                        _coconut_match_check_3 = False  #462 (line in Coconut source)

            if not _coconut_match_check_3:  #463 (line in Coconut source)
                if _coconut_match_args_len == 1:  #463 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_args[0]  #463 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_28, App if TYPE_CHECKING or _coconut_type(  #463 (line in Coconut source)
                        App) is _coconut_type else _coconut_checkable(App)):  #464 (line in Coconut source)
                        _coconut_match_temp_29 = _coconut_match_fields(_coconut_match_temp_28, App, 'App', 2)  # type: _coconut_matched_fields  #463 (line in Coconut source)
                        if _coconut_match_temp_29 is not None:  #463 (line in Coconut source)
                            _coconut_match_temp_30 = _coconut_match_temp_29[0]  #463 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_29[1]  #463 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_30, Field if TYPE_CHECKING or _coconut_type(Field) is _coconut_type else _coconut_checkable(Field)):  #463 (line in Coconut source)
                                _coconut_match_temp_31 = _coconut_match_fields(_coconut_match_temp_30, Field, 'Field', 2)  # type: _coconut_matched_fields  #463 (line in Coconut source)
                                if _coconut_match_temp_31 is not None:  #463 (line in Coconut source)
                                    _coconut_match_temp_32 = _coconut_match_temp_31[0]  #463 (line in Coconut source)
                                    _coconut_match_set_name_name = _coconut_match_temp_31[1]  #463 (line in Coconut source)
                                    if _coconut.isinstance(_coconut_match_temp_32, Union if TYPE_CHECKING or _coconut_type(Union) is _coconut_type else _coconut_checkable(Union)):  #463 (line in Coconut source)
                                        _coconut_match_temp_33 = _coconut_match_fields(_coconut_match_temp_32, Union, 'Union', 1)  # type: _coconut_matched_fields  #463 (line in Coconut source)
                                        if _coconut_match_temp_33 is not None:  #463 (line in Coconut source)
                                            if not _coconut_match_kwargs:  #463 (line in Coconut source)
                                                _coconut_match_check_3 = True  #463 (line in Coconut source)
                                        elif not TYPE_CHECKING and _coconut_match_temp_33 is None:  #463 (line in Coconut source)
                                            _coconut_match_check_3 = None  #463 (line in Coconut source)
                                            _coconut_match_left_out_3 = (_coconut_match_temp_32, Union, 'Union', 1, ())  #463 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_31 is None:  #463 (line in Coconut source)
                                    _coconut_match_check_3 = None  #463 (line in Coconut source)
                                    _coconut_match_left_out_3 = (_coconut_match_temp_30, Field, 'Field', 2, ())  #463 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_29 is None:  #463 (line in Coconut source)
                            _coconut_match_check_3 = None  #463 (line in Coconut source)
                            _coconut_match_left_out_3 = (_coconut_match_temp_28, App, 'App', 2, ())  #463 (line in Coconut source)
                if _coconut_match_check_3:  #463 (line in Coconut source)
                    name = _coconut_match_set_name_name  #463 (line in Coconut source)
                    x = _coconut_match_set_name_x  #463 (line in Coconut source)
                    if decoders.get(name) is not None:  #465 (line in Coconut source)

                        return T.cast(Decoder, decoders[name]).extract(x)  #466 (line in Coconut source)
                    else:  #465 (line in Coconut source)
                        _coconut_match_check_3 = False  #463 (line in Coconut source)

            if not _coconut_match_check_3:  #467 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("e" in _coconut_match_kwargs)):  #467 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("e")  #467 (line in Coconut source)
                    _coconut_match_set_name_e = _coconut_match_temp_34  #467 (line in Coconut source)
                    if not _coconut_match_kwargs:  #467 (line in Coconut source)
                        _coconut_match_check_3 = True  #467 (line in Coconut source)
                if _coconut_match_check_3:  #467 (line in Coconut source)
                    e = _coconut_match_set_name_e  #467 (line in Coconut source)

                    return _coconut_tail_call_of(typeError)(expected, e)  #467 (line in Coconut source)


            if not _coconut_match_check_3:  #460 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def extract', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_3 is None and _coconut_match_left_out_3)  #460 (line in Coconut source)




    return Decoder(extract, expected)  #469 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(alternatives)  #454 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #472 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #472 (line in Coconut source)

def function(  #472 (line in Coconut source)
    encoder: Encoder[_coconut_typevar_A_11],  #473 (line in Coconut source)
    argument: Expr,  #474 (line in Coconut source)
    decoder: Decoder[_coconut_typevar_B_2]  #475 (line in Coconut source)
    ) -> Decoder[_coconut.typing.Callable[[_coconut_typevar_A_11], _coconut_typevar_B_2]]:  #476 (line in Coconut source)
    """
    function :: Encoder a -> Decoder b -> Decoder (a -> b)
    -- argument is the type that the function can take, which for an int isn't
    --  only the one that it's written as
    """  #481 (line in Coconut source)
    return Decoder(  #482 (line in Coconut source)
        lambda e: Success(lambda x: _applied(decoder, e, encoder.embed(x))),  #483 (line in Coconut source)
        Pi("_", argument, decoder.expected))  #484 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(function)  #472 (line in Coconut source)


@_coconut_tco  #488 (line in Coconut source)
def _applied(decoder: Decoder[T.Any], func: Expr, x: Expr) -> T.Any:  #488 (line in Coconut source)
    _coconut_case_match_to_2 = typeOf(func)  #489 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #490 (line in Coconut source)
    if TYPE_CHECKING:  #490 (line in Coconut source)
        _coconut_match_set_name_tp = _coconut.unmatched  #490 (line in Coconut source)
        tp = _coconut.unmatched  #490 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_2, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #490 (line in Coconut source)
        _coconut_match_temp_35 = _coconut_match_fields(_coconut_case_match_to_2, Right, 'Right', 1)  # type: _coconut_matched_fields  #490 (line in Coconut source)
        if _coconut_match_temp_35 is not None:  #490 (line in Coconut source)
            _coconut_match_temp_36 = _coconut_match_temp_35[0]  #490 (line in Coconut source)
            if _coconut.isinstance(_coconut_match_temp_36, Pi if TYPE_CHECKING or _coconut_type(Pi) is _coconut_type else _coconut_checkable(Pi)):  #490 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_fields(_coconut_match_temp_36, Pi, 'Pi', 3)  # type: _coconut_matched_fields  #490 (line in Coconut source)
                if _coconut_match_temp_37 is not None:  #490 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_match_temp_37[1]  #490 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #490 (line in Coconut source)
    if _coconut_case_match_check_2:  #490 (line in Coconut source)
        tp = _coconut_match_set_name_tp  #490 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #490 (line in Coconut source)
        return _coconut_tail_call_of(extracted)(  #490 (line in Coconut source)
            decoder, normalize(App(func, _fitted(tp, x))))  #491 (line in Coconut source)
    return _coconut_tail_call_of(extracted)(decoder, normalize(App(func, x)))  #493 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_applied)  #488 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #496 (line in Coconut source)

def extracted(decoder: Decoder[_coconut_typevar_A_12], e: Expr) -> _coconut_typevar_A_12:  #496 (line in Coconut source)
    """What a decoder gets from an expression, or an ExtractErrors."""  #497 (line in Coconut source)
    _coconut_case_match_to_3 = decoder.extract(e)  #498 (line in Coconut source)
    _coconut_case_match_check_3 = False  # type: _coconut.bool  #499 (line in Coconut source)
    if TYPE_CHECKING:  #499 (line in Coconut source)
        _coconut_case_match_to_3_orig = _coconut_case_match_to_3  #499 (line in Coconut source)
        _coconut_match_set_name_x = _coconut.unmatched  #499 (line in Coconut source)
        x = _coconut.unmatched  #499 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_3, Success if TYPE_CHECKING or _coconut_type(Success) is _coconut_type else _coconut_checkable(Success)):  #499 (line in Coconut source)
        _coconut_match_temp_38 = _coconut_match_fields(_coconut_case_match_to_3, Success, 'Success', 1)  # type: _coconut_matched_fields  #499 (line in Coconut source)
        if _coconut_match_temp_38 is not None:  #499 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_38[0]  #499 (line in Coconut source)
            _coconut_case_match_check_3 = True  #499 (line in Coconut source)
    if _coconut_case_match_check_3:  #499 (line in Coconut source)
        x = _coconut_match_set_name_x  #499 (line in Coconut source)
    if _coconut_case_match_check_3 is True:  #499 (line in Coconut source)
        return x  #500 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #501 (line in Coconut source)
        if TYPE_CHECKING:  #501 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #501 (line in Coconut source)
            _coconut_match_set_name_errors = _coconut.unmatched  #501 (line in Coconut source)
            errors = _coconut.unmatched  #501 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_3, Failure if TYPE_CHECKING or _coconut_type(Failure) is _coconut_type else _coconut_checkable(Failure)):  #501 (line in Coconut source)
            _coconut_match_temp_39 = _coconut_match_fields(_coconut_case_match_to_3, Failure, 'Failure', 1)  # type: _coconut_matched_fields  #501 (line in Coconut source)
            if _coconut_match_temp_39 is not None:  #501 (line in Coconut source)
                _coconut_match_set_name_errors = _coconut_match_temp_39[0]  #501 (line in Coconut source)
                _coconut_case_match_check_3 = True  #501 (line in Coconut source)
        if _coconut_case_match_check_3:  #501 (line in Coconut source)
            errors = _coconut_match_set_name_errors  #501 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #501 (line in Coconut source)
            raise ExtractErrors(errors)  #502 (line in Coconut source)


    if _coconut_case_match_check_3 is False:  #498 (line in Coconut source)
        if TYPE_CHECKING:  #498 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #498 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_3, _coconut.unhandled_data_type(Success, 1)[0] or Success) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.unhandled_data_type(Failure, 1)[0] or Failure):  #498 (line in Coconut source)
                _coconut.match_already_handled()  #498 (line in Coconut source)
            else:  #498 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_3)  #498 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_3)  #498 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(extracted)  #496 (line in Coconut source)


if TYPE_CHECKING:  #505 (line in Coconut source)
    @_coconut_tco  #505 (line in Coconut source)
    def _fitted(tp: Expr, e: Expr) -> Expr:  #505 (line in Coconut source)
        """An expression with Naturals for its Integers, where its type has them."""  #505 (line in Coconut source)

        _coconut_case_fields_14 = _coconut_match_fields(None, Builtin, 'Builtin', 1)  # type: _coconut_matched_fields  #508 (line in Coconut source)
        _coconut_case_fields_15 = _coconut_match_fields(None, IntegerLit, 'IntegerLit', 1)  # type: _coconut_matched_fields  #508 (line in Coconut source)
        _coconut_case_fields_16 = _coconut_match_fields(None, App, 'App', 2)  # type: _coconut_matched_fields  #512 (line in Coconut source)
        _coconut_case_fields_17 = _coconut_match_fields(None, Builtin, 'Builtin', 1)  # type: _coconut_matched_fields  #512 (line in Coconut source)
        _coconut_case_fields_18 = _coconut_match_fields(None, ListLit, 'ListLit', 2)  # type: _coconut_matched_fields  #512 (line in Coconut source)
        _coconut_case_fields_19 = _coconut_match_fields(None, App, 'App', 2)  # type: _coconut_matched_fields  #515 (line in Coconut source)
        _coconut_case_fields_20 = _coconut_match_fields(None, Builtin, 'Builtin', 1)  # type: _coconut_matched_fields  #515 (line in Coconut source)
        _coconut_case_fields_21 = _coconut_match_fields(None, ListLit, 'ListLit', 2)  # type: _coconut_matched_fields  #515 (line in Coconut source)
        _coconut_case_fields_22 = _coconut_match_fields(None, App, 'App', 2)  # type: _coconut_matched_fields  #516 (line in Coconut source)
        _coconut_case_fields_23 = _coconut_match_fields(None, Builtin, 'Builtin', 1)  # type: _coconut_matched_fields  #516 (line in Coconut source)
        _coconut_case_fields_24 = _coconut_match_fields(None, Some, 'Some', 1)  # type: _coconut_matched_fields  #516 (line in Coconut source)
        _coconut_case_fields_25 = _coconut_match_fields(None, App, 'App', 2)  # type: _coconut_matched_fields  #517 (line in Coconut source)
        _coconut_case_fields_26 = _coconut_match_fields(None, Builtin, 'Builtin', 1)  # type: _coconut_matched_fields  #517 (line in Coconut source)
        _coconut_case_fields_27 = _coconut_match_fields(None, Record, 'Record', 1)  # type: _coconut_matched_fields  #518 (line in Coconut source)
        _coconut_case_fields_28 = _coconut_match_fields(None, RecordLit, 'RecordLit', 1)  # type: _coconut_matched_fields  #518 (line in Coconut source)
        _coconut_case_fields_29 = _coconut_match_fields(None, Union, 'Union', 1)  # type: _coconut_matched_fields  #521 (line in Coconut source)
        _coconut_case_fields_30 = _coconut_match_fields(None, App, 'App', 2)  # type: _coconut_matched_fields  #521 (line in Coconut source)
        _coconut_case_fields_31 = _coconut_match_fields(None, Field, 'Field', 2)  # type: _coconut_matched_fields  #521 (line in Coconut source)
        _coconut_case_fields_32 = _coconut_match_fields(None, Union, 'Union', 1)  # type: _coconut_matched_fields  #524 (line in Coconut source)
        _coconut_case_fields_33 = _coconut_match_fields(None, Field, 'Field', 2)  # type: _coconut_matched_fields  #524 (line in Coconut source)
        if _coconut.isinstance(tp, Builtin) and _coconut.isinstance(e, IntegerLit) and _coconut.bool():  #508 (line in Coconut source)
            _coconut_case_item_7 = _coconut.data_fields_tuple(_coconut.fields_of(Builtin)(tp))[0]  #508 (line in Coconut source)
            assert _coconut_case_item_7 == "Natural"  #508 (line in Coconut source)
            n = _coconut.data_fields_tuple(_coconut.fields_of(IntegerLit)(e))[0]  #508 (line in Coconut source)
            if n < 0:  #509 (line in Coconut source)
                raise ExtractErrors([ExtractionError(f"Error: {n} isn't a Natural"),])  #510 (line in Coconut source)
            return NaturalLit(n)  #511 (line in Coconut source)
        if _coconut.isinstance(tp, App) and _coconut.isinstance(e, ListLit) and _coconut.bool():  #512 (line in Coconut source)
            _coconut_case_item_8 = _coconut.data_fields_tuple(_coconut.fields_of(App)(tp))[0]  #512 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_8, Builtin)  #512 (line in Coconut source)
            _coconut_case_item_9 = _coconut.data_fields_tuple(_coconut.fields_of(Builtin)(_coconut_case_item_8))[0]  #512 (line in Coconut source)
            assert _coconut_case_item_9 == "List"  #512 (line in Coconut source)
            _coconut_case_item_10 = _coconut.data_fields_tuple(_coconut.fields_of(ListLit)(e))[0]  #512 (line in Coconut source)
            assert _coconut_case_item_10 is None  #512 (line in Coconut source)
            _coconut_case_tp_0 = _coconut.data_fields_tuple(_coconut.fields_of(App)(tp))[1]  #512 (line in Coconut source)
            items = _coconut.data_fields_tuple(_coconut.fields_of(ListLit)(e))[1]  #512 (line in Coconut source)
            return ListLit(  #512 (line in Coconut source)
                None, tuple((_fitted(_coconut_case_tp_0, x) for x in items)))  #513 (line in Coconut source)
        if _coconut.isinstance(tp, App) and _coconut.isinstance(e, ListLit) and _coconut.bool():  #515 (line in Coconut source)
            _coconut_case_item_11 = _coconut.data_fields_tuple(_coconut.fields_of(App)(tp))[0]  #515 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_11, Builtin)  #515 (line in Coconut source)
            _coconut_case_item_12 = _coconut.data_fields_tuple(_coconut.fields_of(Builtin)(_coconut_case_item_11))[0]  #515 (line in Coconut source)
            assert _coconut_case_item_12 == "List"  #515 (line in Coconut source)
            _coconut_case_tp_1 = tp  #515 (line in Coconut source)
            return ListLit(_coconut_case_tp_1, ())  #515 (line in Coconut source)
        if _coconut.isinstance(tp, App) and _coconut.isinstance(e, Some) and _coconut.bool():  #516 (line in Coconut source)
            _coconut_case_item_13 = _coconut.data_fields_tuple(_coconut.fields_of(App)(tp))[0]  #516 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_13, Builtin)  #516 (line in Coconut source)
            _coconut_case_item_14 = _coconut.data_fields_tuple(_coconut.fields_of(Builtin)(_coconut_case_item_13))[0]  #516 (line in Coconut source)
            assert _coconut_case_item_14 == "Optional"  #516 (line in Coconut source)
            _coconut_case_tp_2 = _coconut.data_fields_tuple(_coconut.fields_of(App)(tp))[1]  #516 (line in Coconut source)
            _coconut_case_x_0 = _coconut.data_fields_tuple(_coconut.fields_of(Some)(e))[0]  #516 (line in Coconut source)
            return Some(_fitted(_coconut_case_tp_2, _coconut_case_x_0))  #516 (line in Coconut source)
        if _coconut.isinstance(tp, App) and _coconut.bool():  #517 (line in Coconut source)
            _coconut_case_item_15 = _coconut.data_fields_tuple(_coconut.fields_of(App)(tp))[0]  #517 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_15, Builtin)  #517 (line in Coconut source)
            _coconut_case_item_16 = _coconut.data_fields_tuple(_coconut.fields_of(Builtin)(_coconut_case_item_15))[0]  #517 (line in Coconut source)
            assert _coconut_case_item_16 == "Optional"  #517 (line in Coconut source)
            _coconut_case_tp_3 = _coconut.data_fields_tuple(_coconut.fields_of(App)(tp))[1]  #517 (line in Coconut source)
            return App(Builtin("None"), _coconut_case_tp_3)  #517 (line in Coconut source)
        if _coconut.isinstance(tp, Record) and _coconut.isinstance(e, RecordLit):  #518 (line in Coconut source)
            _coconut_case_types_0 = _coconut.data_fields_tuple(_coconut.fields_of(Record)(tp))[0]  #518 (line in Coconut source)
            xs = _coconut.data_fields_tuple(_coconut.fields_of(RecordLit)(e))[0]  #518 (line in Coconut source)
            return RecordLit(  #518 (line in Coconut source)
                {name: _fitted(_coconut_case_types_0[name], x) for name, x in xs.items()})  #519 (line in Coconut source)
        if _coconut.isinstance(tp, Union) and _coconut.isinstance(e, App) and _coconut.bool():  #521 (line in Coconut source)
            _coconut_case_tp_4 = _coconut_case_types_1 = _coconut_sentinel  #521 (line in Coconut source)
            _coconut_case_item_17 = _coconut.data_fields_tuple(_coconut.fields_of(App)(e))[0]  #521 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_17, Field)  #521 (line in Coconut source)
            _coconut_case_name_2 = _coconut.data_fields_tuple(_coconut.fields_of(Field)(_coconut_case_item_17))[1]  #521 (line in Coconut source)
            _coconut_case_x_1 = _coconut.data_fields_tuple(_coconut.fields_of(App)(e))[1]  #521 (line in Coconut source)
            return App(Field(_coconut_case_tp_4, _coconut_case_name_2)  #521 (line in Coconut source)
                , _fitted(T.cast(Expr, _coconut_case_types_1[_coconut_case_name_2]), _coconut_case_x_1))  #522 (line in Coconut source)
        if _coconut.isinstance(tp, Union) and _coconut.isinstance(e, Field):  #524 (line in Coconut source)
            _coconut_case_tp_5 = _coconut_sentinel  #524 (line in Coconut source)
            _coconut_case_name_3 = _coconut.data_fields_tuple(_coconut.fields_of(Field)(e))[1]  #524 (line in Coconut source)
            return Field(_coconut_case_tp_5, _coconut_case_name_3)  #524 (line in Coconut source)
        _coconut_case_e_1 = _coconut_sentinel  #525 (line in Coconut source)
        return _coconut_case_e_1  #525 (line in Coconut source)


# Records and unions, a field at a time:


else:  #505 (line in Coconut source)
    @_coconut_tco  #505 (line in Coconut source)
    @_coconut_match_params('0 tp, e', {"tp": 'Expr', "e": 'Expr', "return": 'Expr'})  #505 (line in Coconut source)
    def _fitted(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #505 (line in Coconut source)
        """An expression with Naturals for its Integers, where its type has them."""  #505 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #505 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #505 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #505 (line in Coconut source)
        if not TYPE_CHECKING:  #505 (line in Coconut source)
            _coconut_match_temp_40 = _coconut_match_temp_41 = _coconut_match_temp_42 = _coconut_match_temp_43 = _coconut_sentinel  #505 (line in Coconut source)
        if not _coconut_match_check_4:  #508 (line in Coconut source)
            if _coconut_match_args_len == 2:  #508 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_match_args[0]  #508 (line in Coconut source)
                _coconut_match_temp_45 = _coconut_match_args[1]  #508 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_44, Builtin if TYPE_CHECKING or _coconut_type(Builtin) is _coconut_type else _coconut_checkable(Builtin))) and (_coconut.isinstance(_coconut_match_temp_45, IntegerLit if TYPE_CHECKING or _coconut_type(IntegerLit) is _coconut_type else _coconut_checkable(IntegerLit))):  #508 (line in Coconut source)
                    _coconut_match_temp_46 = _coconut_match_fields(_coconut_match_temp_44, Builtin, 'Builtin', 1)  # type: _coconut_matched_fields  #508 (line in Coconut source)
                    _coconut_match_temp_47 = _coconut_match_fields(_coconut_match_temp_45, IntegerLit, 'IntegerLit', 1)  # type: _coconut_matched_fields  #508 (line in Coconut source)
                    if (_coconut_match_temp_46 is not None) and (_coconut_match_temp_46[0] == "Natural") and (_coconut_match_temp_47 is not None):  #508 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_47[0]  #508 (line in Coconut source)
                        if not _coconut_match_kwargs:  #508 (line in Coconut source)
                            _coconut_match_check_4 = True  #508 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_46 is None:  #508 (line in Coconut source)
                        _coconut_match_check_4 = None  #508 (line in Coconut source)
                        _coconut_match_left_out_4 = (_coconut_match_temp_44, Builtin, 'Builtin', 1, ())  #508 (line in Coconut source)
            if _coconut_match_check_4:  #508 (line in Coconut source)
                n = _coconut_match_set_name_n  #508 (line in Coconut source)

                if n < 0:  #509 (line in Coconut source)
                    raise ExtractErrors([ExtractionError(f"Error: {n} isn't a Natural"),])  #510 (line in Coconut source)
                return _coconut_tail_call_of(NaturalLit)(n)  #511 (line in Coconut source)

        if not _coconut_match_check_4:  #512 (line in Coconut source)
            if not TYPE_CHECKING:  #512 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[0], App if TYPE_CHECKING or _coconut_type(App) is _coconut_type else _coconut_checkable(App))) if _coconut_match_args_len == 2 else False  #512 (line in Coconut source)
                _coconut_case_fact_1 = (_coconut.isinstance(_coconut_match_args[1], ListLit if TYPE_CHECKING or _coconut_type(ListLit) is _coconut_type else _coconut_checkable(ListLit))) if _coconut_case_fact_0 else False  #512 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1:  #512 (line in Coconut source)
                if _coconut_match_args_len == 2:  #512 (line in Coconut source)
                    _coconut_match_temp_48 = _coconut_match_args[0]  #512 (line in Coconut source)
                    _coconut_match_temp_49 = _coconut_match_args[1]  #512 (line in Coconut source)
                    if ((not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_48, App if TYPE_CHECKING or _coconut_type(App) is _coconut_type else _coconut_checkable(App)))) and ((not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_49, ListLit if TYPE_CHECKING or _coconut_type(ListLit) is _coconut_type else _coconut_checkable(ListLit)))):  #512 (line in Coconut source)
                        _coconut_match_temp_40 = _coconut_match_fields(_coconut_match_temp_48, App, 'App', 2)  # type: _coconut_matched_fields  #512 (line in Coconut source)
                        _coconut_match_temp_42 = _coconut_match_fields(_coconut_match_temp_49, ListLit, 'ListLit', 2)  # type: _coconut_matched_fields  #512 (line in Coconut source)
                        if (_coconut_match_temp_40 is not None) and (_coconut_match_temp_42 is not None) and (_coconut_match_temp_42[0] is None):  #512 (line in Coconut source)
                            _coconut_match_temp_50 = _coconut_match_temp_40[0]  #512 (line in Coconut source)
                            _coconut_match_set_name_tp = _coconut_match_temp_40[1]  #512 (line in Coconut source)
                            _coconut_match_set_name_items = _coconut_match_temp_42[1]  #512 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_50, Builtin if TYPE_CHECKING or _coconut_type(Builtin) is _coconut_type else _coconut_checkable(Builtin)):  #512 (line in Coconut source)
                                _coconut_match_temp_41 = _coconut_match_fields(_coconut_match_temp_50, Builtin, 'Builtin', 1)  # type: _coconut_matched_fields  #512 (line in Coconut source)
                                if (_coconut_match_temp_41 is not None) and (_coconut_match_temp_41[0] == "List"):  #512 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #512 (line in Coconut source)
                                        _coconut_match_check_4 = True  #512 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_41 is None:  #512 (line in Coconut source)
                                    _coconut_match_check_4 = None  #512 (line in Coconut source)
                                    _coconut_match_left_out_4 = (_coconut_match_temp_50, Builtin, 'Builtin', 1, ())  #512 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_40 is None:  #512 (line in Coconut source)
                            _coconut_match_check_4 = None  #512 (line in Coconut source)
                            _coconut_match_left_out_4 = (_coconut_match_temp_48, App, 'App', 2, ())  #512 (line in Coconut source)
                if _coconut_match_check_4:  #512 (line in Coconut source)
                    tp = _coconut_match_set_name_tp  #512 (line in Coconut source)
                    items = _coconut_match_set_name_items  #512 (line in Coconut source)

                    return _coconut_tail_call_of(ListLit)(  #512 (line in Coconut source)
                        None, tuple((_fitted(tp, x) for x in items)))  #513 (line in Coconut source)

        if not _coconut_match_check_4:  #515 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1:  #515 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("tp" not in _coconut_match_kwargs):  #515 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_match_args[0]  #515 (line in Coconut source)
                    _coconut_match_temp_51 = _coconut_match_args[0]  #515 (line in Coconut source)
                    _coconut_match_temp_52 = _coconut_match_args[1]  #515 (line in Coconut source)
                    if ((not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_51, App if TYPE_CHECKING or _coconut_type(App) is _coconut_type else _coconut_checkable(App)))) and ((not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_52, ListLit if TYPE_CHECKING or _coconut_type(ListLit) is _coconut_type else _coconut_checkable(ListLit)))):  #515 (line in Coconut source)
                        _coconut_match_temp_53 = _coconut_match_fields(_coconut_match_temp_51, App, 'App', 2) if TYPE_CHECKING or _coconut_match_temp_40 is not _coconut_match_temp_51 else _coconut_match_temp_51  # type: _coconut_matched_fields  #515 (line in Coconut source)
                        _coconut_match_temp_54 = _coconut_match_fields(_coconut_match_temp_52, ListLit, 'ListLit', 2) if TYPE_CHECKING or _coconut_match_temp_42 is not _coconut_match_temp_52 else _coconut_match_temp_52  # type: _coconut_matched_fields  #515 (line in Coconut source)
                        if (_coconut_match_temp_53 is not None) and (_coconut_match_temp_54 is not None):  #515 (line in Coconut source)
                            _coconut_match_temp_55 = _coconut_match_temp_53[0]  #515 (line in Coconut source)
                            if (not TYPE_CHECKING and _coconut_match_temp_41 is _coconut_match_temp_55 or _coconut.isinstance(_coconut_match_temp_55, Builtin if TYPE_CHECKING or _coconut_type(Builtin) is _coconut_type else _coconut_checkable(Builtin))):  #515 (line in Coconut source)
                                _coconut_match_temp_56 = _coconut_match_fields(_coconut_match_temp_55, Builtin, 'Builtin', 1) if TYPE_CHECKING or _coconut_match_temp_41 is not _coconut_match_temp_55 else _coconut_match_temp_55  # type: _coconut_matched_fields  #515 (line in Coconut source)
                                if (_coconut_match_temp_56 is not None) and (_coconut_match_temp_56[0] == "List"):  #515 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #515 (line in Coconut source)
                                        _coconut_match_check_4 = True  #515 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_56 is None:  #515 (line in Coconut source)
                                    _coconut_match_check_4 = None  #515 (line in Coconut source)
                                    _coconut_match_left_out_4 = (_coconut_match_temp_55, Builtin, 'Builtin', 1, ())  #515 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_53 is None:  #515 (line in Coconut source)
                            _coconut_match_check_4 = None  #515 (line in Coconut source)
                            _coconut_match_left_out_4 = (_coconut_match_temp_51, App, 'App', 2, ())  #515 (line in Coconut source)
                if _coconut_match_check_4:  #515 (line in Coconut source)
                    tp = _coconut_match_set_name_tp  #515 (line in Coconut source)

                    return _coconut_tail_call_of(ListLit)(tp, ())  #515 (line in Coconut source)

        if not _coconut_match_check_4:  #516 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #516 (line in Coconut source)
                if _coconut_match_args_len == 2:  #516 (line in Coconut source)
                    _coconut_match_temp_57 = _coconut_match_args[0]  #516 (line in Coconut source)
                    _coconut_match_temp_58 = _coconut_match_args[1]  #516 (line in Coconut source)
                    if ((not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_57, App if TYPE_CHECKING or _coconut_type(App) is _coconut_type else _coconut_checkable(App)))) and (_coconut.isinstance(_coconut_match_temp_58, Some if TYPE_CHECKING or _coconut_type(Some) is _coconut_type else _coconut_checkable(Some))):  #516 (line in Coconut source)
                        _coconut_match_temp_59 = _coconut_match_fields(_coconut_match_temp_57, App, 'App', 2) if TYPE_CHECKING or _coconut_match_temp_40 is not _coconut_match_temp_57 else _coconut_match_temp_57  # type: _coconut_matched_fields  #516 (line in Coconut source)
                        _coconut_match_temp_60 = _coconut_match_fields(_coconut_match_temp_58, Some, 'Some', 1)  # type: _coconut_matched_fields  #516 (line in Coconut source)
                        if (_coconut_match_temp_59 is not None) and (_coconut_match_temp_60 is not None):  #516 (line in Coconut source)
                            _coconut_match_temp_61 = _coconut_match_temp_59[0]  #516 (line in Coconut source)
                            _coconut_match_set_name_tp = _coconut_match_temp_59[1]  #516 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_60[0]  #516 (line in Coconut source)
                            if (not TYPE_CHECKING and _coconut_match_temp_41 is _coconut_match_temp_61 or _coconut.isinstance(_coconut_match_temp_61, Builtin if TYPE_CHECKING or _coconut_type(Builtin) is _coconut_type else _coconut_checkable(Builtin))):  #516 (line in Coconut source)
                                _coconut_match_temp_62 = _coconut_match_fields(_coconut_match_temp_61, Builtin, 'Builtin', 1) if TYPE_CHECKING or _coconut_match_temp_41 is not _coconut_match_temp_61 else _coconut_match_temp_61  # type: _coconut_matched_fields  #516 (line in Coconut source)
                                if (_coconut_match_temp_62 is not None) and (_coconut_match_temp_62[0] == "Optional"):  #516 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #516 (line in Coconut source)
                                        _coconut_match_check_4 = True  #516 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_62 is None:  #516 (line in Coconut source)
                                    _coconut_match_check_4 = None  #516 (line in Coconut source)
                                    _coconut_match_left_out_4 = (_coconut_match_temp_61, Builtin, 'Builtin', 1, ())  #516 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_59 is None:  #516 (line in Coconut source)
                            _coconut_match_check_4 = None  #516 (line in Coconut source)
                            _coconut_match_left_out_4 = (_coconut_match_temp_57, App, 'App', 2, ())  #516 (line in Coconut source)
                if _coconut_match_check_4:  #516 (line in Coconut source)
                    tp = _coconut_match_set_name_tp  #516 (line in Coconut source)
                    x = _coconut_match_set_name_x  #516 (line in Coconut source)

                    return _coconut_tail_call_of(Some)(_fitted(tp, x))  #516 (line in Coconut source)

        if not _coconut_match_check_4:  #517 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #517 (line in Coconut source)
                if _coconut_match_args_len == 2:  #517 (line in Coconut source)
                    _coconut_match_temp_63 = _coconut_match_args[0]  #517 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_63, App if TYPE_CHECKING or _coconut_type(App) is _coconut_type else _coconut_checkable(App))):  #517 (line in Coconut source)
                        _coconut_match_temp_64 = _coconut_match_fields(_coconut_match_temp_63, App, 'App', 2) if TYPE_CHECKING or _coconut_match_temp_40 is not _coconut_match_temp_63 else _coconut_match_temp_63  # type: _coconut_matched_fields  #517 (line in Coconut source)
                        if _coconut_match_temp_64 is not None:  #517 (line in Coconut source)
                            _coconut_match_temp_65 = _coconut_match_temp_64[0]  #517 (line in Coconut source)
                            _coconut_match_set_name_tp = _coconut_match_temp_64[1]  #517 (line in Coconut source)
                            if (not TYPE_CHECKING and _coconut_match_temp_41 is _coconut_match_temp_65 or _coconut.isinstance(_coconut_match_temp_65, Builtin if TYPE_CHECKING or _coconut_type(Builtin) is _coconut_type else _coconut_checkable(Builtin))):  #517 (line in Coconut source)
                                _coconut_match_temp_66 = _coconut_match_fields(_coconut_match_temp_65, Builtin, 'Builtin', 1) if TYPE_CHECKING or _coconut_match_temp_41 is not _coconut_match_temp_65 else _coconut_match_temp_65  # type: _coconut_matched_fields  #517 (line in Coconut source)
                                if (_coconut_match_temp_66 is not None) and (_coconut_match_temp_66[0] == "Optional"):  #517 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #517 (line in Coconut source)
                                        _coconut_match_check_4 = True  #517 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_66 is None:  #517 (line in Coconut source)
                                    _coconut_match_check_4 = None  #517 (line in Coconut source)
                                    _coconut_match_left_out_4 = (_coconut_match_temp_65, Builtin, 'Builtin', 1, ())  #517 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_64 is None:  #517 (line in Coconut source)
                            _coconut_match_check_4 = None  #517 (line in Coconut source)
                            _coconut_match_left_out_4 = (_coconut_match_temp_63, App, 'App', 2, ())  #517 (line in Coconut source)
                if _coconut_match_check_4:  #517 (line in Coconut source)
                    tp = _coconut_match_set_name_tp  #517 (line in Coconut source)

                    return _coconut_tail_call_of(App)(Builtin("None"), tp)  #517 (line in Coconut source)

        if not _coconut_match_check_4:  #518 (line in Coconut source)
            if _coconut_match_args_len == 2:  #518 (line in Coconut source)
                _coconut_match_temp_67 = _coconut_match_args[0]  #518 (line in Coconut source)
                _coconut_match_temp_68 = _coconut_match_args[1]  #518 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_67, Record if TYPE_CHECKING or _coconut_type(Record) is _coconut_type else _coconut_checkable(Record))) and (_coconut.isinstance(_coconut_match_temp_68, RecordLit if TYPE_CHECKING or _coconut_type(RecordLit) is _coconut_type else _coconut_checkable(RecordLit))):  #518 (line in Coconut source)
                    _coconut_match_temp_69 = _coconut_match_fields(_coconut_match_temp_67, Record, 'Record', 1)  # type: _coconut_matched_fields  #518 (line in Coconut source)
                    _coconut_match_temp_70 = _coconut_match_fields(_coconut_match_temp_68, RecordLit, 'RecordLit', 1)  # type: _coconut_matched_fields  #518 (line in Coconut source)
                    if (_coconut_match_temp_69 is not None) and (_coconut_match_temp_70 is not None):  #518 (line in Coconut source)
                        _coconut_match_set_name_types = _coconut_match_temp_69[0]  #518 (line in Coconut source)
                        _coconut_match_set_name_xs = _coconut_match_temp_70[0]  #518 (line in Coconut source)
                        if not _coconut_match_kwargs:  #518 (line in Coconut source)
                            _coconut_match_check_4 = True  #518 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_69 is None:  #518 (line in Coconut source)
                        _coconut_match_check_4 = None  #518 (line in Coconut source)
                        _coconut_match_left_out_4 = (_coconut_match_temp_67, Record, 'Record', 1, ())  #518 (line in Coconut source)
            if _coconut_match_check_4:  #518 (line in Coconut source)
                types = _coconut_match_set_name_types  #518 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #518 (line in Coconut source)

                return _coconut_tail_call_of(RecordLit)(  #518 (line in Coconut source)
                    {name: _fitted(types[name], x) for name, x in xs.items()})  #519 (line in Coconut source)

        if not _coconut_match_check_4:  #521 (line in Coconut source)
            if not TYPE_CHECKING:  #521 (line in Coconut source)
                _coconut_case_fact_2 = (_coconut.isinstance(_coconut_match_args[0], Union if TYPE_CHECKING or _coconut_type(Union) is _coconut_type else _coconut_checkable(Union))) if _coconut_match_args_len == 2 else False  #521 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_2:  #521 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("tp" not in _coconut_match_kwargs):  #521 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_match_args[0]  #521 (line in Coconut source)
                    _coconut_match_temp_71 = _coconut_match_args[0]  #521 (line in Coconut source)
                    _coconut_match_temp_72 = _coconut_match_args[1]  #521 (line in Coconut source)
                    if ((not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_71, Union if TYPE_CHECKING or _coconut_type(Union) is _coconut_type else _coconut_checkable(Union)))) and (_coconut.isinstance(_coconut_match_temp_72, App if TYPE_CHECKING or _coconut_type(App) is _coconut_type else _coconut_checkable(App))):  #521 (line in Coconut source)
                        _coconut_match_temp_43 = _coconut_match_fields(_coconut_match_temp_71, Union, 'Union', 1)  # type: _coconut_matched_fields  #521 (line in Coconut source)
                        _coconut_match_temp_73 = _coconut_match_fields(_coconut_match_temp_72, App, 'App', 2)  # type: _coconut_matched_fields  #521 (line in Coconut source)
                        if (_coconut_match_temp_43 is not None) and (_coconut_match_temp_73 is not None):  #521 (line in Coconut source)
                            _coconut_match_set_name_types = _coconut_match_temp_43[0]  #521 (line in Coconut source)
                            _coconut_match_temp_74 = _coconut_match_temp_73[0]  #521 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_73[1]  #521 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_74, Field if TYPE_CHECKING or _coconut_type(Field) is _coconut_type else _coconut_checkable(Field)):  #521 (line in Coconut source)
                                _coconut_match_temp_75 = _coconut_match_fields(_coconut_match_temp_74, Field, 'Field', 2)  # type: _coconut_matched_fields  #521 (line in Coconut source)
                                if _coconut_match_temp_75 is not None:  #521 (line in Coconut source)
                                    _coconut_match_set_name_name = _coconut_match_temp_75[1]  #521 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #521 (line in Coconut source)
                                        _coconut_match_check_4 = True  #521 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_75 is None:  #521 (line in Coconut source)
                                    _coconut_match_check_4 = None  #521 (line in Coconut source)
                                    _coconut_match_left_out_4 = (_coconut_match_temp_74, Field, 'Field', 2, ())  #521 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_43 is None:  #521 (line in Coconut source)
                            _coconut_match_check_4 = None  #521 (line in Coconut source)
                            _coconut_match_left_out_4 = (_coconut_match_temp_71, Union, 'Union', 1, ())  #521 (line in Coconut source)
                if _coconut_match_check_4:  #521 (line in Coconut source)
                    tp = _coconut_match_set_name_tp  #521 (line in Coconut source)
                    types = _coconut_match_set_name_types  #521 (line in Coconut source)
                    name = _coconut_match_set_name_name  #521 (line in Coconut source)
                    x = _coconut_match_set_name_x  #521 (line in Coconut source)

                    return _coconut_tail_call_of(App)(  #521 (line in Coconut source)
                        Field(tp, name), _fitted(T.cast(Expr, types[name]), x))  #522 (line in Coconut source)

        if not _coconut_match_check_4:  #524 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_2:  #524 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("tp" not in _coconut_match_kwargs):  #524 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_match_args[0]  #524 (line in Coconut source)
                    _coconut_match_temp_76 = _coconut_match_args[0]  #524 (line in Coconut source)
                    _coconut_match_temp_77 = _coconut_match_args[1]  #524 (line in Coconut source)
                    if ((not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_76, Union if TYPE_CHECKING or _coconut_type(Union) is _coconut_type else _coconut_checkable(Union)))) and (_coconut.isinstance(_coconut_match_temp_77, Field if TYPE_CHECKING or _coconut_type(Field) is _coconut_type else _coconut_checkable(Field))):  #524 (line in Coconut source)
                        _coconut_match_temp_78 = _coconut_match_fields(_coconut_match_temp_76, Union, 'Union', 1) if TYPE_CHECKING or _coconut_match_temp_43 is not _coconut_match_temp_76 else _coconut_match_temp_76  # type: _coconut_matched_fields  #524 (line in Coconut source)
                        _coconut_match_temp_79 = _coconut_match_fields(_coconut_match_temp_77, Field, 'Field', 2)  # type: _coconut_matched_fields  #524 (line in Coconut source)
                        if (_coconut_match_temp_78 is not None) and (_coconut_match_temp_79 is not None):  #524 (line in Coconut source)
                            _coconut_match_set_name_name = _coconut_match_temp_79[1]  #524 (line in Coconut source)
                            if not _coconut_match_kwargs:  #524 (line in Coconut source)
                                _coconut_match_check_4 = True  #524 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_78 is None:  #524 (line in Coconut source)
                            _coconut_match_check_4 = None  #524 (line in Coconut source)
                            _coconut_match_left_out_4 = (_coconut_match_temp_76, Union, 'Union', 1, ())  #524 (line in Coconut source)
                if _coconut_match_check_4:  #524 (line in Coconut source)
                    tp = _coconut_match_set_name_tp  #524 (line in Coconut source)
                    name = _coconut_match_set_name_name  #524 (line in Coconut source)

                    return _coconut_tail_call_of(Field)(tp, name)  #524 (line in Coconut source)

        if not _coconut_match_check_4:  #525 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("e" in _coconut_match_kwargs)):  #525 (line in Coconut source)
                _coconut_match_temp_80 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("e")  #525 (line in Coconut source)
                _coconut_match_set_name_e = _coconut_match_temp_80  #525 (line in Coconut source)
                if not _coconut_match_kwargs:  #525 (line in Coconut source)
                    _coconut_match_check_4 = True  #525 (line in Coconut source)
            if _coconut_match_check_4:  #525 (line in Coconut source)
                e = _coconut_match_set_name_e  #525 (line in Coconut source)

                return e  #525 (line in Coconut source)






        if not _coconut_match_check_4:  #505 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _fitted', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_4 is None and _coconut_match_left_out_4)  #505 (line in Coconut source)




_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #531 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #542 (line in Coconut source)
_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #544 (line in Coconut source)
if TYPE_CHECKING:  #531 (line in Coconut source)
    class _coconut_data_fields_RecordDecoder(_coconut.typing.Tuple['T.Mapping[str, Decoder[T.Any]]', '_coconut.typing.Callable[[T.Mapping[str, T.Any]], _coconut_typevar_A_13]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_13]):  #531 (line in Coconut source)
        __match_args__ = ('decoders', 'make')  #531 (line in Coconut source)
        def __new__(cls,  #531 (line in Coconut source)
            decoders: 'T.Mapping[str, Decoder[T.Any]]',  #532 (line in Coconut source)
            make: '_coconut.typing.Callable[[T.Mapping[str, T.Any]], _coconut_typevar_A_13]'):  #533 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #531 (line in Coconut source)
        @_coconut.property  #531 (line in Coconut source)
        def decoders(self) -> 'T.Mapping[str, Decoder[T.Any]]':  #531 (line in Coconut source)
            raise _coconut.NotImplementedError()  #531 (line in Coconut source)
        @_coconut.property  #531 (line in Coconut source)
        def make(self) -> '_coconut.typing.Callable[[T.Mapping[str, T.Any]], _coconut_typevar_A_13]':  #531 (line in Coconut source)
            raise _coconut.NotImplementedError()  #531 (line in Coconut source)
else:  #531 (line in Coconut source)
    class _coconut_data_fields_RecordDecoder(_coconut.NamedTuple("RecordDecoder", [("decoders", 'T.Mapping[str, Decoder[T.Any]]'), ("make", '_coconut.typing.Callable[[T.Mapping[str, T.Any]], _coconut_typevar_A_13]')]), _coconut.typing.Generic[_coconut_typevar_A_13]):  #531 (line in Coconut source)
        __slots__ = ()  #531 (line in Coconut source)
class RecordDecoder(_coconut_data_fields_RecordDecoder[_coconut_typevar_A_13], _coconut.typing.Generic[_coconut_typevar_A_13]):  #531 (line in Coconut source)
    """
    newtype RecordDecoder a
    -- an Applicative of fields, which record makes a Decoder from:

        record(liftA2(Server, field("host", strictText), field("port", natural)))
    """  #540 (line in Coconut source)
    __slots__ = ()  #531 (line in Coconut source)
    _coconut_is_data = True  #531 (line in Coconut source)
    __match_args__ = ('decoders', 'make')  #531 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #531 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #531 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #531 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #531 (line in Coconut source)
    def __eq__(self, other):  #531 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #531 (line in Coconut source)
    def __hash__(self):  #531 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #531 (line in Coconut source)
    if not TYPE_CHECKING:  #531 (line in Coconut source)
        decoders: T.Mapping[str, Decoder[T.Any]]  #531 (line in Coconut source)
        make: _coconut.typing.Callable[[T.Mapping[str, T.Any]], _coconut_typevar_A_13]  #531 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #531 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #531 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #531 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #531 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #531 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #531 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (decoders, make,) = _coconut.data_field_getters(2)  #531 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #531 (line in Coconut source)

    @staticmethod  #541 (line in Coconut source)
    def __pure__(x: _coconut_typevar_B_3) -> RecordDecoder[_coconut_typevar_B_3]:  #542 (line in Coconut source)
        return RecordDecoder({}, const(x))  #542 (line in Coconut source)


    def __fmap__(  #544 (line in Coconut source)
        self, func: _coconut.typing.Callable[[_coconut_typevar_A_13], _coconut_typevar_B_4]) -> RecordDecoder[_coconut_typevar_B_4]:  #545 (line in Coconut source)
        return RecordDecoder(  #544 (line in Coconut source)
            self.decoders, _coconut_base_compose(self.make, (func, 0, False)))  #545 (line in Coconut source)


    def __ap__(  #548 (line in Coconut source)
        self,  #549 (line in Coconut source)
        other: RecordDecoder[T.Any]  #550 (line in Coconut source)
        ) -> RecordDecoder[T.Any]:  #551 (line in Coconut source)
        return RecordDecoder(  #551 (line in Coconut source)
            {**self.decoders, **other.decoders},  #552 (line in Coconut source)
            lambda xs: T.cast(T.Any, self.make(xs))(other.make(xs)))  #553 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('decoders', 'make'))  #548 (line in Coconut source)

_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #557 (line in Coconut source)

def field(name: str, decoder: Decoder[_coconut_typevar_A_14]) -> RecordDecoder[_coconut_typevar_A_14]:  #557 (line in Coconut source)
    """
    field :: Text -> Decoder a -> RecordDecoder a
    """  #560 (line in Coconut source)
    return RecordDecoder({name: decoder}, _coconut.operator.itemgetter((name)))  #561 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(field)  #557 (line in Coconut source)


_coconut_typevar_A_15 = _coconut.typing.TypeVar("_coconut_typevar_A_15", infer_variance=True)  #564 (line in Coconut source)

@_coconut_tco  #567 (line in Coconut source)
def record(decoder: RecordDecoder[_coconut_typevar_A_15]) -> Decoder[_coconut_typevar_A_15]:  #564 (line in Coconut source)
    """
    record :: RecordDecoder a -> Decoder a
    """  #567 (line in Coconut source)
    return _coconut_tail_call_of(fields)(decoder.decoders, lambda xs: decoder.make(dict(zip(decoder.decoders, xs))))  #568 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(record)  #564 (line in Coconut source)


_coconut_typevar_A_16 = _coconut.typing.TypeVar("_coconut_typevar_A_16", infer_variance=True)  #571 (line in Coconut source)
_coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  # type: ignore  #581 (line in Coconut source)
_coconut_typevar_B_6 = _coconut.typing.TypeVar("_coconut_typevar_B_6", infer_variance=True)  #583 (line in Coconut source)
if TYPE_CHECKING:  #571 (line in Coconut source)
    class _coconut_data_fields_UnionDecoder(_coconut.typing.Tuple['T.Mapping[str, Decoder[_coconut_typevar_A_16]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_16]):  #571 (line in Coconut source)
        __match_args__ = ('decoders',)  #571 (line in Coconut source)
        def __new__(cls, decoders: 'T.Mapping[str, Decoder[_coconut_typevar_A_16]]'):  #571 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #571 (line in Coconut source)
        @_coconut.property  #571 (line in Coconut source)
        def decoders(self) -> 'T.Mapping[str, Decoder[_coconut_typevar_A_16]]':  #571 (line in Coconut source)
            raise _coconut.NotImplementedError()  #571 (line in Coconut source)
else:  #571 (line in Coconut source)
    class _coconut_data_fields_UnionDecoder(_coconut.NamedTuple("UnionDecoder", [("decoders", 'T.Mapping[str, Decoder[_coconut_typevar_A_16]]')]), _coconut.typing.Generic[_coconut_typevar_A_16]):  #571 (line in Coconut source)
        __slots__ = ()  #571 (line in Coconut source)
class UnionDecoder(_coconut_data_fields_UnionDecoder[_coconut_typevar_A_16], _coconut.typing.Generic[_coconut_typevar_A_16]):  #571 (line in Coconut source)
    """
    newtype UnionDecoder a
    -- a Monoid of alternatives, which union makes a Decoder from:

        union_(constructor("Left", strictText.__fmap__(Left)) <> constructor("Right", natural.__fmap__(Right)))
    """  #577 (line in Coconut source)
    __slots__ = ()  #571 (line in Coconut source)
    _coconut_is_data = True  #571 (line in Coconut source)
    __match_args__ = ('decoders',)  #571 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #571 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #571 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #571 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #571 (line in Coconut source)
    def __eq__(self, other):  #571 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #571 (line in Coconut source)
    def __hash__(self):  #571 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #571 (line in Coconut source)
    if not TYPE_CHECKING:  #571 (line in Coconut source)
        decoders: T.Mapping[str, Decoder[_coconut_typevar_A_16]]  #571 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #571 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #571 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #571 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #571 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #571 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #571 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (decoders,) = _coconut.data_field_getters(1)  #571 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #571 (line in Coconut source)

    @staticmethod  #578 (line in Coconut source)
    def __mempty__() -> UnionDecoder[T.Any]:  #579 (line in Coconut source)
        return UnionDecoder({})  #579 (line in Coconut source)


    def __mappend__(self, other: UnionDecoder[_coconut_typevar_B_5]) -> UnionDecoder[_coconut.Union[_coconut_typevar_A_16, _coconut_typevar_B_5]]:  # type: ignore  #581 (line in Coconut source)
        return UnionDecoder({**other.decoders, **self.decoders})  # type: ignore  #581 (line in Coconut source)


    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_16], _coconut_typevar_B_6]) -> UnionDecoder[_coconut_typevar_B_6]:  #583 (line in Coconut source)
        return UnionDecoder(  #584 (line in Coconut source)
            {name: decoder.__fmap__(func) for name, decoder in self.decoders.items()})  #585 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('decoders',))  #584 (line in Coconut source)

_coconut_typevar_A_17 = _coconut.typing.TypeVar("_coconut_typevar_A_17", infer_variance=True)  #589 (line in Coconut source)

def constructor(name: str, decoder: Decoder[_coconut_typevar_A_17]) -> UnionDecoder[_coconut_typevar_A_17]:  #589 (line in Coconut source)
    """
    constructor :: Text -> Decoder a -> UnionDecoder a
    -- an alternative (which doesn't have a value if it's a unit)
    """  #593 (line in Coconut source)
    return UnionDecoder({name: decoder})  #594 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(constructor)  #589 (line in Coconut source)


_coconut_typevar_A_18 = _coconut.typing.TypeVar("_coconut_typevar_A_18", infer_variance=True)  #597 (line in Coconut source)

def union_(decoder: UnionDecoder[_coconut_typevar_A_18]) -> Decoder[_coconut_typevar_A_18]:  #597 (line in Coconut source)
    """
    union :: UnionDecoder a -> Decoder a
    """  #600 (line in Coconut source)
    empties = [  #601 (line in Coconut source)
        name for name, inner in decoder.decoders.items() if inner.expected == Record({})]  #602 (line in Coconut source)
    whole = alternatives({  #604 (line in Coconut source)
            name: None if name in empties else inner  #606 (line in Coconut source)
            for name, inner in decoder.decoders.items()})  #607 (line in Coconut source)

    if TYPE_CHECKING:  #611 (line in Coconut source)
        @_coconut_tco  #611 (line in Coconut source)
        def extract(e: Expr) -> Extractor[_coconut_typevar_A_18]:  #611 (line in Coconut source)

            _coconut_case_fields_34 = _coconut_match_fields(None, Field, 'Field', 2)  # type: _coconut_matched_fields  #613 (line in Coconut source)
            _coconut_case_fields_35 = _coconut_match_fields(None, Union, 'Union', 1)  # type: _coconut_matched_fields  #613 (line in Coconut source)
            if _coconut.isinstance(e, Field) and _coconut.bool():  #613 (line in Coconut source)
                _coconut_case_item_18 = _coconut.data_fields_tuple(_coconut.fields_of(Field)(e))[0]  #613 (line in Coconut source)
                assert _coconut.isinstance(_coconut_case_item_18, Union)  #613 (line in Coconut source)
                name = _coconut.data_fields_tuple(_coconut.fields_of(Field)(e))[1]  #613 (line in Coconut source)
                if name in empties:  #613 (line in Coconut source)
                    return decoder.decoders[name].extract(  #613 (line in Coconut source)
                        RecordLit({}))  #614 (line in Coconut source)
            return whole.extract(e)  #616 (line in Coconut source)

    else:  #611 (line in Coconut source)
        @_coconut_tco  #611 (line in Coconut source)
        @_coconut_match_params('0 e', {"e": 'Expr', "return": 'Extractor[_coconut_typevar_A_18]'}, closure={"Expr": lambda: Expr, "Extractor": lambda: Extractor, "_coconut_typevar_A_18": lambda: _coconut_typevar_A_18})  #611 (line in Coconut source)
        def extract(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #611 (line in Coconut source)

            _coconut_match_check_5 = False  # type: _coconut.bool  #611 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #611 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #611 (line in Coconut source)
            if not _coconut_match_check_5:  #613 (line in Coconut source)
                if _coconut_match_args_len == 1:  #613 (line in Coconut source)
                    _coconut_match_temp_81 = _coconut_match_args[0]  #613 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_81, Field if TYPE_CHECKING or _coconut_type(Field) is _coconut_type else _coconut_checkable(Field)):  #613 (line in Coconut source)
                        _coconut_match_temp_82 = _coconut_match_fields(_coconut_match_temp_81, Field, 'Field', 2)  # type: _coconut_matched_fields  #613 (line in Coconut source)
                        if _coconut_match_temp_82 is not None:  #613 (line in Coconut source)
                            _coconut_match_temp_83 = _coconut_match_temp_82[0]  #613 (line in Coconut source)
                            _coconut_match_set_name_name = _coconut_match_temp_82[1]  #613 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_83, Union if TYPE_CHECKING or _coconut_type(Union) is _coconut_type else _coconut_checkable(Union)):  #613 (line in Coconut source)
                                _coconut_match_temp_84 = _coconut_match_fields(_coconut_match_temp_83, Union, 'Union', 1)  # type: _coconut_matched_fields  #613 (line in Coconut source)
                                if _coconut_match_temp_84 is not None:  #613 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #613 (line in Coconut source)
                                        _coconut_match_check_5 = True  #613 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_84 is None:  #613 (line in Coconut source)
                                    _coconut_match_check_5 = None  #613 (line in Coconut source)
                                    _coconut_match_left_out_5 = (_coconut_match_temp_83, Union, 'Union', 1, ())  #613 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_82 is None:  #613 (line in Coconut source)
                            _coconut_match_check_5 = None  #613 (line in Coconut source)
                            _coconut_match_left_out_5 = (_coconut_match_temp_81, Field, 'Field', 2, ())  #613 (line in Coconut source)
                if _coconut_match_check_5:  #613 (line in Coconut source)
                    name = _coconut_match_set_name_name  #613 (line in Coconut source)
                    if name in empties:  #613 (line in Coconut source)

                        return _coconut_tail_call_of(decoder.decoders[name].extract)(  #613 (line in Coconut source)
                            RecordLit({}))  #614 (line in Coconut source)
                    else:  #613 (line in Coconut source)
                        _coconut_match_check_5 = False  #613 (line in Coconut source)

            if not _coconut_match_check_5:  #616 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("e" in _coconut_match_kwargs)):  #616 (line in Coconut source)
                    _coconut_match_temp_85 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("e")  #616 (line in Coconut source)
                    _coconut_match_set_name_e = _coconut_match_temp_85  #616 (line in Coconut source)
                    if not _coconut_match_kwargs:  #616 (line in Coconut source)
                        _coconut_match_check_5 = True  #616 (line in Coconut source)
                if _coconut_match_check_5:  #616 (line in Coconut source)
                    e = _coconut_match_set_name_e  #616 (line in Coconut source)

                    return _coconut_tail_call_of(whole.extract)(e)  #616 (line in Coconut source)


            if not _coconut_match_check_5:  #611 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def extract', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_5 is None and _coconut_match_left_out_5)  #611 (line in Coconut source)




    return Decoder(extract, whole.expected)  #618 (line in Coconut source)


# Encoders:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(union_)  #597 (line in Coconut source)


def _encoder(  #624 (line in Coconut source)
    embed: _coconut.typing.Callable[[T.Any], Expr],  #625 (line in Coconut source)
    declared: Expr  #626 (line in Coconut source)
    ) -> Encoder[T.Any]:  #627 (line in Coconut source)
    return Encoder(embed, declared)  #627 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_encoder)  #624 (line in Coconut source)


@_coconut_tco  #630 (line in Coconut source)
def _written_time(t: TimeOfDay) -> Expr:  #630 (line in Coconut source)
    _coconut_where_digits_0 = f"{int(_Fraction(t.todSec) % 1 * 10**12):012}"  #633 (line in Coconut source)


    return _coconut_tail_call_of(TimeLiteral)(  #630 (line in Coconut source)
        t.todHour, t.todMin, int(t.todSec // 1), _coconut_where_digits_0.rstrip("0"))  #631 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_written_time)  #630 (line in Coconut source)


def _encoded_list(inner: Encoder[T.Any]) -> Encoder[T.Any]:  #636 (line in Coconut source)
    declared = App(D.List, inner.declared)  #637 (line in Coconut source)
    return Encoder(  #638 (line in Coconut source)
        lambda xs: (lambda found: ListLit(None if found else declared, found))(  #639 (line in Coconut source)
            tuple(map(inner.embed, xs))),  #640 (line in Coconut source)
        declared)  #642 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_encoded_list)  #636 (line in Coconut source)


def _encoded_maybe(inner: Encoder[T.Any]) -> Encoder[T.Any]:  #646 (line in Coconut source)
    return Encoder(  #646 (line in Coconut source)
        _coconut_partial(maybe, App(Builtin("None"), inner.declared), _coconut_base_compose(inner.embed, (Some, 0, False))),  #647 (line in Coconut source)
        App(D.Optional, inner.declared))  #648 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_encoded_maybe)  #646 (line in Coconut source)


def _encoded_fields(  #652 (line in Coconut source)
    encoders: T.Mapping[str, Encoder[T.Any]],  #653 (line in Coconut source)
    split: _coconut.typing.Callable[[T.Any], _coconut.typing.Iterable[T.Any]]  #654 (line in Coconut source)
    ) -> Encoder[T.Any]:  #655 (line in Coconut source)
    """An encoder of a record, from an encoder for each field, and what gives all of the values."""  #656 (line in Coconut source)
    return Encoder(  #657 (line in Coconut source)
        lambda x: RecordLit({  #658 (line in Coconut source)
                name: encoder.embed(y)  #660 (line in Coconut source)
                for (name, encoder), y in zip(encoders.items(), split(x))}),  #661 (line in Coconut source)
        Record({name: encoder.declared for name, encoder in encoders.items()}))  #664 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_encoded_fields)  #652 (line in Coconut source)


def _encoded_alternatives(  #668 (line in Coconut source)
    encoders: T.Mapping[str, _coconut.typing.Optional[Encoder[T.Any]]],  #669 (line in Coconut source)
    split: _coconut.typing.Callable[[T.Any], (_coconut.typing.Tuple[str, T.Any])]  #670 (line in Coconut source)
    ) -> Encoder[T.Any]:  #671 (line in Coconut source)
    """An encoder of a union, from an encoder for each alternative, and what gives a value's name, and what's in it."""  #672 (line in Coconut source)
    declared = Union({  #673 (line in Coconut source)
            name: encoder.declared if encoder is not None else None  #675 (line in Coconut source)
            for name, encoder in encoders.items()})  #676 (line in Coconut source)

    @_coconut_tco  #680 (line in Coconut source)
    def embed(x: T.Any) -> Expr:  #680 (line in Coconut source)
        name, value = split(x)  #681 (line in Coconut source)
        encoder = encoders[name]  #682 (line in Coconut source)
        if encoder is None:  #685 (line in Coconut source)
            return _coconut_tail_call_of(Field)(declared, name)  #685 (line in Coconut source)
        return _coconut_tail_call_of(App)(Field(declared, name), encoder.embed(value))  #686 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(embed, None, lambda: {"T": lambda: T, "Expr": lambda: Expr})  #680 (line in Coconut source)


    return Encoder(embed, declared)  #689 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_encoded_alternatives)  #668 (line in Coconut source)


_coconut_typevar_A_19 = _coconut.typing.TypeVar("_coconut_typevar_A_19", infer_variance=True)  #692 (line in Coconut source)
if TYPE_CHECKING:  #692 (line in Coconut source)
    class _coconut_data_fields_RecordEncoder(_coconut.typing.Tuple['T.Mapping[str, Encoder[T.Any]]', '_coconut.typing.Callable[[_coconut_typevar_A_19], _coconut.typing.Sequence[T.Any]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_19]):  #692 (line in Coconut source)
        __match_args__ = ('encoders', 'split')  #692 (line in Coconut source)
        def __new__(cls, encoders: 'T.Mapping[str, Encoder[T.Any]]', split: '_coconut.typing.Callable[[_coconut_typevar_A_19], _coconut.typing.Sequence[T.Any]]'):  #692 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #692 (line in Coconut source)
        @_coconut.property  #692 (line in Coconut source)
        def encoders(self) -> 'T.Mapping[str, Encoder[T.Any]]':  #692 (line in Coconut source)
            raise _coconut.NotImplementedError()  #692 (line in Coconut source)
        @_coconut.property  #692 (line in Coconut source)
        def split(self) -> '_coconut.typing.Callable[[_coconut_typevar_A_19], _coconut.typing.Sequence[T.Any]]':  #692 (line in Coconut source)
            raise _coconut.NotImplementedError()  #692 (line in Coconut source)
else:  #692 (line in Coconut source)
    class _coconut_data_fields_RecordEncoder(_coconut.NamedTuple("RecordEncoder", [("encoders", 'T.Mapping[str, Encoder[T.Any]]'), ("split", '_coconut.typing.Callable[[_coconut_typevar_A_19], _coconut.typing.Sequence[T.Any]]')]), _coconut.typing.Generic[_coconut_typevar_A_19]):  #692 (line in Coconut source)
        __slots__ = ()  #692 (line in Coconut source)
class RecordEncoder(_coconut_data_fields_RecordEncoder[_coconut_typevar_A_19], _coconut.typing.Generic[_coconut_typevar_A_19]):  #692 (line in Coconut source)
    """
    newtype RecordEncoder a
    -- a Divisible of fields, which recordEncoder makes an Encoder from:

        recordEncoder(encodeField(str, "host") >*< encodeField(int, "port"))     # an encoder of pairs
    """  #698 (line in Coconut source)

    __slots__ = ()  #692 (line in Coconut source)
    _coconut_is_data = True  #692 (line in Coconut source)
    __match_args__ = ('encoders', 'split')  #692 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #692 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #692 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #692 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #692 (line in Coconut source)
    def __eq__(self, other):  #692 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #692 (line in Coconut source)
    def __hash__(self):  #692 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #692 (line in Coconut source)
    if not TYPE_CHECKING:  #692 (line in Coconut source)
        encoders: T.Mapping[str, Encoder[T.Any]]  #692 (line in Coconut source)
        split: _coconut.typing.Callable[[_coconut_typevar_A_19], _coconut.typing.Sequence[T.Any]]  #692 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #692 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #692 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #692 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #692 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #692 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #692 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (encoders, split,) = _coconut.data_field_getters(2)  #692 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #692 (line in Coconut source)

    def __contramap__(  #700 (line in Coconut source)
        self,  #701 (line in Coconut source)
        func: _coconut.typing.Callable[[T.Any], T.Any]  #702 (line in Coconut source)
        ) -> RecordEncoder[T.Any]:  #703 (line in Coconut source)
        return RecordEncoder(  #703 (line in Coconut source)
            self.encoders, _coconut_base_compose(func, (self.split, 0, False)))  #704 (line in Coconut source)


    def __divide__(  #707 (line in Coconut source)
        self,  #708 (line in Coconut source)
        func: _coconut.typing.Callable[[T.Any], (_coconut.typing.Tuple[T.Any, T.Any])],  #709 (line in Coconut source)
        other: RecordEncoder[T.Any]  #710 (line in Coconut source)
        ) -> RecordEncoder[T.Any]:  #711 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #712 (line in Coconut source)
        def _coconut_lambda_1(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #712 (line in Coconut source)
            if TYPE_CHECKING:  #712 (line in Coconut source)
                _coconut_match_set_name_x = _coconut.unmatched  #712 (line in Coconut source)
                _coconut_match_set_name_y = _coconut.unmatched  #712 (line in Coconut source)
                x = _coconut.unmatched  #714 (line in Coconut source)
                y = _coconut.unmatched  #714 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #712 (line in Coconut source)
            if not TYPE_CHECKING and (_coconut_match_first_arg is not _coconut_sentinel):  #712 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #712 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #712 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #712 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, y))', _coconut_match_args, _coconut_match_kwargs)  #712 (line in Coconut source)
            _coconut_match_temp_86 = _coconut_match_args[0]  #712 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_86, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_86, _coconut.list) or _coconut.isinstance(_coconut_match_temp_86, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_86, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_86) == 2)):  #712 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, y))', _coconut_match_args, _coconut_match_kwargs)  #712 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_86[0]  #712 (line in Coconut source)
            _coconut_match_set_name_y = _coconut_match_temp_86[1]  #712 (line in Coconut source)
            if _coconut_match_kwargs:  #712 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, y))', _coconut_match_args, _coconut_match_kwargs)  #712 (line in Coconut source)
            x = _coconut_match_set_name_x  #712 (line in Coconut source)
            y = _coconut_match_set_name_y  #712 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_86, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_86, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_86, _coconut.str_like_types)):  #712 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((x, y))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #712 (line in Coconut source)
            return [*self.split(x), *other.split(y)]  #714 (line in Coconut source)

        return RecordEncoder(  #712 (line in Coconut source)
            {**self.encoders, **other.encoders},  #713 (line in Coconut source)
            _coconut_base_compose(func, ((_coconut_lambda_1), 0, False)))  #714 (line in Coconut source)


    @staticmethod  #717 (line in Coconut source)
    def __conquer__() -> RecordEncoder[T.Any]:  #718 (line in Coconut source)
        return RecordEncoder({}, const([]))  #718 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('encoders', 'split'))  #718 (line in Coconut source)

_coconut_typevar_A_20 = _coconut.typing.TypeVar("_coconut_typevar_A_20", infer_variance=True)  #721 (line in Coconut source)

@_coconut_tco  #724 (line in Coconut source)
def encodeField(tp: TypeForm[_coconut_typevar_A_20], name: str) -> RecordEncoder[_coconut_typevar_A_20]:  #721 (line in Coconut source)
    """
    encodeField :: ToDhall a => Text -> RecordEncoder a
    """  #724 (line in Coconut source)
    return _coconut_tail_call_of(encodeFieldWith)(name, inject(tp))  #725 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodeField)  #721 (line in Coconut source)


_coconut_typevar_A_21 = _coconut.typing.TypeVar("_coconut_typevar_A_21", infer_variance=True)  #728 (line in Coconut source)

def encodeFieldWith(name: str, encoder: Encoder[_coconut_typevar_A_21]) -> RecordEncoder[_coconut_typevar_A_21]:  #728 (line in Coconut source)
    """
    encodeFieldWith :: Text -> Encoder a -> RecordEncoder a
    """  #731 (line in Coconut source)
    return RecordEncoder({name: encoder}, lambda x: [x,])  #732 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodeFieldWith)  #728 (line in Coconut source)


_coconut_typevar_A_22 = _coconut.typing.TypeVar("_coconut_typevar_A_22", infer_variance=True)  #735 (line in Coconut source)

@_coconut_tco  #738 (line in Coconut source)
def recordEncoder(encoder: RecordEncoder[_coconut_typevar_A_22]) -> Encoder[_coconut_typevar_A_22]:  #735 (line in Coconut source)
    """
    recordEncoder :: RecordEncoder a -> Encoder a
    """  #738 (line in Coconut source)
    return _coconut_tail_call_of(_encoded_fields)(encoder.encoders, encoder.split)  #739 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(recordEncoder)  #735 (line in Coconut source)


@_coconut_tco  #742 (line in Coconut source)
def _coconut_op_U3e_U2a_U3c(x: RecordEncoder[T.Any], y: RecordEncoder[T.Any]) -> RecordEncoder[T.Any]:  #742 (line in Coconut source)
    """
    (>*<) :: Divisible f => f a -> f b -> f (a, b)
    """  #745 (line in Coconut source)
    return _coconut_tail_call_of(divided)(x, y)  #746 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3e_U2a_U3c)  #742 (line in Coconut source)


_coconut_typevar_A_23 = _coconut.typing.TypeVar("_coconut_typevar_A_23", infer_variance=True)  #749 (line in Coconut source)
if TYPE_CHECKING:  #749 (line in Coconut source)
    class _coconut_data_fields_UnionEncoder(_coconut.typing.Tuple['T.Mapping[str, _coconut.typing.Optional[Encoder[T.Any]]]', '_coconut.typing.Callable[[_coconut_typevar_A_23], (_coconut.typing.Tuple[str, T.Any])]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_23]):  #749 (line in Coconut source)
        __match_args__ = ('encoders', 'split')  #749 (line in Coconut source)
        def __new__(cls,  #749 (line in Coconut source)
            encoders: 'T.Mapping[str, _coconut.typing.Optional[Encoder[T.Any]]]',  #750 (line in Coconut source)
            split: '_coconut.typing.Callable[[_coconut_typevar_A_23], (_coconut.typing.Tuple[str, T.Any])]'):  #751 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #749 (line in Coconut source)
        @_coconut.property  #749 (line in Coconut source)
        def encoders(self) -> 'T.Mapping[str, _coconut.typing.Optional[Encoder[T.Any]]]':  #749 (line in Coconut source)
            raise _coconut.NotImplementedError()  #749 (line in Coconut source)
        @_coconut.property  #749 (line in Coconut source)
        def split(self) -> '_coconut.typing.Callable[[_coconut_typevar_A_23], (_coconut.typing.Tuple[str, T.Any])]':  #749 (line in Coconut source)
            raise _coconut.NotImplementedError()  #749 (line in Coconut source)
else:  #749 (line in Coconut source)
    class _coconut_data_fields_UnionEncoder(_coconut.NamedTuple("UnionEncoder", [("encoders", 'T.Mapping[str, _coconut.typing.Optional[Encoder[T.Any]]]'), ("split", '_coconut.typing.Callable[[_coconut_typevar_A_23], (_coconut.typing.Tuple[str, T.Any])]')]), _coconut.typing.Generic[_coconut_typevar_A_23]):  #749 (line in Coconut source)
        __slots__ = ()  #749 (line in Coconut source)
class UnionEncoder(_coconut_data_fields_UnionEncoder[_coconut_typevar_A_23], _coconut.typing.Generic[_coconut_typevar_A_23]):  #749 (line in Coconut source)
    """
    newtype UnionEncoder a
    -- alternatives, which >|< joins, and unionEncoder makes an Encoder from:

        unionEncoder(encodeConstructor(str, "Name") >|< encodeConstructor(int, "Number"))    # an encoder of Eithers
    """  #758 (line in Coconut source)

    __slots__ = ()  #749 (line in Coconut source)
    _coconut_is_data = True  #749 (line in Coconut source)
    __match_args__ = ('encoders', 'split')  #749 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #749 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #749 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #749 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #749 (line in Coconut source)
    def __eq__(self, other):  #749 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #749 (line in Coconut source)
    def __hash__(self):  #749 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #749 (line in Coconut source)
    if not TYPE_CHECKING:  #749 (line in Coconut source)
        encoders: T.Mapping[str, _coconut.typing.Optional[Encoder[T.Any]]]  #749 (line in Coconut source)
        split: _coconut.typing.Callable[[_coconut_typevar_A_23], (_coconut.typing.Tuple[str, T.Any])]  #749 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #749 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #749 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #749 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #749 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #749 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #749 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (encoders, split,) = _coconut.data_field_getters(2)  #749 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #749 (line in Coconut source)

    def __contramap__(self, func: _coconut.typing.Callable[[T.Any], T.Any]) -> UnionEncoder[T.Any]:  #760 (line in Coconut source)
        return UnionEncoder(  #760 (line in Coconut source)
            self.encoders, _coconut_base_compose(func, (self.split, 0, False)))  #761 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('encoders', 'split'))  #760 (line in Coconut source)

_coconut_typevar_A_24 = _coconut.typing.TypeVar("_coconut_typevar_A_24", infer_variance=True)  #765 (line in Coconut source)

@_coconut_tco  #768 (line in Coconut source)
def encodeConstructor(tp: TypeForm[_coconut_typevar_A_24], name: str) -> UnionEncoder[_coconut_typevar_A_24]:  #765 (line in Coconut source)
    """
    encodeConstructor :: ToDhall a => Text -> UnionEncoder a
    """  #768 (line in Coconut source)
    return _coconut_tail_call_of(encodeConstructorWith)(name, inject(tp))  #769 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodeConstructor)  #765 (line in Coconut source)


_coconut_typevar_A_25 = _coconut.typing.TypeVar("_coconut_typevar_A_25", infer_variance=True)  #772 (line in Coconut source)

def encodeConstructorWith(name: str, encoder: Encoder[_coconut_typevar_A_25]) -> UnionEncoder[_coconut_typevar_A_25]:  #772 (line in Coconut source)
    """
    encodeConstructorWith :: Text -> Encoder a -> UnionEncoder a
    -- an alternative (which doesn't have a value if it's a unit)
    """  #776 (line in Coconut source)
    return UnionEncoder(  #777 (line in Coconut source)
        {name: None if encoder.declared == Record({}) else encoder}, lambda x: (name, x))  #778 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodeConstructorWith)  #772 (line in Coconut source)


def _coconut_op_U3e_U7c_U3c(x: UnionEncoder[T.Any],  #783 (line in Coconut source)
    y: UnionEncoder[T.Any]) -> UnionEncoder[Either[T.Any, T.Any]]:  #784 (line in Coconut source)
    """
    (>|<) :: UnionEncoder a -> UnionEncoder b -> UnionEncoder (Either a b)
    """  #787 (line in Coconut source)
    return UnionEncoder({**x.encoders, **y.encoders}, _coconut_partial(either, x.split, y.split))  #788 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3e_U7c_U3c)  #782 (line in Coconut source)


_coconut_typevar_A_26 = _coconut.typing.TypeVar("_coconut_typevar_A_26", infer_variance=True)  #791 (line in Coconut source)

@_coconut_tco  #794 (line in Coconut source)
def unionEncoder(encoder: UnionEncoder[_coconut_typevar_A_26]) -> Encoder[_coconut_typevar_A_26]:  #791 (line in Coconut source)
    """
    unionEncoder :: UnionEncoder a -> Encoder a
    """  #794 (line in Coconut source)
    return _coconut_tail_call_of(_encoded_alternatives)(encoder.encoders, encoder.split)  #795 (line in Coconut source)


# By type:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unionEncoder)  #791 (line in Coconut source)


class _coconut_union_SingletonConstructors(_coconut.union_base):  #801 (line in Coconut source)
    """
    data SingletonConstructors = Bare | Wrapped
    -- whether a union's constructor with one field has its value by itself, or
    --  in a record (Haskell's Smart, which wraps it only if the field has a
    --  name, is Wrapped here, since every field does)
    """  #807 (line in Coconut source)
    __slots__ = ()  #801 (line in Coconut source)
    if TYPE_CHECKING:  #801 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Bare], _coconut.typing.Type[Wrapped]], ...]]'  #801 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_SingletonConstructors]]'  #801 (line in Coconut source)
    else:  #801 (line in Coconut source)
        _coconut_union_variants = ('Bare', 'Wrapped')  #801 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_SingletonConstructors = _coconut.class_named(_coconut_py_str('SingletonConstructors'))(_coconut_union_SingletonConstructors)  #801 (line in Coconut source)
class Bare(_coconut_union_SingletonConstructors, _coconut.collections.namedtuple("Bare", ()), _coconut.union_variant):  #808 (line in Coconut source)
    __slots__ = ()  #808 (line in Coconut source)
    _coconut_is_data = True  #808 (line in Coconut source)
    __match_args__ = ()  #808 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #808 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #808 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #808 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #808 (line in Coconut source)
    def __eq__(self, other):  #808 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #808 (line in Coconut source)
    def __hash__(self):  #808 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #808 (line in Coconut source)
    if not TYPE_CHECKING:  #808 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #808 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #808 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #808 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #808 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #808 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #808 (line in Coconut source)

class Wrapped(_coconut_union_SingletonConstructors, _coconut.collections.namedtuple("Wrapped", ()), _coconut.union_variant):  #809 (line in Coconut source)
    __slots__ = ()  #809 (line in Coconut source)
    _coconut_is_data = True  #809 (line in Coconut source)
    __match_args__ = ()  #809 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #809 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #809 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #809 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #809 (line in Coconut source)
    def __eq__(self, other):  #809 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #809 (line in Coconut source)
    def __hash__(self):  #809 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #809 (line in Coconut source)
    if not TYPE_CHECKING:  #809 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #809 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #809 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #809 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #809 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #809 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #809 (line in Coconut source)



if TYPE_CHECKING:  #801 (line in Coconut source)
    SingletonConstructors: _coconut.typing.TypeAlias = Bare | Wrapped  #801 (line in Coconut source)
else:  #801 (line in Coconut source)
    _coconut_union_SingletonConstructors.__union_variants__ = (Bare, Wrapped)  #801 (line in Coconut source)
    _coconut_union_SingletonConstructors.__union__ = _coconut_union_SingletonConstructors  #801 (line in Coconut source)
    SingletonConstructors = _coconut_union_SingletonConstructors  #801 (line in Coconut source)

class InterpretOptions(_coconut.NamedTuple("InterpretOptions", [("fieldModifier", '_coconut.typing.Callable[[str], str]'), ("constructorModifier", '_coconut.typing.Callable[[str], str]'), ("singletonConstructors", 'SingletonConstructors')])):  #812 (line in Coconut source)
    """
    data InterpretOptions = InterpretOptions
        { fieldModifier :: Text -> Text, constructorModifier :: Text -> Text, singletonConstructors :: SingletonConstructors }
    -- the names in Dhall for the names of a type's fields and constructors
    """  #821 (line in Coconut source)


    #: defaultInterpretOptions :: InterpretOptions
    __slots__ = ()  #812 (line in Coconut source)
    _coconut_is_data = True  #812 (line in Coconut source)
    __match_args__ = ('fieldModifier', 'constructorModifier', 'singletonConstructors')  #812 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #812 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #812 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #812 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #812 (line in Coconut source)
    def __eq__(self, other):  #812 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #812 (line in Coconut source)
    def __hash__(self):  #812 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #812 (line in Coconut source)
    if not TYPE_CHECKING:  #812 (line in Coconut source)
        fieldModifier: _coconut.typing.Callable[[str], str]  #812 (line in Coconut source)
        constructorModifier: _coconut.typing.Callable[[str], str]  #812 (line in Coconut source)
        singletonConstructors: SingletonConstructors  #812 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #812 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #812 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #812 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #812 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #812 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (fieldModifier, constructorModifier, singletonConstructors,) = _coconut.data_field_getters(3)  #812 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #812 (line in Coconut source)
    def __new__(cls,  #812 (line in Coconut source)
        fieldModifier: _coconut.typing.Callable[[str], str]=ident,  #813 (line in Coconut source)
        constructorModifier: _coconut.typing.Callable[[str], str]=ident,  #814 (line in Coconut source)
        singletonConstructors: SingletonConstructors=Wrapped()):  #815 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (fieldModifier, constructorModifier, singletonConstructors))  #812 (line in Coconut source)
    if not TYPE_CHECKING:  #812 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2]}  #812 (line in Coconut source)
        _field_defaults = {"fieldModifier": __new__.__defaults__[0], "constructorModifier": __new__.__defaults__[1], "singletonConstructors": __new__.__defaults__[2]}  #812 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('fieldModifier', 'constructorModifier', 'singletonConstructors'))  #812 (line in Coconut source)

defaultInterpretOptions = InterpretOptions()  #825 (line in Coconut source)

if TYPE_CHECKING:  # to and from the same type  #827 (line in Coconut source)
    _Both = _coconut.TypeAliasType("_Both", '(_coconut.typing.Tuple[Decoder[T.Any], Encoder[T.Any]])')  # type: _coconut.typing.TypeAlias  # to and from the same type  #827 (line in Coconut source)
else:  # to and from the same type  #827 (line in Coconut source)
    _Both = _coconut_type_alias('_Both', '(_coconut.typing.Tuple[Decoder[T.Any], Encoder[T.Any]])', _coconut.globals())  # to and from the same type  #827 (line in Coconut source)

if TYPE_CHECKING:  # the types that this one is inside of, with their variables' names  #828 (line in Coconut source)
    _Above = _coconut.TypeAliasType("_Above", 'T.Mapping[T.Any, (_coconut.typing.Tuple[str, _coconut.typing.Callable[[], _Both]])]')  # type: _coconut.typing.TypeAlias  # the types that this one is inside of, with their variables' names  #828 (line in Coconut source)
else:  # the types that this one is inside of, with their variables' names  #828 (line in Coconut source)
    _Above = _coconut_type_alias('_Above', 'T.Mapping[T.Any, (_coconut.typing.Tuple[str, _coconut.typing.Callable[[], _Both]])]', _coconut.globals())  # the types that this one is inside of, with their variables' names  #828 (line in Coconut source)



_coconut_typevar_A_27 = _coconut.typing.TypeVar("_coconut_typevar_A_27", infer_variance=True)  #831 (line in Coconut source)

def auto(tp: TypeForm[_coconut_typevar_A_27]) -> Decoder[_coconut_typevar_A_27]:  #831 (line in Coconut source)
    """
    auto :: FromDhall a => Decoder a
    """  #834 (line in Coconut source)
    return _both({}, tp)[0]  #835 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(auto)  #831 (line in Coconut source)


_coconut_typevar_A_28 = _coconut.typing.TypeVar("_coconut_typevar_A_28", infer_variance=True)  #838 (line in Coconut source)

def inject(tp: TypeForm[_coconut_typevar_A_28]) -> Encoder[_coconut_typevar_A_28]:  #838 (line in Coconut source)
    """
    inject :: ToDhall a => Encoder a
    """  #841 (line in Coconut source)
    return _both({}, tp)[1]  #842 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(inject)  #838 (line in Coconut source)


_coconut_typevar_A_29 = _coconut.typing.TypeVar("_coconut_typevar_A_29", infer_variance=True)  #845 (line in Coconut source)

@_coconut_tco  #849 (line in Coconut source)
def genericAuto(tp: TypeForm[_coconut_typevar_A_29]) -> Decoder[_coconut_typevar_A_29]:  #845 (line in Coconut source)
    """
    genericAuto :: (Generic a, GenericFromDhall a (Rep a)) => Decoder a
    -- from a type's fields, even if it defines __fromDhall__
    """  #849 (line in Coconut source)
    return _coconut_tail_call_of(genericAutoWith)(defaultInterpretOptions, tp)  #850 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(genericAuto)  #845 (line in Coconut source)


_coconut_typevar_A_30 = _coconut.typing.TypeVar("_coconut_typevar_A_30", infer_variance=True)  #853 (line in Coconut source)

def genericAutoWith(options: InterpretOptions, tp: TypeForm[_coconut_typevar_A_30]) -> Decoder[_coconut_typevar_A_30]:  #853 (line in Coconut source)
    """
    genericAutoWith :: (Generic a, GenericFromDhall a (Rep a)) => InterpretOptions -> Decoder a
    """  #856 (line in Coconut source)
    return _knotted(options, {}, *type_parts(tp))[0]  #857 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(genericAutoWith)  #853 (line in Coconut source)


_coconut_typevar_A_31 = _coconut.typing.TypeVar("_coconut_typevar_A_31", infer_variance=True)  #860 (line in Coconut source)

@_coconut_tco  #863 (line in Coconut source)
def genericToDhall(tp: TypeForm[_coconut_typevar_A_31]) -> Encoder[_coconut_typevar_A_31]:  #860 (line in Coconut source)
    """
    genericToDhall :: (Generic a, GenericToDhall (Rep a)) => Encoder a
    """  #863 (line in Coconut source)
    return _coconut_tail_call_of(genericToDhallWith)(defaultInterpretOptions, tp)  #864 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(genericToDhall)  #860 (line in Coconut source)


_coconut_typevar_A_32 = _coconut.typing.TypeVar("_coconut_typevar_A_32", infer_variance=True)  #867 (line in Coconut source)

def genericToDhallWith(options: InterpretOptions, tp: TypeForm[_coconut_typevar_A_32]) -> Encoder[_coconut_typevar_A_32]:  #867 (line in Coconut source)
    """
    genericToDhallWith :: (Generic a, GenericToDhall (Rep a)) => InterpretOptions -> Encoder a
    """  #870 (line in Coconut source)
    return _knotted(options, {}, *type_parts(tp))[1]  #871 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(genericToDhallWith)  #867 (line in Coconut source)


@_coconut_tco  #874 (line in Coconut source)
def _both(above: _Above, tp: T.Any) -> _Both:  #874 (line in Coconut source)
    return _coconut_tail_call_of(_by_type)(above, *type_parts(tp))  #874 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_both)  #874 (line in Coconut source)


_simple: T.Dict[T.Any, _Both] = {  #877 (line in Coconut source)
    bool: (bool_, _encoder(BoolLit, D.Bool)),  #878 (line in Coconut source)
    Natural: (natural, _encoder(_coconut_base_compose(int, (NaturalLit, 0, False)), D.Natural)),  #879 (line in Coconut source)
    int: (int_, _encoder(IntegerLit, D.Integer)),  #880 (line in Coconut source)
    float: (double, _encoder(_coconut_base_compose(float, (DoubleLit, 0, False)), D.Double)),  #881 (line in Coconut source)
    Scientific: (scientific, _encoder(_coconut_base_compose(float, (DoubleLit, 0, False)), D.Double)),  #882 (line in Coconut source)
    str: (strictText, _encoder(_coconut_partial(TextLit, ()), D.Text)),  #883 (line in Coconut source)
    bytes: (strictBytes, _encoder(BytesLit, D.Bytes)),  #884 (line in Coconut source)
    Day: (day, _encoder(_coconut_base_compose(toGregorian, (DateLiteral, 1, False)), D.Date)),  #885 (line in Coconut source)
    TimeOfDay: (timeOfDay, _encoder(_written_time, D.Time)),  #886 (line in Coconut source)
    TimeZone: (timeZone, _encoder(_coconut_base_compose(((lambda _coconut_obj: _coconut_obj.timeZoneMinutes) if TYPE_CHECKING else _coconut.operator.attrgetter("timeZoneMinutes")), (TimeZoneLiteral, 0, False)), D.TimeZone))}  #887 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #877 (line in Coconut source)

_local_encoder = _encoded_fields(  #890 (line in Coconut source)
    {"date": _simple[Day][1], "time": _simple[TimeOfDay][1]}, ident)  #891 (line in Coconut source)
_zoned_encoder = _encoded_fields({  #893 (line in Coconut source)
        "date": _simple[Day][1],  #895 (line in Coconut source)
        "time": _simple[TimeOfDay][1],  #896 (line in Coconut source)
        "timeZone": _simple[TimeZone][1]},  #897 (line in Coconut source)
    lambda t: [*t.zonedTimeToLocalTime, t.zonedTimeZone])  #899 (line in Coconut source)

_times: T.Dict[T.Any, _Both] = {  #902 (line in Coconut source)
    LocalTime: (localTime, _local_encoder),  #903 (line in Coconut source)
    ZonedTime: (zonedTime, _zoned_encoder),  #904 (line in Coconut source)
    UTCTime: (utcTime, _zoned_encoder.__contramap__(_coconut_partial(utcToZonedTime, utc)))}  #905 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #902 (line in Coconut source)

@_coconut_tco  #908 (line in Coconut source)
def _coconut_where__to_python_time_0(t: TimeOfDay) -> _datetime.time:  #919 (line in Coconut source)
    return _coconut_tail_call_of(_datetime.time)(  #920 (line in Coconut source)
        t.todHour, t.todMin, int(t.todSec // 1), int(t.todSec % 1 * 10**6))  #921 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where__to_python_time_0)  #919 (line in Coconut source)


@_coconut_tco  #924 (line in Coconut source)
def _coconut_where__from_python_time_0(t: _datetime.time) -> TimeOfDay:  #924 (line in Coconut source)
    return _coconut_tail_call_of(TimeOfDay)(t.hour, t.minute, _seconds(t.second, f"{t.microsecond:06}"))  #925 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where__from_python_time_0)  #924 (line in Coconut source)


_python_types: T.Dict[T.Any, (_coconut.typing.Tuple[T.Any, _coconut.typing.Callable[[T.Any], T.Any], _coconut.typing.Callable[[T.Any], T.Any]])] = {  #908 (line in Coconut source)
    _datetime.date: (  #909 (line in Coconut source)
        Day, _coconut_base_compose(toGregorian, (_datetime.date, 1, False)), lambda d: fromGregorian(d.year, d.month, d.day)),  #910 (line in Coconut source)
    _datetime.time: (TimeOfDay, _coconut_where__to_python_time_0, _coconut_where__from_python_time_0),  #912 (line in Coconut source)
    _datetime.timezone: (  #913 (line in Coconut source)
        TimeZone,  #914 (line in Coconut source)
        lambda zone: _datetime.timezone(_datetime.timedelta(minutes=zone.timeZoneMinutes)),  #915 (line in Coconut source)
        lambda zone: TimeZone(zone.utcoffset(None) // _datetime.timedelta(minutes=1)))}  #916 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #908 (line in Coconut source)

def _python_datetime() -> _Both:  #928 (line in Coconut source)
    """A datetime, which has a time zone if the record does."""  #929 (line in Coconut source)
    (date, date_), (time, time_), (zone, zone_) = [  #930 (line in Coconut source)
        _both({}, tp) for tp in (_datetime.date, _datetime.time, _datetime.timezone)]  #931 (line in Coconut source)
    local = fields({"date": date, "time": time}, lambda xs: _datetime.datetime.combine(*xs))  #933 (line in Coconut source)
    zoned = fields(  #934 (line in Coconut source)
        {"date": date, "time": time, "timeZone": zone},  #935 (line in Coconut source)
        lambda xs: _datetime.datetime.combine(*xs))  #936 (line in Coconut source)
    local_ = _encoded_fields({"date": date_, "time": time_}, lambda t: [t.date(), t.time()])  #938 (line in Coconut source)
    zoned_ = _encoded_fields(  #939 (line in Coconut source)
        {"date": date_, "time": time_, "timeZone": zone_},  #940 (line in Coconut source)
        lambda t: [t.date(), t.time(), t.tzinfo])  #941 (line in Coconut source)
    return (  #943 (line in Coconut source)
        Decoder(  #944 (line in Coconut source)
            lambda e: (  #945 (line in Coconut source)
                zoned if (isinstance)(e, RecordLit) and "timeZone" in e.fields else local  #946 (line in Coconut source)
            ).extract(e),  #947 (line in Coconut source)
            Op("?", local.expected, zoned.expected)),  #948 (line in Coconut source)
        Encoder(lambda t: (local_ if t.tzinfo is None else zoned_).embed(t), local_.declared))  #950 (line in Coconut source)


#: Collections, with the function that makes one from a decoder of what's in it.
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_python_datetime)  #928 (line in Coconut source)


_collections: T.Dict[T.Any, _coconut.typing.Callable[[Decoder[T.Any]], Decoder[T.Any]]] = {  #955 (line in Coconut source)
    list: list_,  #956 (line in Coconut source)
    T.Sequence: list_,  #957 (line in Coconut source)
    T.Iterable: list_,  #958 (line in Coconut source)
    Seq: sequence,  #959 (line in Coconut source)
    NonEmpty: nonEmpty,  #960 (line in Coconut source)
    set: _coconut_base_compose(list_, (((lambda _coconut_obj: _coconut_obj.__fmap__(set)) if TYPE_CHECKING else _coconut.operator.methodcaller("__fmap__", set)), 0, False)),  #961 (line in Coconut source)
    frozenset: setIgnoringDuplicates,  #962 (line in Coconut source)
    T.AbstractSet: setIgnoringDuplicates}  #963 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #955 (line in Coconut source)
_abstract = {(tp if (__coconut_none_coalesce_0__ := T.get_origin(tp)) is None else __coconut_none_coalesce_0__): con for tp, con in _collections.items()}  #965 (line in Coconut source)


def _key(origin: T.Any, args: T.Tuple[T.Any, ...]) -> T.Any:  #968 (line in Coconut source)
    """What a type is known by (a function's arguments are in a list, which doesn't have a hash)."""  #969 (line in Coconut source)
    return (origin, tuple((tuple(arg) if (_coconut.isinstance)(arg, list) else arg for arg in args)))  #970 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_key)  #968 (line in Coconut source)


if TYPE_CHECKING:  #973 (line in Coconut source)
    @_coconut_tco  #973 (line in Coconut source)
    def _by_type(above: _Above, origin: T.Any, args: T.Tuple[T.Any, ...]) -> _Both:  #973 (line in Coconut source)

        _coconut_case_origin_0 = origin  #975 (line in Coconut source)
        if _key(_coconut_case_origin_0, args) in above:  #979 (line in Coconut source)
            return _inside(*above[_key(_coconut_case_origin_0, args)])  #980 (line in Coconut source)
        _coconut_case_origin_1 = origin  #981 (line in Coconut source)
        if _coconut_case_origin_1 in _simple:  #981 (line in Coconut source)
            return _simple[_coconut_case_origin_1]  #981 (line in Coconut source)
        _coconut_case_origin_2 = origin  #982 (line in Coconut source)
        if _coconut_case_origin_2 in _times:  #982 (line in Coconut source)
            return _times[_coconut_case_origin_2]  #982 (line in Coconut source)
        _coconut_case_origin_3 = _coconut_sentinel  #983 (line in Coconut source)
        if _coconut_case_origin_3 in _python_types:  #983 (line in Coconut source)
            _coconut_where_tp_0, _coconut_where_from__0, _coconut_where_to_0 = _python_types[_coconut_case_origin_3]  #985 (line in Coconut source)
            _coconut_where_decoder_0, _coconut_where_encoder_0 = _both({}, _coconut_where_tp_0)  #986 (line in Coconut source)
            return (_coconut_where_decoder_0.__fmap__(_coconut_where_from__0), _coconut_where_encoder_0.__contramap__(_coconut_where_to_0))  #984 (line in Coconut source)

        if _coconut.bool():  #987 (line in Coconut source)
            return _python_datetime()  #987 (line in Coconut source)
        if _coconut.bool():  #988 (line in Coconut source)
            return (dynamic, _unwritable(T.Any))  #988 (line in Coconut source)
        _coconut_case_above_0 = _coconut_case_origin_4 = _coconut_case_args_0 = _coconut_sentinel  #989 (line in Coconut source)
        if (defines)(_coconut_case_origin_4, "__fromDhall__") or (defines)(_coconut_case_origin_4, "__toDhall__"):  #993 (line in Coconut source)
            return _defined(_coconut_case_above_0, _coconut_case_origin_4, _coconut_case_args_0)  #995 (line in Coconut source)
        _coconut_case_origin_5 = _coconut_sentinel  #996 (line in Coconut source)
        if (_coconut.isinstance)(_coconut_case_origin_5, type) and (issubclass)(_coconut_case_origin_5, FixedInt):  #996 (line in Coconut source)
            return (bounded(_coconut_case_origin_5),  #997 (line in Coconut source)
                _encoder(  #998 (line in Coconut source)
                    _coconut_base_compose(int, ((IntegerLit if _coconut_case_origin_5._signed else NaturalLit), 0, False)),  #999 (line in Coconut source)
                    D.Integer if _coconut_case_origin_5._signed else D.Natural))  #1000 (line in Coconut source)
        _coconut_case_above_1 = _coconut_case_origin_6 = _coconut_case_args_1 = _coconut_sentinel  #1003 (line in Coconut source)
        if _coconut_case_origin_6 in (Maybe, Just, Nothing):  #1003 (line in Coconut source)
            _coconut_where_decoder_1, _coconut_where_encoder_1 = _both(_coconut_case_above_1, _coconut_case_args_1[0] if _coconut_case_args_1 else T.Any)  #1005 (line in Coconut source)
            return (maybe_(_coconut_where_decoder_1), _encoded_maybe(_coconut_where_encoder_1))  #1004 (line in Coconut source)

        _coconut_case_item_19 = origin  #1006 (line in Coconut source)
        if _coconut.bool():  #1006 (line in Coconut source)
            _coconut_case_above_2 = _coconut_case_args_2 = _coconut_sentinel  #1006 (line in Coconut source)
            if type(None) in _coconut_case_args_2:  #1006 (line in Coconut source)
                _coconut_where_decoder_2, _coconut_where_encoder_2 = _both(  #1012 (line in Coconut source)
                    _coconut_case_above_2, T.Union[tuple((arg for arg in _coconut_case_args_2 if arg is not type(None)))])  #1013 (line in Coconut source)
                return (maybe_(_coconut_where_decoder_2).__fmap__(_coconut_partial(maybe, None, ident)),  #1007 (line in Coconut source)
                    _encoded_maybe(_coconut_where_encoder_2).__contramap__(  #1008 (line in Coconut source)
                        lambda x: nothing if x is None else Just(x)))  #1009 (line in Coconut source)

        _coconut_case_above_3 = _coconut_case_origin_7 = _coconut_case_args_3 = _coconut_sentinel  #1015 (line in Coconut source)
        if _coconut_case_origin_7 in _abstract:  #1015 (line in Coconut source)
            _coconut_where_decoder_3, _coconut_where_encoder_3 = _both(_coconut_case_above_3, _coconut_case_args_3[0] if _coconut_case_args_3 else T.Any)  #1017 (line in Coconut source)
            return (_abstract[_coconut_case_origin_7](_coconut_where_decoder_3), _encoded_list(_coconut_where_encoder_3))  #1016 (line in Coconut source)

        _coconut_case_item_20 = origin  #1018 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((args,)))  #1018 (line in Coconut source)
        _coconut_case_item_21 = args  #1018 (line in Coconut source)
        if _coconut.bool():  #1018 (line in Coconut source)
            _coconut_case_above_4 = tp = _coconut_sentinel  #1018 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_21, _coconut.abc.Sequence)  #1018 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_21) == 2  #1018 (line in Coconut source)
            _coconut_case_item_22 = _coconut_case_item_21[1]  # pyright: ignore[reportGeneralTypeIssues]  #1018 (line in Coconut source)
            _coconut_where_decoder_4, _coconut_where_encoder_4 = _both(_coconut_case_above_4, tp)  #1021 (line in Coconut source)
            return (list_(_coconut_where_decoder_4).__fmap__(tuple), _encoded_list(_coconut_where_encoder_4))  #1019 (line in Coconut source)

        _coconut_case_item_23 = origin  #1022 (line in Coconut source)
        if _coconut.bool():  #1022 (line in Coconut source)
            _coconut_case_above_5 = _coconut_case_args_4 = _coconut_sentinel  #1022 (line in Coconut source)
            return _record_of(  #1022 (line in Coconut source)
                _coconut_case_above_5, {f"_{i}": arg for i, arg in enumerate(_coconut_case_args_4, 1)}, tuple)  #1023 (line in Coconut source)
        _coconut_case_above_6 = _coconut_case_origin_8 = _coconut_case_args_5 = _coconut_sentinel  #1025 (line in Coconut source)
        if (_coconut.isinstance)(_coconut_case_origin_8, type) and (issubclass)(_coconut_case_origin_8, T.Mapping):  #1029 (line in Coconut source)
            (_coconut_where_key_0, _coconut_where_key__0), (_coconut_where_value_0, _coconut_where_value__0) = [  #1037 (line in Coconut source)
                _both(_coconut_case_above_6, arg) for arg in _coconut_case_args_5 or (str, T.Any)]  #1038 (line in Coconut source)
            return (  #1031 (line in Coconut source)
                map_(_coconut_where_key_0, _coconut_where_value_0).__fmap__(ident if _coconut_case_origin_8 is _abc.Mapping else _coconut_case_origin_8),  #1032 (line in Coconut source)
                _encoded_list(  #1033 (line in Coconut source)
                    _encoded_fields({"mapKey": _coconut_where_key__0, "mapValue": _coconut_where_value__0}, ident)  #1034 (line in Coconut source)
                ).__contramap__(((lambda _coconut_obj: _coconut_obj.items()) if TYPE_CHECKING else _coconut.operator.methodcaller("items"))))  #1035 (line in Coconut source)

        if _coconut.bool():  #1040 (line in Coconut source)
            _coconut_case_above_7 = _coconut_case_args_6 = _coconut_sentinel  #1040 (line in Coconut source)
            return _function(_coconut_case_above_7, _coconut_case_args_6)  #1040 (line in Coconut source)
        _coconut_case_item_24 = origin  #1041 (line in Coconut source)
        if _coconut.bool():  #1041 (line in Coconut source)
            _coconut_case_above_8 = _coconut_case_args_7 = _coconut_sentinel  #1041 (line in Coconut source)
            return _generic(  #1041 (line in Coconut source)
                InterpretOptions(singletonConstructors=Bare()), _coconut_case_above_8, Either, _coconut_case_args_7)  #1042 (line in Coconut source)
        _coconut_case_above_9 = _coconut_case_origin_9 = _coconut_case_args_8 = _coconut_sentinel  #1044 (line in Coconut source)
        if (_coconut.isinstance)(_coconut_case_origin_9, type) and (issubclass)(_coconut_case_origin_9, Wrapper):  #1048 (line in Coconut source)
            _coconut_where_decoder_5, _coconut_where_encoder_5 = _both(  #1051 (line in Coconut source)
                _coconut_case_above_9, next(iter(field_types(_coconut_case_origin_9, _coconut_case_args_8).values())))  #1052 (line in Coconut source)
            return (_coconut_where_decoder_5.__fmap__(_coconut_case_origin_9), _coconut_where_encoder_5.__contramap__(((lambda _coconut_obj: _coconut_obj.unwrap()) if TYPE_CHECKING else _coconut.operator.methodcaller("unwrap"))))  #1050 (line in Coconut source)

        _coconut_case_origin_10 = _coconut_sentinel  #1054 (line in Coconut source)
        if (_coconut.isinstance)(_coconut_case_origin_10, type) and (issubclass)(_coconut_case_origin_10, _enum.Enum):  #1054 (line in Coconut source)
            return (alternatives(dict.fromkeys(_coconut_case_origin_10.__members__)).__fmap__(lambda name: _coconut_case_origin_10[name]),  #1055 (line in Coconut source)
                _encoded_alternatives(dict.fromkeys(_coconut_case_origin_10.__members__), lambda x: (x.name, None)))  #1056 (line in Coconut source)
        _coconut_case_above_10 = _coconut_case_origin_11 = _coconut_case_args_9 = _coconut_sentinel  #1058 (line in Coconut source)
        return _knotted(defaultInterpretOptions, _coconut_case_above_10, _coconut_case_origin_11, _coconut_case_args_9)  #1058 (line in Coconut source)


else:  #973 (line in Coconut source)
    @_coconut_tco  #973 (line in Coconut source)
    @_coconut_match_params('0 above, origin, args', {"above": '_Above', "origin": 'T.Any', "args": 'T.Tuple[T.Any, ...]', "return": '_Both'})  #973 (line in Coconut source)
    def _by_type(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #973 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #973 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #973 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #973 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #973 (line in Coconut source)
        if not _coconut_match_check_6:  #975 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #975 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("above" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("args" in _coconut_match_kwargs)):  #975 (line in Coconut source)
                _coconut_match_temp_87 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("above")  #975 (line in Coconut source)
                _coconut_match_temp_88 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("origin")  #975 (line in Coconut source)
                _coconut_match_temp_89 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("args")  #975 (line in Coconut source)
                _coconut_match_set_name_above = _coconut_match_temp_87  #975 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_88  #975 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_89  #975 (line in Coconut source)
                if not _coconut_match_kwargs:  #975 (line in Coconut source)
                    _coconut_match_check_6 = True  #975 (line in Coconut source)
            if _coconut_match_check_6:  #975 (line in Coconut source)
                above = _coconut_match_set_name_above  #975 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #975 (line in Coconut source)
                args = _coconut_match_set_name_args  #975 (line in Coconut source)
                if _key(origin, args) in above:  #979 (line in Coconut source)

                    return _coconut_tail_call_of(_inside)(*above[_key(origin, args)])  #980 (line in Coconut source)
                else:  #979 (line in Coconut source)
                    _coconut_match_check_6 = False  #975 (line in Coconut source)

        if not _coconut_match_check_6:  #981 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #981 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs):  #981 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[1]  #981 (line in Coconut source)
                if not _coconut_match_kwargs:  #981 (line in Coconut source)
                    _coconut_match_check_6 = True  #981 (line in Coconut source)
            if _coconut_match_check_6:  #981 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #981 (line in Coconut source)
                if origin in _simple:  #981 (line in Coconut source)

                    return _simple[origin]  #981 (line in Coconut source)
                else:  #981 (line in Coconut source)
                    _coconut_match_check_6 = False  #981 (line in Coconut source)

        if not _coconut_match_check_6:  #982 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #982 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs):  #982 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[1]  #982 (line in Coconut source)
                if not _coconut_match_kwargs:  #982 (line in Coconut source)
                    _coconut_match_check_6 = True  #982 (line in Coconut source)
            if _coconut_match_check_6:  #982 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #982 (line in Coconut source)
                if origin in _times:  #982 (line in Coconut source)

                    return _times[origin]  #982 (line in Coconut source)
                else:  #982 (line in Coconut source)
                    _coconut_match_check_6 = False  #982 (line in Coconut source)

        if not _coconut_match_check_6:  #983 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #983 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs):  #983 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[1]  #983 (line in Coconut source)
                if not _coconut_match_kwargs:  #983 (line in Coconut source)
                    _coconut_match_check_6 = True  #983 (line in Coconut source)
            if _coconut_match_check_6:  #983 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #983 (line in Coconut source)
                if origin in _python_types:  #983 (line in Coconut source)

                    _coconut_where_tp_0, _coconut_where_from__0, _coconut_where_to_0 = _python_types[origin]  #985 (line in Coconut source)
                    _coconut_where_decoder_0, _coconut_where_encoder_0 = _both({}, _coconut_where_tp_0)  #986 (line in Coconut source)
                    return (_coconut_where_decoder_0.__fmap__(_coconut_where_from__0), _coconut_where_encoder_0.__contramap__(_coconut_where_to_0))  #984 (line in Coconut source)

                else:  #983 (line in Coconut source)
                    _coconut_match_check_6 = False  #983 (line in Coconut source)

        if not _coconut_match_check_6:  #987 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #987 (line in Coconut source)
            if _coconut_match_args_len == 3:  #987 (line in Coconut source)
                if _coconut_match_args[1] == _datetime.datetime:  #987 (line in Coconut source)
                    if not _coconut_match_kwargs:  #987 (line in Coconut source)
                        _coconut_match_check_6 = True  #987 (line in Coconut source)
            if _coconut_match_check_6:  #987 (line in Coconut source)

                return _coconut_tail_call_of(_python_datetime)()  #987 (line in Coconut source)

        if not _coconut_match_check_6:  #988 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #988 (line in Coconut source)
            if _coconut_match_args_len == 3:  #988 (line in Coconut source)
                if _coconut_match_args[1] == T.Any:  #988 (line in Coconut source)
                    if not _coconut_match_kwargs:  #988 (line in Coconut source)
                        _coconut_match_check_6 = True  #988 (line in Coconut source)
            if _coconut_match_check_6:  #988 (line in Coconut source)

                return (dynamic, _unwritable(T.Any))  #988 (line in Coconut source)

        if not _coconut_match_check_6:  #989 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #989 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("above" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("args" in _coconut_match_kwargs)):  #989 (line in Coconut source)
                _coconut_match_temp_90 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("above")  #989 (line in Coconut source)
                _coconut_match_temp_91 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("origin")  #989 (line in Coconut source)
                _coconut_match_temp_92 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("args")  #989 (line in Coconut source)
                _coconut_match_set_name_above = _coconut_match_temp_90  #989 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_91  #989 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_92  #989 (line in Coconut source)
                if not _coconut_match_kwargs:  #989 (line in Coconut source)
                    _coconut_match_check_6 = True  #989 (line in Coconut source)
            if _coconut_match_check_6:  #989 (line in Coconut source)
                above = _coconut_match_set_name_above  #989 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #989 (line in Coconut source)
                args = _coconut_match_set_name_args  #989 (line in Coconut source)
                if (defines)(origin, "__fromDhall__") or (defines)(origin, "__toDhall__"):  #993 (line in Coconut source)

                    return _coconut_tail_call_of(_defined)(above, origin, args)  #995 (line in Coconut source)
                else:  #993 (line in Coconut source)
                    _coconut_match_check_6 = False  #989 (line in Coconut source)

        if not _coconut_match_check_6:  #996 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #996 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs):  #996 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[1]  #996 (line in Coconut source)
                if not _coconut_match_kwargs:  #996 (line in Coconut source)
                    _coconut_match_check_6 = True  #996 (line in Coconut source)
            if _coconut_match_check_6:  #996 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #996 (line in Coconut source)
                if (_coconut.isinstance)(origin, type) and (issubclass)(origin, FixedInt):  #996 (line in Coconut source)

                    return (bounded(origin),  #997 (line in Coconut source)
                        _encoder(  #998 (line in Coconut source)
                            _coconut_base_compose(int, ((IntegerLit if origin._signed else NaturalLit), 0, False)),  #999 (line in Coconut source)
                            D.Integer if origin._signed else D.Natural))  #1000 (line in Coconut source)
                else:  #996 (line in Coconut source)
                    _coconut_match_check_6 = False  #996 (line in Coconut source)

        if not _coconut_match_check_6:  #1003 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #1003 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("above" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("args" in _coconut_match_kwargs)):  #1003 (line in Coconut source)
                _coconut_match_temp_93 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("above")  #1003 (line in Coconut source)
                _coconut_match_temp_94 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("origin")  #1003 (line in Coconut source)
                _coconut_match_temp_95 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("args")  #1003 (line in Coconut source)
                _coconut_match_set_name_above = _coconut_match_temp_93  #1003 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_94  #1003 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_95  #1003 (line in Coconut source)
                if not _coconut_match_kwargs:  #1003 (line in Coconut source)
                    _coconut_match_check_6 = True  #1003 (line in Coconut source)
            if _coconut_match_check_6:  #1003 (line in Coconut source)
                above = _coconut_match_set_name_above  #1003 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #1003 (line in Coconut source)
                args = _coconut_match_set_name_args  #1003 (line in Coconut source)
                if origin in (Maybe, Just, Nothing):  #1003 (line in Coconut source)

                    _coconut_where_decoder_1, _coconut_where_encoder_1 = _both(above, args[0] if args else T.Any)  #1005 (line in Coconut source)
                    return (maybe_(_coconut_where_decoder_1), _encoded_maybe(_coconut_where_encoder_1))  #1004 (line in Coconut source)

                else:  #1003 (line in Coconut source)
                    _coconut_match_check_6 = False  #1003 (line in Coconut source)

        if not _coconut_match_check_6:  #1006 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #1006 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("above" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("args" in _coconut_match_kwargs)):  #1006 (line in Coconut source)
                if _coconut_match_args[1] == T.Union:  #1006 (line in Coconut source)
                    _coconut_match_set_name_above = _coconut_match_args[0]  #1006 (line in Coconut source)
                    _coconut_match_temp_96 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("args")  #1006 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_96  #1006 (line in Coconut source)
                    if not _coconut_match_kwargs:  #1006 (line in Coconut source)
                        _coconut_match_check_6 = True  #1006 (line in Coconut source)
            if _coconut_match_check_6:  #1006 (line in Coconut source)
                above = _coconut_match_set_name_above  #1006 (line in Coconut source)
                args = _coconut_match_set_name_args  #1006 (line in Coconut source)
                if type(None) in args:  #1006 (line in Coconut source)

                    _coconut_where_decoder_2, _coconut_where_encoder_2 = _both(  #1012 (line in Coconut source)
                        above, T.Union[tuple((arg for arg in args if arg is not type(None)))])  #1013 (line in Coconut source)
                    return (maybe_(_coconut_where_decoder_2).__fmap__(_coconut_partial(maybe, None, ident)),  #1007 (line in Coconut source)
                        _encoded_maybe(_coconut_where_encoder_2).__contramap__(  #1008 (line in Coconut source)
                            lambda x: nothing if x is None else Just(x)))  #1009 (line in Coconut source)

                else:  #1006 (line in Coconut source)
                    _coconut_match_check_6 = False  #1006 (line in Coconut source)

        if not _coconut_match_check_6:  #1015 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #1015 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("above" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("args" in _coconut_match_kwargs)):  #1015 (line in Coconut source)
                _coconut_match_temp_97 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("above")  #1015 (line in Coconut source)
                _coconut_match_temp_98 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("origin")  #1015 (line in Coconut source)
                _coconut_match_temp_99 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("args")  #1015 (line in Coconut source)
                _coconut_match_set_name_above = _coconut_match_temp_97  #1015 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_98  #1015 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_99  #1015 (line in Coconut source)
                if not _coconut_match_kwargs:  #1015 (line in Coconut source)
                    _coconut_match_check_6 = True  #1015 (line in Coconut source)
            if _coconut_match_check_6:  #1015 (line in Coconut source)
                above = _coconut_match_set_name_above  #1015 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #1015 (line in Coconut source)
                args = _coconut_match_set_name_args  #1015 (line in Coconut source)
                if origin in _abstract:  #1015 (line in Coconut source)

                    _coconut_where_decoder_3, _coconut_where_encoder_3 = _both(above, args[0] if args else T.Any)  #1017 (line in Coconut source)
                    return (_abstract[origin](_coconut_where_decoder_3), _encoded_list(_coconut_where_encoder_3))  #1016 (line in Coconut source)

                else:  #1015 (line in Coconut source)
                    _coconut_match_check_6 = False  #1015 (line in Coconut source)

        if not _coconut_match_check_6:  #1018 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #1018 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("above" not in _coconut_match_kwargs):  #1018 (line in Coconut source)
                if _coconut_match_args[1] == tuple:  #1018 (line in Coconut source)
                    _coconut_match_set_name_above = _coconut_match_args[0]  #1018 (line in Coconut source)
                    _coconut_match_temp_100 = _coconut_match_args[2]  #1018 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_100, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_100, _coconut.list) or _coconut.isinstance(_coconut_match_temp_100, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_100, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_100) == 2):  #1018 (line in Coconut source)
                        _coconut_match_set_name_tp = _coconut_match_temp_100[0]  #1018 (line in Coconut source)
                        if _coconut_match_temp_100[1] == ...:  #1018 (line in Coconut source)
                            if not _coconut_match_kwargs:  #1018 (line in Coconut source)
                                _coconut_match_check_6 = True  #1018 (line in Coconut source)
            if _coconut_match_check_6:  #1018 (line in Coconut source)
                above = _coconut_match_set_name_above  #1018 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #1018 (line in Coconut source)
                if _coconut_match_check_6 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_100, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_100, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_100, _coconut.str_like_types)):  #1018 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(above, ==tuple, (tp, ==...))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #1018 (line in Coconut source)

                _coconut_where_decoder_4, _coconut_where_encoder_4 = _both(above, tp)  #1021 (line in Coconut source)
                return (list_(_coconut_where_decoder_4).__fmap__(tuple), _encoded_list(_coconut_where_encoder_4))  #1019 (line in Coconut source)


        if not _coconut_match_check_6:  #1022 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #1022 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("above" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("args" in _coconut_match_kwargs)):  #1022 (line in Coconut source)
                if _coconut_match_args[1] == tuple:  #1022 (line in Coconut source)
                    _coconut_match_set_name_above = _coconut_match_args[0]  #1022 (line in Coconut source)
                    _coconut_match_temp_101 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("args")  #1022 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_101  #1022 (line in Coconut source)
                    if not _coconut_match_kwargs:  #1022 (line in Coconut source)
                        _coconut_match_check_6 = True  #1022 (line in Coconut source)
            if _coconut_match_check_6:  #1022 (line in Coconut source)
                above = _coconut_match_set_name_above  #1022 (line in Coconut source)
                args = _coconut_match_set_name_args  #1022 (line in Coconut source)

                return _coconut_tail_call_of(_record_of)(  #1022 (line in Coconut source)
                    above, {f"_{i}": arg for i, arg in enumerate(args, 1)}, tuple)  #1023 (line in Coconut source)

        if not _coconut_match_check_6:  #1025 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #1025 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("above" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("args" in _coconut_match_kwargs)):  #1025 (line in Coconut source)
                _coconut_match_temp_102 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("above")  #1025 (line in Coconut source)
                _coconut_match_temp_103 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("origin")  #1025 (line in Coconut source)
                _coconut_match_temp_104 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("args")  #1025 (line in Coconut source)
                _coconut_match_set_name_above = _coconut_match_temp_102  #1025 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_103  #1025 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_104  #1025 (line in Coconut source)
                if not _coconut_match_kwargs:  #1025 (line in Coconut source)
                    _coconut_match_check_6 = True  #1025 (line in Coconut source)
            if _coconut_match_check_6:  #1025 (line in Coconut source)
                above = _coconut_match_set_name_above  #1025 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #1025 (line in Coconut source)
                args = _coconut_match_set_name_args  #1025 (line in Coconut source)
                if (_coconut.isinstance)(origin, type) and (issubclass)(origin, T.Mapping):  #1029 (line in Coconut source)

                    (_coconut_where_key_0, _coconut_where_key__0), (_coconut_where_value_0, _coconut_where_value__0) = [_both(above, arg) for arg in args or (str, T.Any)]  #1038 (line in Coconut source)
                    return (map_(_coconut_where_key_0, _coconut_where_value_0).__fmap__(ident if origin is _abc.Mapping else origin),  #1032 (line in Coconut source)
                        _encoded_list(  #1033 (line in Coconut source)
                            _encoded_fields({"mapKey": _coconut_where_key__0, "mapValue": _coconut_where_value__0}, ident)  #1034 (line in Coconut source)
                        ).__contramap__(((lambda _coconut_obj: _coconut_obj.items()) if TYPE_CHECKING else _coconut.operator.methodcaller("items"))))  #1035 (line in Coconut source)

                else:  #1029 (line in Coconut source)
                    _coconut_match_check_6 = False  #1025 (line in Coconut source)

        if not _coconut_match_check_6:  #1040 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #1040 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("above" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("args" in _coconut_match_kwargs)):  #1040 (line in Coconut source)
                if _coconut_match_args[1] == _abc.Callable:  #1040 (line in Coconut source)
                    _coconut_match_set_name_above = _coconut_match_args[0]  #1040 (line in Coconut source)
                    _coconut_match_temp_105 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("args")  #1040 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_105  #1040 (line in Coconut source)
                    if not _coconut_match_kwargs:  #1040 (line in Coconut source)
                        _coconut_match_check_6 = True  #1040 (line in Coconut source)
            if _coconut_match_check_6:  #1040 (line in Coconut source)
                above = _coconut_match_set_name_above  #1040 (line in Coconut source)
                args = _coconut_match_set_name_args  #1040 (line in Coconut source)

                return _coconut_tail_call_of(_function)(above, args)  #1040 (line in Coconut source)

        if not _coconut_match_check_6:  #1041 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #1041 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("above" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("args" in _coconut_match_kwargs)):  #1041 (line in Coconut source)
                if _coconut_match_args[1] == Either:  #1041 (line in Coconut source)
                    _coconut_match_set_name_above = _coconut_match_args[0]  #1041 (line in Coconut source)
                    _coconut_match_temp_106 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("args")  #1041 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_106  #1041 (line in Coconut source)
                    if not _coconut_match_kwargs:  #1041 (line in Coconut source)
                        _coconut_match_check_6 = True  #1041 (line in Coconut source)
            if _coconut_match_check_6:  #1041 (line in Coconut source)
                above = _coconut_match_set_name_above  #1041 (line in Coconut source)
                args = _coconut_match_set_name_args  #1041 (line in Coconut source)

                return _coconut_tail_call_of(_generic)(  #1041 (line in Coconut source)
                    InterpretOptions(singletonConstructors=Bare()), above, Either, args)  #1042 (line in Coconut source)

        if not _coconut_match_check_6:  #1044 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #1044 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("above" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("args" in _coconut_match_kwargs)):  #1044 (line in Coconut source)
                _coconut_match_temp_107 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("above")  #1044 (line in Coconut source)
                _coconut_match_temp_108 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("origin")  #1044 (line in Coconut source)
                _coconut_match_temp_109 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("args")  #1044 (line in Coconut source)
                _coconut_match_set_name_above = _coconut_match_temp_107  #1044 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_108  #1044 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_109  #1044 (line in Coconut source)
                if not _coconut_match_kwargs:  #1044 (line in Coconut source)
                    _coconut_match_check_6 = True  #1044 (line in Coconut source)
            if _coconut_match_check_6:  #1044 (line in Coconut source)
                above = _coconut_match_set_name_above  #1044 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #1044 (line in Coconut source)
                args = _coconut_match_set_name_args  #1044 (line in Coconut source)
                if (_coconut.isinstance)(origin, type) and (issubclass)(origin, Wrapper):  #1048 (line in Coconut source)

                    _coconut_where_decoder_5, _coconut_where_encoder_5 = _both(  #1051 (line in Coconut source)
                        above, next(iter(field_types(origin, args).values())))  #1052 (line in Coconut source)
                    return (_coconut_where_decoder_5.__fmap__(origin), _coconut_where_encoder_5.__contramap__(((lambda _coconut_obj: _coconut_obj.unwrap()) if TYPE_CHECKING else _coconut.operator.methodcaller("unwrap"))))  #1050 (line in Coconut source)

                else:  #1048 (line in Coconut source)
                    _coconut_match_check_6 = False  #1044 (line in Coconut source)

        if not _coconut_match_check_6:  #1054 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #1054 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs):  #1054 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[1]  #1054 (line in Coconut source)
                if not _coconut_match_kwargs:  #1054 (line in Coconut source)
                    _coconut_match_check_6 = True  #1054 (line in Coconut source)
            if _coconut_match_check_6:  #1054 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #1054 (line in Coconut source)
                if (_coconut.isinstance)(origin, type) and (issubclass)(origin, _enum.Enum):  #1054 (line in Coconut source)

                    return (alternatives(dict.fromkeys(origin.__members__)).__fmap__(lambda name: origin[name]),  #1055 (line in Coconut source)
                        _encoded_alternatives(dict.fromkeys(origin.__members__), lambda x: (x.name, None)))  #1056 (line in Coconut source)
                else:  #1054 (line in Coconut source)
                    _coconut_match_check_6 = False  #1054 (line in Coconut source)

        if not _coconut_match_check_6:  #1058 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #1058 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("above" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("args" in _coconut_match_kwargs)):  #1058 (line in Coconut source)
                _coconut_match_temp_110 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("above")  #1058 (line in Coconut source)
                _coconut_match_temp_111 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("origin")  #1058 (line in Coconut source)
                _coconut_match_temp_112 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("args")  #1058 (line in Coconut source)
                _coconut_match_set_name_above = _coconut_match_temp_110  #1058 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_111  #1058 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_112  #1058 (line in Coconut source)
                if not _coconut_match_kwargs:  #1058 (line in Coconut source)
                    _coconut_match_check_6 = True  #1058 (line in Coconut source)
            if _coconut_match_check_6:  #1058 (line in Coconut source)
                above = _coconut_match_set_name_above  #1058 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #1058 (line in Coconut source)
                args = _coconut_match_set_name_args  #1058 (line in Coconut source)

                return _coconut_tail_call_of(_knotted)(defaultInterpretOptions, above, origin, args)  #1058 (line in Coconut source)



        if _coconut_match_check_6 is False:  #973 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _by_type', _coconut_match_args, _coconut_match_kwargs)  #973 (line in Coconut source)




def _unwritable(tp: T.Any) -> Encoder[T.Any]:  #1061 (line in Coconut source)
    """An encoder for a type that doesn't have one, which is an error only once it's used."""  #1062 (line in Coconut source)
    return Encoder(lambda _: noInstance("ToDhall", tp), Builtin("_"))  #1063 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unwritable)  #1061 (line in Coconut source)


def _defined(above: _Above, origin: T.Any, args: T.Tuple[T.Any, ...]) -> _Both:  #1066 (line in Coconut source)
    """What a type defines, and the rest from its fields."""  #1067 (line in Coconut source)
    _coconut_where_others_0 = lambda: _knotted(defaultInterpretOptions, above, origin, args)  #1076 (line in Coconut source)


    return (  #1068 (line in Coconut source)
        method(  #1069 (line in Coconut source)
            origin, "__fromDhall__"  #1070 (line in Coconut source)
        )() if (defines)(origin, "__fromDhall__") else _coconut_where_others_0()[0],  #1071 (line in Coconut source)
        method(origin, "__toDhall__")() if (defines)(origin, "__toDhall__") else _coconut_where_others_0()[1])  #1072 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_defined)  #1066 (line in Coconut source)


def _record_of(  #1079 (line in Coconut source)
    above: _Above,  #1080 (line in Coconut source)
    types: T.Mapping[str, T.Any],  #1081 (line in Coconut source)
    make: _coconut.typing.Callable[[T.Any], T.Any]  #1082 (line in Coconut source)
    ) -> _Both:  #1083 (line in Coconut source)
    """A record, and a function from a list of its values."""  #1084 (line in Coconut source)
    _coconut_where_both_0 = {name: _both(above, tp) for name, tp in types.items()}  #1089 (line in Coconut source)


    return (  #1085 (line in Coconut source)
        fields({name: x for name, (x, _) in _coconut_where_both_0.items()}, make),  #1086 (line in Coconut source)
        _encoded_fields({name: x for name, (_, x) in _coconut_where_both_0.items()}, ident))  #1087 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_record_of)  #1079 (line in Coconut source)


def _function(above: _Above, args: T.Tuple[T.Any, ...]) -> _Both:  #1092 (line in Coconut source)
    """A function, which takes each of its arguments in turn in Dhall."""  #1093 (line in Coconut source)
    if len(args) != 2 or args[0] is ...:  #1094 (line in Coconut source)
        raise TypeError(  #1095 (line in Coconut source)
            "a function in Dhall needs the types of its arguments and its result")  #1096 (line in Coconut source)
    arguments = [_both(above, arg) for arg in args[0]]  #1098 (line in Coconut source)
    curried_ = reduce(  #1099 (line in Coconut source)
        lambda decoder, both: function(both[1], both[0].expected, decoder),  #1100 (line in Coconut source)
        reversed(arguments),  #1101 (line in Coconut source)
        _both(above, args[1])[0])  #1102 (line in Coconut source)
    return (  #1104 (line in Coconut source)
        curried_ if len(arguments) == 1 else curried_.__fmap__(  #1105 (line in Coconut source)
            lambda func: lambda *xs: reduce(call, xs, func)),  #1106 (line in Coconut source)
        _unwritable("a function"))  #1108 (line in Coconut source)


# Data types and unions:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_function)  #1092 (line in Coconut source)


@_coconut_tco  #1115 (line in Coconut source)
def _constructor(  #1115 (line in Coconut source)
    options: InterpretOptions,  #1116 (line in Coconut source)
    above: _Above,  #1117 (line in Coconut source)
    con: T.Any,  #1118 (line in Coconut source)
    args: T.Tuple[T.Any, ...],  #1119 (line in Coconut source)
    owner: T.Any  #1120 (line in Coconut source)
    ) -> _Both:  #1121 (line in Coconut source)
    """What's in a constructor."""  #1122 (line in Coconut source)
    types = field_types(con, args, owner)  #1123 (line in Coconut source)
    if owner is not None and len(types) == 1 and options.singletonConstructors == Bare():  #1124 (line in Coconut source)
        decoder, encoder = _both(above, next(iter(types.values())))  #1125 (line in Coconut source)
        return (decoder.__fmap__(con), encoder.__contramap__(_coconut.operator.itemgetter((0))))  #1126 (line in Coconut source)
    names = {options.fieldModifier(name): tp for name, tp in types.items()}  #1127 (line in Coconut source)
    return _coconut_tail_call_of(_record_of)(above, names, lambda xs: con(*xs))  #1128 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_constructor)  #1115 (line in Coconut source)


@_coconut_tco  #1131 (line in Coconut source)
def _generic(  #1131 (line in Coconut source)
    options: InterpretOptions,  #1132 (line in Coconut source)
    above: _Above,  #1133 (line in Coconut source)
    origin: T.Any,  #1134 (line in Coconut source)
    args: T.Tuple[T.Any, ...]  #1135 (line in Coconut source)
    ) -> _Both:  #1136 (line in Coconut source)
    """A data type from its fields."""  #1137 (line in Coconut source)
    variants = getattr(origin, "__union_variants__", None)  #1138 (line in Coconut source)
    if variants is None:  #1139 (line in Coconut source)
        if not (hasattr)(origin, "_fields"):  #1140 (line in Coconut source)
            return _coconut_tail_call_of(noInstance)("FromDhall", origin)  #1141 (line in Coconut source)
        return _coconut_tail_call_of(_constructor)(options, above, origin, args, None)  #1142 (line in Coconut source)
    constructors = {options.constructorModifier(con.__name__): con for con in variants}  #1143 (line in Coconut source)
    both = {  #1144 (line in Coconut source)
        name: _constructor(options, above, con, args, origin) if con._fields else None  #1145 (line in Coconut source)
        for name, con in constructors.items()}  #1146 (line in Coconut source)
    names = {con: name for name, con in constructors.items()}  #1148 (line in Coconut source)
    return (  #1149 (line in Coconut source)
        alternatives({  #1150 (line in Coconut source)
            name: x[0] if x is not None else None for name, x in both.items()  #1151 (line in Coconut source)
        }).__fmap__(lambda x: constructors[x]() if (_coconut.isinstance)(x, str) and x in constructors else x),  #1152 (line in Coconut source)
        _encoded_alternatives(  #1153 (line in Coconut source)
            {name: x[1] if x is not None else None for name, x in both.items()},  #1154 (line in Coconut source)
            lambda x: (names[type(x)], x)))  #1155 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_generic)  #1131 (line in Coconut source)


def _inside(name: str, whole: _coconut.typing.Callable[[], _Both]) -> _Both:  #1160 (line in Coconut source)
    """A type inside of itself: a variable, whose values are made by another one."""  #1161 (line in Coconut source)
    if TYPE_CHECKING:  #1166 (line in Coconut source)
        @_coconut_tco  #1166 (line in Coconut source)
        def _coconut_where_extract_0(e: Expr) -> Extractor[T.Any]:  #1166 (line in Coconut source)

            _coconut_case_fields_36 = _coconut_match_fields(None, App, 'App', 2)  # type: _coconut_matched_fields  #1168 (line in Coconut source)
            _coconut_case_fields_37 = _coconut_match_fields(None, Var, 'Var', 2)  # type: _coconut_matched_fields  #1168 (line in Coconut source)
            if _coconut.isinstance(e, App) and _coconut.bool():  #1168 (line in Coconut source)
                _coconut_case_item_25 = _coconut.data_fields_tuple(_coconut.fields_of(App)(e))[0]  #1168 (line in Coconut source)
                assert _coconut.isinstance(_coconut_case_item_25, Var)  #1168 (line in Coconut source)
                _coconut_case_item_26 = _coconut.data_fields_tuple(_coconut.fields_of(Var)(_coconut_case_item_25))[1]  #1168 (line in Coconut source)
                assert _coconut_case_item_26 == 0  #1168 (line in Coconut source)
                x = _coconut.data_fields_tuple(_coconut.fields_of(App)(e))[1]  #1168 (line in Coconut source)
                return whole()[0].extract(x)  #1168 (line in Coconut source)
            return typeError(Var(name), e)  #1169 (line in Coconut source)


    else:  #1166 (line in Coconut source)
        @_coconut_tco  #1166 (line in Coconut source)
        @_coconut_match_params('0 e', {"e": 'Expr', "return": 'Extractor[T.Any]'}, closure={"Expr": lambda: Expr, "Extractor": lambda: Extractor, "T": lambda: T})  #1166 (line in Coconut source)
        def _coconut_where_extract_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1166 (line in Coconut source)

            _coconut_match_check_7 = False  # type: _coconut.bool  #1166 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1166 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1166 (line in Coconut source)
            if not _coconut_match_check_7:  #1168 (line in Coconut source)
                if _coconut_match_args_len == 1:  #1168 (line in Coconut source)
                    _coconut_match_temp_113 = _coconut_match_args[0]  #1168 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_113, App if TYPE_CHECKING or _coconut_type(App) is _coconut_type else _coconut_checkable(App)):  #1168 (line in Coconut source)
                        _coconut_match_temp_114 = _coconut_match_fields(_coconut_match_temp_113, App, 'App', 2)  # type: _coconut_matched_fields  #1168 (line in Coconut source)
                        if _coconut_match_temp_114 is not None:  #1168 (line in Coconut source)
                            _coconut_match_temp_115 = _coconut_match_temp_114[0]  #1168 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_114[1]  #1168 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_115, Var if TYPE_CHECKING or _coconut_type(Var) is _coconut_type else _coconut_checkable(Var)):  #1168 (line in Coconut source)
                                _coconut_match_temp_116 = _coconut_match_fields(_coconut_match_temp_115, Var, 'Var', 2)  # type: _coconut_matched_fields  #1168 (line in Coconut source)
                                if (_coconut_match_temp_116 is not None) and (_coconut_match_temp_116[1] == 0):  #1168 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #1168 (line in Coconut source)
                                        _coconut_match_check_7 = True  #1168 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_116 is None:  #1168 (line in Coconut source)
                                    _coconut_match_check_7 = None  #1168 (line in Coconut source)
                                    _coconut_match_left_out_6 = (_coconut_match_temp_115, Var, 'Var', 2, ())  #1168 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_114 is None:  #1168 (line in Coconut source)
                            _coconut_match_check_7 = None  #1168 (line in Coconut source)
                            _coconut_match_left_out_6 = (_coconut_match_temp_113, App, 'App', 2, ())  #1168 (line in Coconut source)
                if _coconut_match_check_7:  #1168 (line in Coconut source)
                    x = _coconut_match_set_name_x  #1168 (line in Coconut source)

                    return _coconut_tail_call_of(whole()[0].extract)(x)  #1168 (line in Coconut source)

            if not _coconut_match_check_7:  #1169 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("e" in _coconut_match_kwargs)):  #1169 (line in Coconut source)
                    _coconut_match_temp_117 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("e")  #1169 (line in Coconut source)
                    _coconut_match_set_name_e = _coconut_match_temp_117  #1169 (line in Coconut source)
                    if not _coconut_match_kwargs:  #1169 (line in Coconut source)
                        _coconut_match_check_7 = True  #1169 (line in Coconut source)
                if _coconut_match_check_7:  #1169 (line in Coconut source)
                    e = _coconut_match_set_name_e  #1169 (line in Coconut source)

                    return _coconut_tail_call_of(typeError)(Var(name), e)  #1169 (line in Coconut source)



            if not _coconut_match_check_7:  #1166 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def extract', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_7 is None and _coconut_match_left_out_6)  #1166 (line in Coconut source)




    return (  #1162 (line in Coconut source)
        Decoder(_coconut_where_extract_0, Var(name)),  #1163 (line in Coconut source)
        Encoder(lambda x: App(Var(f"make {name}"), whole()[1].embed(x)), Var(name)))  #1164 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_inside)  #1160 (line in Coconut source)


def _knotted(  #1172 (line in Coconut source)
    options: InterpretOptions,  #1173 (line in Coconut source)
    above: _Above,  #1174 (line in Coconut source)
    origin: T.Any,  #1175 (line in Coconut source)
    args: T.Tuple[T.Any, ...]  #1176 (line in Coconut source)
    ) -> _Both:  #1177 (line in Coconut source)
    """
    A data type from its fields. If it's inside of itself, it's a function of a
    type for its values, and of what makes one from a layer:

        ∀(Tree : Type) → ∀(make : < Leaf | Node : { left : Tree, right : Tree } > → Tree) → Tree
    """  #1183 (line in Coconut source)
    name = f"{getattr(origin, '__name__', 'result')}{len(above) or ''}"  #1184 (line in Coconut source)
    make = f"make {name}"  #1185 (line in Coconut source)
    whole = _generic(  #1186 (line in Coconut source)
        options, {**above, _key(origin, args): (name, lambda: whole)}, origin, args)  #1187 (line in Coconut source)
    decoder, encoder = whole  #1189 (line in Coconut source)
    if not freeIn(name, 0, decoder.expected):  #1190 (line in Coconut source)
        return whole  #1191 (line in Coconut source)

    @_coconut_tco  #1193 (line in Coconut source)
    def extract(e: Expr) -> Extractor[T.Any]:  #1193 (line in Coconut source)
        return _coconut_tail_call_of(_inside(name, lambda: whole)[0].extract)(  #1193 (line in Coconut source)
            normalize(App(App(e, Var(name)), Var(make))))  #1194 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(extract, None, lambda: {"Expr": lambda: Expr, "Extractor": lambda: Extractor, "T": lambda: T})  #1193 (line in Coconut source)


    @_coconut_tco  #1197 (line in Coconut source)
    def typed(layer: Expr) -> Expr:  #1197 (line in Coconut source)
        return _coconut_tail_call_of(Pi)(  #1197 (line in Coconut source)
            name, Const("Type"), Pi(make, Pi("_", layer, Var(name)), Var(name)))  #1198 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(typed, None, lambda: {"Expr": lambda: Expr})  #1197 (line in Coconut source)


    return (  #1201 (line in Coconut source)
        Decoder(extract, typed(decoder.expected)),  #1202 (line in Coconut source)
        Encoder(  #1203 (line in Coconut source)
            lambda x: Lam(  #1204 (line in Coconut source)
                name,  #1205 (line in Coconut source)
                Const("Type"),  #1206 (line in Coconut source)
                Lam(  #1207 (line in Coconut source)
                    make,  #1208 (line in Coconut source)
                    Pi("_", encoder.declared, Var(name)),  #1209 (line in Coconut source)
                    App(Var(make), encoder.embed(x)))),  #1210 (line in Coconut source)
            typed(encoder.declared)))  #1213 (line in Coconut source)


# Any type:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_knotted)  #1172 (line in Coconut source)


if TYPE_CHECKING:  #1221 (line in Coconut source)
    @_coconut_tco  #1221 (line in Coconut source)
    def _dynamic(e: Expr) -> Extractor[T.Any]:  #1221 (line in Coconut source)

        _coconut_case_fields_38 = _coconut_match_fields(None, BoolLit, 'BoolLit', 1)  # type: _coconut_matched_fields  #1223 (line in Coconut source)
        _coconut_case_fields_39 = _coconut_match_fields(None, NaturalLit, 'NaturalLit', 1)  # type: _coconut_matched_fields  #1223 (line in Coconut source)
        _coconut_case_fields_40 = _coconut_match_fields(None, IntegerLit, 'IntegerLit', 1)  # type: _coconut_matched_fields  #1223 (line in Coconut source)
        _coconut_case_fields_41 = _coconut_match_fields(None, DoubleLit, 'DoubleLit', 1)  # type: _coconut_matched_fields  #1223 (line in Coconut source)
        _coconut_case_fields_42 = _coconut_match_fields(None, BytesLit, 'BytesLit', 1)  # type: _coconut_matched_fields  #1223 (line in Coconut source)
        _coconut_case_fields_43 = _coconut_match_fields(None, TextLit, 'TextLit', 2)  # type: _coconut_matched_fields  #1223 (line in Coconut source)
        _coconut_case_fields_44 = _coconut_match_fields(None, ListLit, 'ListLit', 2)  # type: _coconut_matched_fields  #1228 (line in Coconut source)
        _coconut_case_fields_45 = _coconut_match_fields(None, RecordLit, 'RecordLit', 1)  # type: _coconut_matched_fields  #1229 (line in Coconut source)
        _coconut_case_fields_46 = _coconut_match_fields(None, Some, 'Some', 1)  # type: _coconut_matched_fields  #1232 (line in Coconut source)
        _coconut_case_fields_47 = _coconut_match_fields(None, App, 'App', 2)  # type: _coconut_matched_fields  #1233 (line in Coconut source)
        _coconut_case_fields_48 = _coconut_match_fields(None, Builtin, 'Builtin', 1)  # type: _coconut_matched_fields  #1233 (line in Coconut source)
        _coconut_case_fields_49 = _coconut_match_fields(None, Field, 'Field', 2)  # type: _coconut_matched_fields  #1234 (line in Coconut source)
        _coconut_case_fields_50 = _coconut_match_fields(None, Union, 'Union', 1)  # type: _coconut_matched_fields  #1234 (line in Coconut source)
        _coconut_case_fields_51 = _coconut_match_fields(None, App, 'App', 2)  # type: _coconut_matched_fields  #1235 (line in Coconut source)
        _coconut_case_fields_52 = _coconut_match_fields(None, Field, 'Field', 2)  # type: _coconut_matched_fields  #1235 (line in Coconut source)
        _coconut_case_fields_53 = _coconut_match_fields(None, Union, 'Union', 1)  # type: _coconut_matched_fields  #1235 (line in Coconut source)
        _coconut_case_fields_54 = _coconut_match_fields(None, DateLiteral, 'DateLiteral', 3)  # type: _coconut_matched_fields  #1236 (line in Coconut source)
        _coconut_case_fields_55 = _coconut_match_fields(None, TimeLiteral, 'TimeLiteral', 4)  # type: _coconut_matched_fields  #1237 (line in Coconut source)
        _coconut_case_fields_56 = _coconut_match_fields(None, TimeZoneLiteral, 'TimeZoneLiteral', 1)  # type: _coconut_matched_fields  #1238 (line in Coconut source)
        if (_coconut.isinstance(e, BoolLit) or _coconut.isinstance(e, NaturalLit) or _coconut.isinstance(e, IntegerLit) or _coconut.isinstance(e, DoubleLit) or _coconut.isinstance(e, BytesLit) or _coconut.isinstance(e,  #1224 (line in Coconut source)
            TextLit)) and _coconut.bool():  #1226 (line in Coconut source)
            _coconut_case_x_2 = _coconut_sentinel  #1223 (line in Coconut source)
            return Success(_coconut_case_x_2)  #1227 (line in Coconut source)
        if _coconut.isinstance(e, ListLit):  #1228 (line in Coconut source)
            items = _coconut.data_fields_tuple(_coconut.fields_of(ListLit)(e))[1]  #1228 (line in Coconut source)
            return _collected(map(_dynamic, items))  #1228 (line in Coconut source)
        if _coconut.isinstance(e, RecordLit):  #1229 (line in Coconut source)
            xs = _coconut_sentinel  #1229 (line in Coconut source)
            return _collected(map(_dynamic, xs.values())).__fmap__(  #1229 (line in Coconut source)
                lambda values: dict(zip(xs, values)))  #1230 (line in Coconut source)
        if _coconut.isinstance(e, Some):  #1232 (line in Coconut source)
            _coconut_case_x_3 = _coconut_sentinel  #1232 (line in Coconut source)
            return _dynamic(_coconut_case_x_3)  #1232 (line in Coconut source)
        if _coconut.isinstance(e, App) and _coconut.bool():  #1233 (line in Coconut source)
            _coconut_case_item_27 = _coconut.data_fields_tuple(_coconut.fields_of(App)(e))[0]  #1233 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_27, Builtin)  #1233 (line in Coconut source)
            _coconut_case_item_28 = _coconut.data_fields_tuple(_coconut.fields_of(Builtin)(_coconut_case_item_27))[0]  #1233 (line in Coconut source)
            assert _coconut_case_item_28 == "None"  #1233 (line in Coconut source)
            return Success(None)  #1233 (line in Coconut source)
        if _coconut.isinstance(e, Field) and _coconut.bool():  #1234 (line in Coconut source)
            _coconut_case_item_29 = _coconut.data_fields_tuple(_coconut.fields_of(Field)(e))[0]  #1234 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_29, Union)  #1234 (line in Coconut source)
            name = _coconut.data_fields_tuple(_coconut.fields_of(Field)(e))[1]  #1234 (line in Coconut source)
            return Success(name)  #1234 (line in Coconut source)
        if _coconut.isinstance(e, App) and _coconut.bool():  #1235 (line in Coconut source)
            _coconut_case_item_30 = _coconut.data_fields_tuple(_coconut.fields_of(App)(e))[0]  #1235 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_30, Field)  #1235 (line in Coconut source)
            _coconut_case_item_31 = _coconut.data_fields_tuple(_coconut.fields_of(Field)(_coconut_case_item_30))[0]  #1235 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_31, Union)  #1235 (line in Coconut source)
            _coconut_case_x_4 = _coconut.data_fields_tuple(_coconut.fields_of(App)(e))[1]  #1235 (line in Coconut source)
            return _dynamic(_coconut_case_x_4)  #1235 (line in Coconut source)
        if _coconut.isinstance(e, DateLiteral):  #1236 (line in Coconut source)
            _coconut_case_e_2 = _coconut_sentinel  #1236 (line in Coconut source)
            return day.extract(_coconut_case_e_2)  #1236 (line in Coconut source)
        if _coconut.isinstance(e, TimeLiteral):  #1237 (line in Coconut source)
            _coconut_case_e_3 = _coconut_sentinel  #1237 (line in Coconut source)
            return timeOfDay.extract(_coconut_case_e_3)  #1237 (line in Coconut source)
        if _coconut.isinstance(e, TimeZoneLiteral):  #1238 (line in Coconut source)
            _coconut_case_e_4 = _coconut_sentinel  #1238 (line in Coconut source)
            return timeZone.extract(_coconut_case_e_4)  #1238 (line in Coconut source)
        _coconut_case_e_5 = _coconut_sentinel  #1239 (line in Coconut source)
        return typeError(Builtin("_"), _coconut_case_e_5)  #1239 (line in Coconut source)


#: what a T.Any is: a value of Python's own types for any expression that isn't a function or a type
else:  #1221 (line in Coconut source)
    @_coconut_tco  #1221 (line in Coconut source)
    @_coconut_match_params('0 e', {"e": 'Expr', "return": 'Extractor[T.Any]'})  #1221 (line in Coconut source)
    def _dynamic(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1221 (line in Coconut source)

        _coconut_match_check_8 = False  # type: _coconut.bool  #1221 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1221 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1221 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #1221 (line in Coconut source)
        if not TYPE_CHECKING:  #1221 (line in Coconut source)
            _coconut_match_temp_118 = _coconut_sentinel  #1221 (line in Coconut source)
        if not _coconut_match_check_8:  #1223 (line in Coconut source)
            if _coconut_match_args_len == 1:  #1223 (line in Coconut source)
                _coconut_match_temp_119 = _coconut_match_args[0]  #1223 (line in Coconut source)
                if not _coconut_match_kwargs:  #1223 (line in Coconut source)
                    _coconut_match_check_8 = True  #1223 (line in Coconut source)
            _coconut_match_temp_120 = False  #1223 (line in Coconut source)
            if _coconut_match_check_8:  #1223 (line in Coconut source)
                _coconut_match_check_8 = False  #1223 (line in Coconut source)
                if not _coconut_match_check_8:  #1223 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_119, BoolLit if TYPE_CHECKING or _coconut_type(  #1223 (line in Coconut source)
                        BoolLit) is _coconut_type else _coconut_checkable(BoolLit)):  #1224 (line in Coconut source)
                        _coconut_match_temp_121 = _coconut_match_fields(_coconut_match_temp_119, BoolLit, 'BoolLit', 1)  # type: _coconut_matched_fields  #1223 (line in Coconut source)
                        if _coconut_match_temp_121 is not None:  #1223 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_121[0]  #1223 (line in Coconut source)
                            _coconut_match_check_8 = True  #1223 (line in Coconut source)
                    if _coconut_match_check_8:  #1223 (line in Coconut source)
                        x = _coconut_match_set_name_x  #1223 (line in Coconut source)

                if not _coconut_match_check_8:  #1223 (line in Coconut source)
                    _coconut_match_temp_122 = _coconut_match_temp_119  #1223 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_122, NaturalLit if TYPE_CHECKING or _coconut_type(NaturalLit) is _coconut_type else _coconut_checkable(NaturalLit)):  #1223 (line in Coconut source)
                        _coconut_match_temp_123 = _coconut_match_fields(_coconut_match_temp_122, NaturalLit, 'NaturalLit', 1)  # type: _coconut_matched_fields  #1223 (line in Coconut source)
                        if _coconut_match_temp_123 is not None:  #1223 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_123[0]  #1223 (line in Coconut source)
                            _coconut_match_check_8 = True  #1223 (line in Coconut source)
                    if _coconut_match_check_8:  #1223 (line in Coconut source)
                        x = _coconut_match_set_name_x  #1223 (line in Coconut source)

                if not _coconut_match_check_8:  #1223 (line in Coconut source)
                    _coconut_match_temp_124 = _coconut_match_temp_119  #1223 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_124, IntegerLit if TYPE_CHECKING or _coconut_type(IntegerLit) is _coconut_type else _coconut_checkable(IntegerLit)):  #1223 (line in Coconut source)
                        _coconut_match_temp_125 = _coconut_match_fields(_coconut_match_temp_124, IntegerLit, 'IntegerLit', 1)  # type: _coconut_matched_fields  #1223 (line in Coconut source)
                        if _coconut_match_temp_125 is not None:  #1223 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_125[0]  #1223 (line in Coconut source)
                            _coconut_match_check_8 = True  #1223 (line in Coconut source)
                    if _coconut_match_check_8:  #1223 (line in Coconut source)
                        x = _coconut_match_set_name_x  #1223 (line in Coconut source)

                if not _coconut_match_check_8:  #1223 (line in Coconut source)
                    _coconut_match_temp_126 = _coconut_match_temp_119  #1223 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_126, DoubleLit if TYPE_CHECKING or _coconut_type(DoubleLit) is _coconut_type else _coconut_checkable(DoubleLit)):  #1223 (line in Coconut source)
                        _coconut_match_temp_127 = _coconut_match_fields(_coconut_match_temp_126, DoubleLit, 'DoubleLit', 1)  # type: _coconut_matched_fields  #1223 (line in Coconut source)
                        if _coconut_match_temp_127 is not None:  #1223 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_127[0]  #1223 (line in Coconut source)
                            _coconut_match_check_8 = True  #1223 (line in Coconut source)
                    if _coconut_match_check_8:  #1223 (line in Coconut source)
                        x = _coconut_match_set_name_x  #1223 (line in Coconut source)

                if not _coconut_match_check_8:  #1223 (line in Coconut source)
                    _coconut_match_temp_128 = _coconut_match_temp_119  #1223 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_128, BytesLit if TYPE_CHECKING or _coconut_type(BytesLit) is _coconut_type else _coconut_checkable(BytesLit)):  #1223 (line in Coconut source)
                        _coconut_match_temp_129 = _coconut_match_fields(_coconut_match_temp_128, BytesLit, 'BytesLit', 1)  # type: _coconut_matched_fields  #1223 (line in Coconut source)
                        if _coconut_match_temp_129 is not None:  #1223 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_129[0]  #1223 (line in Coconut source)
                            _coconut_match_check_8 = True  #1223 (line in Coconut source)
                    if _coconut_match_check_8:  #1223 (line in Coconut source)
                        x = _coconut_match_set_name_x  #1223 (line in Coconut source)

                if not _coconut_match_check_8:  #1223 (line in Coconut source)
                    _coconut_match_temp_130 = _coconut_match_temp_119  #1223 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_130, TextLit if TYPE_CHECKING or _coconut_type(TextLit) is _coconut_type else _coconut_checkable(TextLit)):  #1223 (line in Coconut source)
                        _coconut_match_temp_131 = _coconut_match_fields(_coconut_match_temp_130, TextLit, 'TextLit', 2)  # type: _coconut_matched_fields  #1223 (line in Coconut source)
                        if _coconut_match_temp_131 is not None:  #1223 (line in Coconut source)
                            _coconut_match_temp_132 = _coconut_match_temp_131[0]  #1223 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_131[1]  #1223 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_match_temp_132, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_132, _coconut.list) or _coconut.isinstance(_coconut_match_temp_132, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_132, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_132) == 0):  #1223 (line in Coconut source)
                                _coconut_match_check_8 = True  #1223 (line in Coconut source)
                    if _coconut_match_check_8:  #1223 (line in Coconut source)
                        x = _coconut_match_set_name_x  #1223 (line in Coconut source)
                    if _coconut_match_check_8 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_132, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_132, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_132, _coconut.str_like_types)):  #1223 (line in Coconut source)
                        _coconut_match_temp_120 = True  #1223 (line in Coconut source)

            if _coconut_match_check_8:  #1223 (line in Coconut source)
                if _coconut_match_check_8 and not TYPE_CHECKING and (_coconut_match_temp_120):  #1223 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(BoolLit(x) or NaturalLit(x) or IntegerLit(x) or DoubleLit(x) or BytesLit(x) or TextLit((), x))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #1223 (line in Coconut source)

                return _coconut_tail_call_of(Success)(x)  #1227 (line in Coconut source)

        if not _coconut_match_check_8:  #1228 (line in Coconut source)
            if _coconut_match_args_len == 1:  #1228 (line in Coconut source)
                _coconut_match_temp_133 = _coconut_match_args[0]  #1228 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_133, ListLit if TYPE_CHECKING or _coconut_type(ListLit) is _coconut_type else _coconut_checkable(ListLit)):  #1228 (line in Coconut source)
                    _coconut_match_temp_134 = _coconut_match_fields(_coconut_match_temp_133, ListLit, 'ListLit', 2)  # type: _coconut_matched_fields  #1228 (line in Coconut source)
                    if _coconut_match_temp_134 is not None:  #1228 (line in Coconut source)
                        _coconut_match_set_name_items = _coconut_match_temp_134[1]  #1228 (line in Coconut source)
                        if not _coconut_match_kwargs:  #1228 (line in Coconut source)
                            _coconut_match_check_8 = True  #1228 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_134 is None:  #1228 (line in Coconut source)
                        _coconut_match_check_8 = None  #1228 (line in Coconut source)
                        _coconut_match_left_out_7 = (_coconut_match_temp_133, ListLit, 'ListLit', 2, ())  #1228 (line in Coconut source)
            if _coconut_match_check_8:  #1228 (line in Coconut source)
                items = _coconut_match_set_name_items  #1228 (line in Coconut source)

                return _coconut_tail_call_of(_collected)(map(_dynamic, items))  #1228 (line in Coconut source)

        if not _coconut_match_check_8:  #1229 (line in Coconut source)
            if _coconut_match_args_len == 1:  #1229 (line in Coconut source)
                _coconut_match_temp_135 = _coconut_match_args[0]  #1229 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_135, RecordLit if TYPE_CHECKING or _coconut_type(RecordLit) is _coconut_type else _coconut_checkable(RecordLit)):  #1229 (line in Coconut source)
                    _coconut_match_temp_136 = _coconut_match_fields(_coconut_match_temp_135, RecordLit, 'RecordLit', 1)  # type: _coconut_matched_fields  #1229 (line in Coconut source)
                    if _coconut_match_temp_136 is not None:  #1229 (line in Coconut source)
                        _coconut_match_set_name_xs = _coconut_match_temp_136[0]  #1229 (line in Coconut source)
                        if not _coconut_match_kwargs:  #1229 (line in Coconut source)
                            _coconut_match_check_8 = True  #1229 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_136 is None:  #1229 (line in Coconut source)
                        _coconut_match_check_8 = None  #1229 (line in Coconut source)
                        _coconut_match_left_out_7 = (_coconut_match_temp_135, RecordLit, 'RecordLit', 1, ())  #1229 (line in Coconut source)
            if _coconut_match_check_8:  #1229 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #1229 (line in Coconut source)

                return _coconut_tail_call_of(_collected(map(_dynamic, xs.values())).__fmap__)(  #1229 (line in Coconut source)
                    lambda values: dict(zip(xs, values)))  #1230 (line in Coconut source)

        if not _coconut_match_check_8:  #1232 (line in Coconut source)
            if _coconut_match_args_len == 1:  #1232 (line in Coconut source)
                _coconut_match_temp_137 = _coconut_match_args[0]  #1232 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_137, Some if TYPE_CHECKING or _coconut_type(Some) is _coconut_type else _coconut_checkable(Some)):  #1232 (line in Coconut source)
                    _coconut_match_temp_138 = _coconut_match_fields(_coconut_match_temp_137, Some, 'Some', 1)  # type: _coconut_matched_fields  #1232 (line in Coconut source)
                    if _coconut_match_temp_138 is not None:  #1232 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_138[0]  #1232 (line in Coconut source)
                        if not _coconut_match_kwargs:  #1232 (line in Coconut source)
                            _coconut_match_check_8 = True  #1232 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_138 is None:  #1232 (line in Coconut source)
                        _coconut_match_check_8 = None  #1232 (line in Coconut source)
                        _coconut_match_left_out_7 = (_coconut_match_temp_137, Some, 'Some', 1, ())  #1232 (line in Coconut source)
            if _coconut_match_check_8:  #1232 (line in Coconut source)
                x = _coconut_match_set_name_x  #1232 (line in Coconut source)

                return _coconut_tail_call_of(_dynamic)(x)  #1232 (line in Coconut source)

        if not _coconut_match_check_8:  #1233 (line in Coconut source)
            if not TYPE_CHECKING:  #1233 (line in Coconut source)
                _coconut_case_fact_3 = (_coconut.isinstance(_coconut_match_args[0], App if TYPE_CHECKING or _coconut_type(App) is _coconut_type else _coconut_checkable(App))) if _coconut_match_args_len == 1 else False  #1233 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_3:  #1233 (line in Coconut source)
                if _coconut_match_args_len == 1:  #1233 (line in Coconut source)
                    _coconut_match_temp_139 = _coconut_match_args[0]  #1233 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_139, App if TYPE_CHECKING or _coconut_type(App) is _coconut_type else _coconut_checkable(App))):  #1233 (line in Coconut source)
                        _coconut_match_temp_118 = _coconut_match_fields(_coconut_match_temp_139, App, 'App', 2)  # type: _coconut_matched_fields  #1233 (line in Coconut source)
                        if _coconut_match_temp_118 is not None:  #1233 (line in Coconut source)
                            _coconut_match_temp_140 = _coconut_match_temp_118[0]  #1233 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_140, Builtin if TYPE_CHECKING or _coconut_type(Builtin) is _coconut_type else _coconut_checkable(Builtin)):  #1233 (line in Coconut source)
                                _coconut_match_temp_141 = _coconut_match_fields(_coconut_match_temp_140, Builtin, 'Builtin', 1)  # type: _coconut_matched_fields  #1233 (line in Coconut source)
                                if (_coconut_match_temp_141 is not None) and (_coconut_match_temp_141[0] == "None"):  #1233 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #1233 (line in Coconut source)
                                        _coconut_match_check_8 = True  #1233 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_141 is None:  #1233 (line in Coconut source)
                                    _coconut_match_check_8 = None  #1233 (line in Coconut source)
                                    _coconut_match_left_out_7 = (_coconut_match_temp_140, Builtin, 'Builtin', 1, ())  #1233 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_118 is None:  #1233 (line in Coconut source)
                            _coconut_match_check_8 = None  #1233 (line in Coconut source)
                            _coconut_match_left_out_7 = (_coconut_match_temp_139, App, 'App', 2, ())  #1233 (line in Coconut source)
                if _coconut_match_check_8:  #1233 (line in Coconut source)

                    return _coconut_tail_call_of(Success)(None)  #1233 (line in Coconut source)

        if not _coconut_match_check_8:  #1234 (line in Coconut source)
            if _coconut_match_args_len == 1:  #1234 (line in Coconut source)
                _coconut_match_temp_142 = _coconut_match_args[0]  #1234 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_142, Field if TYPE_CHECKING or _coconut_type(Field) is _coconut_type else _coconut_checkable(Field)):  #1234 (line in Coconut source)
                    _coconut_match_temp_143 = _coconut_match_fields(_coconut_match_temp_142, Field, 'Field', 2)  # type: _coconut_matched_fields  #1234 (line in Coconut source)
                    if _coconut_match_temp_143 is not None:  #1234 (line in Coconut source)
                        _coconut_match_temp_144 = _coconut_match_temp_143[0]  #1234 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_143[1]  #1234 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_144, Union if TYPE_CHECKING or _coconut_type(Union) is _coconut_type else _coconut_checkable(Union)):  #1234 (line in Coconut source)
                            _coconut_match_temp_145 = _coconut_match_fields(_coconut_match_temp_144, Union, 'Union', 1)  # type: _coconut_matched_fields  #1234 (line in Coconut source)
                            if _coconut_match_temp_145 is not None:  #1234 (line in Coconut source)
                                if not _coconut_match_kwargs:  #1234 (line in Coconut source)
                                    _coconut_match_check_8 = True  #1234 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_145 is None:  #1234 (line in Coconut source)
                                _coconut_match_check_8 = None  #1234 (line in Coconut source)
                                _coconut_match_left_out_7 = (_coconut_match_temp_144, Union, 'Union', 1, ())  #1234 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_143 is None:  #1234 (line in Coconut source)
                        _coconut_match_check_8 = None  #1234 (line in Coconut source)
                        _coconut_match_left_out_7 = (_coconut_match_temp_142, Field, 'Field', 2, ())  #1234 (line in Coconut source)
            if _coconut_match_check_8:  #1234 (line in Coconut source)
                name = _coconut_match_set_name_name  #1234 (line in Coconut source)

                return _coconut_tail_call_of(Success)(name)  #1234 (line in Coconut source)

        if not _coconut_match_check_8:  #1235 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_3:  #1235 (line in Coconut source)
                if _coconut_match_args_len == 1:  #1235 (line in Coconut source)
                    _coconut_match_temp_146 = _coconut_match_args[0]  #1235 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_146, App if TYPE_CHECKING or _coconut_type(App) is _coconut_type else _coconut_checkable(App))):  #1235 (line in Coconut source)
                        _coconut_match_temp_147 = _coconut_match_fields(_coconut_match_temp_146, App, 'App', 2) if TYPE_CHECKING or _coconut_match_temp_118 is not _coconut_match_temp_146 else _coconut_match_temp_146  # type: _coconut_matched_fields  #1235 (line in Coconut source)
                        if _coconut_match_temp_147 is not None:  #1235 (line in Coconut source)
                            _coconut_match_temp_148 = _coconut_match_temp_147[0]  #1235 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_147[1]  #1235 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_148, Field if TYPE_CHECKING or _coconut_type(Field) is _coconut_type else _coconut_checkable(Field)):  #1235 (line in Coconut source)
                                _coconut_match_temp_149 = _coconut_match_fields(_coconut_match_temp_148, Field, 'Field', 2)  # type: _coconut_matched_fields  #1235 (line in Coconut source)
                                if _coconut_match_temp_149 is not None:  #1235 (line in Coconut source)
                                    _coconut_match_temp_150 = _coconut_match_temp_149[0]  #1235 (line in Coconut source)
                                    if _coconut.isinstance(_coconut_match_temp_150, Union if TYPE_CHECKING or _coconut_type(Union) is _coconut_type else _coconut_checkable(Union)):  #1235 (line in Coconut source)
                                        _coconut_match_temp_151 = _coconut_match_fields(_coconut_match_temp_150, Union, 'Union', 1)  # type: _coconut_matched_fields  #1235 (line in Coconut source)
                                        if _coconut_match_temp_151 is not None:  #1235 (line in Coconut source)
                                            if not _coconut_match_kwargs:  #1235 (line in Coconut source)
                                                _coconut_match_check_8 = True  #1235 (line in Coconut source)
                                        elif not TYPE_CHECKING and _coconut_match_temp_151 is None:  #1235 (line in Coconut source)
                                            _coconut_match_check_8 = None  #1235 (line in Coconut source)
                                            _coconut_match_left_out_7 = (_coconut_match_temp_150, Union, 'Union', 1, ())  #1235 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_149 is None:  #1235 (line in Coconut source)
                                    _coconut_match_check_8 = None  #1235 (line in Coconut source)
                                    _coconut_match_left_out_7 = (_coconut_match_temp_148, Field, 'Field', 2, ())  #1235 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_147 is None:  #1235 (line in Coconut source)
                            _coconut_match_check_8 = None  #1235 (line in Coconut source)
                            _coconut_match_left_out_7 = (_coconut_match_temp_146, App, 'App', 2, ())  #1235 (line in Coconut source)
                if _coconut_match_check_8:  #1235 (line in Coconut source)
                    x = _coconut_match_set_name_x  #1235 (line in Coconut source)

                    return _coconut_tail_call_of(_dynamic)(x)  #1235 (line in Coconut source)

        if not _coconut_match_check_8:  #1236 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #1236 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("e" in _coconut_match_kwargs)):  #1236 (line in Coconut source)
                _coconut_match_temp_152 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("e")  #1236 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_152, DateLiteral if TYPE_CHECKING or _coconut_type(DateLiteral) is _coconut_type else _coconut_checkable(DateLiteral)):  #1236 (line in Coconut source)
                    _coconut_match_set_name_e = _coconut_match_temp_152  #1236 (line in Coconut source)
                    _coconut_match_temp_153 = _coconut_match_fields(_coconut_match_temp_152, DateLiteral, 'DateLiteral', 3)  # type: _coconut_matched_fields  #1236 (line in Coconut source)
                    if _coconut_match_temp_153 is not None:  #1236 (line in Coconut source)
                        if not _coconut_match_kwargs:  #1236 (line in Coconut source)
                            _coconut_match_check_8 = True  #1236 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_153 is None:  #1236 (line in Coconut source)
                        _coconut_match_check_8 = None  #1236 (line in Coconut source)
                        _coconut_match_left_out_7 = (_coconut_match_temp_152, DateLiteral, 'DateLiteral', 3, ())  #1236 (line in Coconut source)
            if _coconut_match_check_8:  #1236 (line in Coconut source)
                e = _coconut_match_set_name_e  #1236 (line in Coconut source)

                return _coconut_tail_call_of(day.extract)(e)  #1236 (line in Coconut source)

        if not _coconut_match_check_8:  #1237 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #1237 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("e" in _coconut_match_kwargs)):  #1237 (line in Coconut source)
                _coconut_match_temp_154 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("e")  #1237 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_154, TimeLiteral if TYPE_CHECKING or _coconut_type(TimeLiteral) is _coconut_type else _coconut_checkable(TimeLiteral)):  #1237 (line in Coconut source)
                    _coconut_match_set_name_e = _coconut_match_temp_154  #1237 (line in Coconut source)
                    _coconut_match_temp_155 = _coconut_match_fields(_coconut_match_temp_154, TimeLiteral, 'TimeLiteral', 4)  # type: _coconut_matched_fields  #1237 (line in Coconut source)
                    if _coconut_match_temp_155 is not None:  #1237 (line in Coconut source)
                        if not _coconut_match_kwargs:  #1237 (line in Coconut source)
                            _coconut_match_check_8 = True  #1237 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_155 is None:  #1237 (line in Coconut source)
                        _coconut_match_check_8 = None  #1237 (line in Coconut source)
                        _coconut_match_left_out_7 = (_coconut_match_temp_154, TimeLiteral, 'TimeLiteral', 4, ())  #1237 (line in Coconut source)
            if _coconut_match_check_8:  #1237 (line in Coconut source)
                e = _coconut_match_set_name_e  #1237 (line in Coconut source)

                return _coconut_tail_call_of(timeOfDay.extract)(e)  #1237 (line in Coconut source)

        if not _coconut_match_check_8:  #1238 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #1238 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("e" in _coconut_match_kwargs)):  #1238 (line in Coconut source)
                _coconut_match_temp_156 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("e")  #1238 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_156, TimeZoneLiteral if TYPE_CHECKING or _coconut_type(TimeZoneLiteral) is _coconut_type else _coconut_checkable(TimeZoneLiteral)):  #1238 (line in Coconut source)
                    _coconut_match_set_name_e = _coconut_match_temp_156  #1238 (line in Coconut source)
                    _coconut_match_temp_157 = _coconut_match_fields(_coconut_match_temp_156, TimeZoneLiteral, 'TimeZoneLiteral', 1)  # type: _coconut_matched_fields  #1238 (line in Coconut source)
                    if _coconut_match_temp_157 is not None:  #1238 (line in Coconut source)
                        if not _coconut_match_kwargs:  #1238 (line in Coconut source)
                            _coconut_match_check_8 = True  #1238 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_157 is None:  #1238 (line in Coconut source)
                        _coconut_match_check_8 = None  #1238 (line in Coconut source)
                        _coconut_match_left_out_7 = (_coconut_match_temp_156, TimeZoneLiteral, 'TimeZoneLiteral', 1, ())  #1238 (line in Coconut source)
            if _coconut_match_check_8:  #1238 (line in Coconut source)
                e = _coconut_match_set_name_e  #1238 (line in Coconut source)

                return _coconut_tail_call_of(timeZone.extract)(e)  #1238 (line in Coconut source)

        if not _coconut_match_check_8:  #1239 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #1239 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("e" in _coconut_match_kwargs)):  #1239 (line in Coconut source)
                _coconut_match_temp_158 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("e")  #1239 (line in Coconut source)
                _coconut_match_set_name_e = _coconut_match_temp_158  #1239 (line in Coconut source)
                if not _coconut_match_kwargs:  #1239 (line in Coconut source)
                    _coconut_match_check_8 = True  #1239 (line in Coconut source)
            if _coconut_match_check_8:  #1239 (line in Coconut source)
                e = _coconut_match_set_name_e  #1239 (line in Coconut source)

                return _coconut_tail_call_of(typeError)(Builtin("_"), e)  #1239 (line in Coconut source)




        if not _coconut_match_check_8:  #1221 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _dynamic', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_8 is None and _coconut_match_left_out_7)  #1221 (line in Coconut source)




dynamic: Decoder[T.Any] = Decoder(_dynamic, Builtin("_"))  #1243 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1243 (line in Coconut source)


__all__ = [  #1246 (line in Coconut source)
    "InvalidDecoder",  #1247 (line in Coconut source)
    "ExtractError",  #1248 (line in Coconut source)
    "TypeMismatch",  #1249 (line in Coconut source)
    "ExtractionError",  #1250 (line in Coconut source)
    "ExtractErrors",  #1251 (line in Coconut source)
    "Extractor",  #1252 (line in Coconut source)
    "extractError",  #1253 (line in Coconut source)
    "typeError",  #1254 (line in Coconut source)
    "Decoder",  #1255 (line in Coconut source)
    "Encoder",  #1256 (line in Coconut source)
    "accepts",  #1257 (line in Coconut source)
    "bool_",  #1258 (line in Coconut source)
    "natural",  #1259 (line in Coconut source)
    "integer",  #1260 (line in Coconut source)
    "int_",  #1261 (line in Coconut source)
    "double",  #1262 (line in Coconut source)
    "scientific",  #1263 (line in Coconut source)
    "strictText",  #1264 (line in Coconut source)
    "strictBytes",  #1265 (line in Coconut source)
    "day",  #1266 (line in Coconut source)
    "timeOfDay",  #1267 (line in Coconut source)
    "timeZone",  #1268 (line in Coconut source)
    "bounded",  #1269 (line in Coconut source)
    "maybe_",  #1270 (line in Coconut source)
    "list_",  #1271 (line in Coconut source)
    "sequence",  #1272 (line in Coconut source)
    "nonEmpty",  #1273 (line in Coconut source)
    "setIgnoringDuplicates",  #1274 (line in Coconut source)
    "setFromDistinctList",  #1275 (line in Coconut source)
    "map_",  #1276 (line in Coconut source)
    "pairFromMapEntry",  #1277 (line in Coconut source)
    "pair",  #1278 (line in Coconut source)
    "unit",  #1279 (line in Coconut source)
    "localTime",  #1280 (line in Coconut source)
    "zonedTime",  #1281 (line in Coconut source)
    "utcTime",  #1282 (line in Coconut source)
    "function",  #1283 (line in Coconut source)
    "extracted",  #1284 (line in Coconut source)
    "RecordDecoder",  #1285 (line in Coconut source)
    "field",  #1286 (line in Coconut source)
    "record",  #1287 (line in Coconut source)
    "UnionDecoder",  #1288 (line in Coconut source)
    "constructor",  #1289 (line in Coconut source)
    "union_",  #1290 (line in Coconut source)
    "RecordEncoder",  #1291 (line in Coconut source)
    "encodeField",  #1292 (line in Coconut source)
    "encodeFieldWith",  #1293 (line in Coconut source)
    "recordEncoder",  #1294 (line in Coconut source)
    "UnionEncoder",  #1295 (line in Coconut source)
    "encodeConstructor",  #1296 (line in Coconut source)
    "encodeConstructorWith",  #1297 (line in Coconut source)
    "unionEncoder",  #1298 (line in Coconut source)
    "SingletonConstructors",  #1299 (line in Coconut source)
    "Bare",  #1300 (line in Coconut source)
    "Wrapped",  #1301 (line in Coconut source)
    "InterpretOptions",  #1302 (line in Coconut source)
    "defaultInterpretOptions",  #1303 (line in Coconut source)
    "auto",  #1304 (line in Coconut source)
    "inject",  #1305 (line in Coconut source)
    "genericAuto",  #1306 (line in Coconut source)
    "genericAutoWith",  #1307 (line in Coconut source)
    "genericToDhall",  #1308 (line in Coconut source)
    "genericToDhallWith",  #1309 (line in Coconut source)
    "dynamic"]  #1310 (line in Coconut source)
