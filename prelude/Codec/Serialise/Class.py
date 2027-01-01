#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xef10215d

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../prelude-source/Codec/Serialise/Class.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Codec.Serialise.Class (the serialise package): the class of types that can be
written in CBOR, which has instances for the prelude's types and any data type,
union, or dataclass.

A type of your own can be written in another way by defining __encode__, which
gives an Encoding (see Codec.CBOR.Encoding), and __decode__, a static method
that makes a value from a Term (see Codec.CBOR.Term), and the type's arguments
if it's generic. It can raise a DeserialiseFailure:

    data Celsius(degrees: float):
        def __encode__(self) -> bytes = encodeDouble(self.degrees)

        @staticmethod
        def __decode__(term: Term) -> Celsius = Celsius(decode(float, term))
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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



import collections.abc as _abc  #18 (line in Coconut source)
import dataclasses as _dataclasses  #19 (line in Coconut source)
if TYPE_CHECKING:  #20 (line in Coconut source)
    import typing as T  #20 (line in Coconut source)
else:  #20 (line in Coconut source)
    try:  #20 (line in Coconut source)
        T = _coconut.typing  #20 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #20 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #20 (line in Coconut source)
from fractions import Fraction as _Fraction  #21 (line in Coconut source)

from prelude.base.classes import asTypeOf  #23 (line in Coconut source)
from prelude.base.instances import defines  #24 (line in Coconut source)
from prelude.base.instances import method  #24 (line in Coconut source)
from prelude.base.instances import noInstance  #24 (line in Coconut source)
from prelude.base.newtype import Wrapper  #25 (line in Coconut source)
from prelude.base.types import Just  #26 (line in Coconut source)
from prelude.base.types import Maybe  #26 (line in Coconut source)
from prelude.base.types import Nothing  #26 (line in Coconut source)
from prelude.base.types import nothing  #26 (line in Coconut source)
from prelude.Codec.CBOR.Encoding import Encoding  #27 (line in Coconut source)
from prelude.Codec.CBOR.Encoding import encodeBreak  #27 (line in Coconut source)
from prelude.Codec.CBOR.Encoding import encodeDouble  #27 (line in Coconut source)
from prelude.Codec.CBOR.Encoding import encodeInteger  #27 (line in Coconut source)
from prelude.Codec.CBOR.Encoding import encodeListLen  #27 (line in Coconut source)
from prelude.Codec.CBOR.Encoding import encodeListLenIndef  #27 (line in Coconut source)
from prelude.Codec.CBOR.Encoding import encodeMapLen  #27 (line in Coconut source)
from prelude.Codec.CBOR.Encoding import encodeNull  #27 (line in Coconut source)
from prelude.Codec.CBOR.Encoding import encodeTag  #27 (line in Coconut source)
from prelude.Codec.CBOR.Term import TSimple  #38 (line in Coconut source)
from prelude.Codec.CBOR.Term import TTagged  #38 (line in Coconut source)
from prelude.Codec.CBOR.Term import Term  #38 (line in Coconut source)
from prelude.Codec.CBOR.Term import encodeTerm  #38 (line in Coconut source)
from prelude.Data.Fixed import Fixed  #39 (line in Coconut source)
from prelude.Data.Fixed import Pico  #39 (line in Coconut source)
from prelude.Data.Int import FixedInt  #40 (line in Coconut source)
from prelude.Data.List.NonEmpty import NonEmpty  #41 (line in Coconut source)
from prelude.Data.Sequence import Seq  #42 (line in Coconut source)
from prelude.Data.Time.Clock import UTCTime  #43 (line in Coconut source)
from prelude.Data.Time.Clock import nominalDiffTimeToSeconds  #43 (line in Coconut source)
from prelude.Data.Time.Clock import posixSecondsToUTCTime  #43 (line in Coconut source)
from prelude.Data.Time.Clock import secondsToNominalDiffTime  #43 (line in Coconut source)
from prelude.Data.Time.Clock import utcTimeToPOSIXSeconds  #43 (line in Coconut source)
from prelude.Data.Time.Format.ISO8601 import iso8601ParseM  #50 (line in Coconut source)
from prelude.Data.Tree import Node  #51 (line in Coconut source)
from prelude.Numeric.Natural import Natural  #52 (line in Coconut source)
from prelude.typevars import TypeForm  #53 (line in Coconut source)
from prelude.util import _union_of  #54 (line in Coconut source)
from prelude.util import _union_variants  #54 (line in Coconut source)
from prelude.util import field_names  #54 (line in Coconut source)
from prelude.util import field_types  #54 (line in Coconut source)
from prelude.util import type_parts  #54 (line in Coconut source)


class DeserialiseFailure(Exception):  #57 (line in Coconut source)
    """
    data DeserialiseFailure = DeserialiseFailure ByteOffset String
    -- what's wrong with some bytes (without where, which the terms that values
    --  are made from don't know)
    """  #62 (line in Coconut source)


class Serialise(T.Protocol):  #65 (line in Coconut source)
    """
    class Serialise a where
        encode :: a -> Encoding
        decode :: Decoder s a
    -- overridden by __encode__ and __decode__
    """  #71 (line in Coconut source)
    def __encode__(self) -> Encoding:  #72 (line in Coconut source)
        ...  #72 (line in Coconut source)


    @staticmethod  #74 (line in Coconut source)
    def __decode__(term: Term, /) -> T.Any:  #75 (line in Coconut source)
        ...  #75 (line in Coconut source)


    # Writing:



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #75 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #75 (line in Coconut source)

def _all(xs: _coconut.typing.Iterable[T.Any]) -> Encoding:  #81 (line in Coconut source)
    return b"".join(map(encode, xs))  #81 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_all)  #81 (line in Coconut source)


@_coconut_tco  #84 (line in Coconut source)
def _long(xs: _coconut.typing.Sequence[T.Any]) -> Encoding:  #84 (line in Coconut source)
    """A list, as Haskell writes them."""  #85 (line in Coconut source)
    if xs:  #86 (line in Coconut source)
        return encodeListLenIndef + _all(xs) + encodeBreak  #86 (line in Coconut source)
    return _coconut_tail_call_of(encodeListLen)(0)  #86 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_long)  #84 (line in Coconut source)


def _exactly_these(xs: _coconut.typing.Sequence[T.Any]) -> Encoding:  #89 (line in Coconut source)
    return encodeListLen(len(xs)) + _all(xs)  #89 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_exactly_these)  #89 (line in Coconut source)


@_coconut_tco  #92 (line in Coconut source)
def _sorted(xs: _coconut.typing.Iterable[T.Any]) -> T.List[T.Any]:  #92 (line in Coconut source)
    """In order, if they have one, so that equal sets and maps are the same bytes."""  #93 (line in Coconut source)
    listed = list(xs)  #94 (line in Coconut source)
    return _coconut_tail_call_of(safe_call(sorted, listed).result_or)(listed)  #95 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sorted)  #92 (line in Coconut source)


if TYPE_CHECKING:  #98 (line in Coconut source)
    @_coconut_tco  #98 (line in Coconut source)
    def encode(x: T.Any) -> Encoding:  #98 (line in Coconut source)
        """
    encode :: Serialise a => a -> Encoding
    """  #98 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #111 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #112 (line in Coconut source)
        _coconut_case_x_0 = x  #103 (line in Coconut source)
        if (defines)(_coconut_case_x_0, "__encode__"):  #103 (line in Coconut source)
            return method(_coconut_case_x_0, "__encode__")()  #103 (line in Coconut source)
        _coconut_case_item_0 = x  #104 (line in Coconut source)
        if _coconut.bool():  #105 (line in Coconut source)
            _coconut_case_x_1 = _coconut_sentinel  #104 (line in Coconut source)
            return (encodeTerm(_coconut_case_x_1) if (_coconut.isinstance)(_coconut_case_x_1, bool) else encodeInteger(_coconut_case_x_1))  #105 (line in Coconut source)
        if _coconut.isinstance(x, float):  #107 (line in Coconut source)
            _coconut_case_x_2 = _coconut_sentinel  #107 (line in Coconut source)
            return encodeDouble(_coconut_case_x_2)  #107 (line in Coconut source)
        _coconut_case_item_1 = x  #108 (line in Coconut source)
        if _coconut.bool():  #108 (line in Coconut source)
            _coconut_case_x_3 = _coconut_sentinel  #108 (line in Coconut source)
            return encodeTerm(_coconut_case_x_3)  #108 (line in Coconut source)
        _coconut_case_x_4 = _coconut_sentinel  #109 (line in Coconut source)
        if _coconut_case_x_4 is None or type(_coconut_case_x_4) is tuple and not _coconut_case_x_4:  #109 (line in Coconut source)
            return encodeNull  #109 (line in Coconut source)
        _coconut_case_item_2 = x  #110 (line in Coconut source)
        if _coconut.bool():  #110 (line in Coconut source)
            _coconut_case_x_5 = _coconut_sentinel  #110 (line in Coconut source)
            return encodeTerm(_coconut_case_x_5)  #110 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #111 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_0):  #111 (line in Coconut source)
            return encodeListLen(0)  #111 (line in Coconut source)
        if _coconut.isinstance(x, Just):  #112 (line in Coconut source)
            _coconut_case_x_6 = _coconut_sentinel  #112 (line in Coconut source)
            return encodeListLen(1) + encode(_coconut_case_x_6)  #112 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(Fixed, _coconut.typing.cast(Fixed, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #113 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_1):  #113 (line in Coconut source)
            _coconut_case_x_7 = _coconut_sentinel  #113 (line in Coconut source)
            return encodeInteger(_coconut_case_x_7.__fromEnum__())  #113 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(_Fraction, _coconut.typing.cast(_Fraction, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #114 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_2):  #114 (line in Coconut source)
            _coconut_case_x_8 = _coconut_sentinel  #114 (line in Coconut source)
            return _exactly_these((_coconut_case_x_8.numerator, _coconut_case_x_8.denominator))  #114 (line in Coconut source)
        _coconut_case_instance_3 = _coconut.instance_of(complex, _coconut.typing.cast(complex, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #115 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_3):  #115 (line in Coconut source)
            _coconut_case_x_9 = _coconut_sentinel  #115 (line in Coconut source)
            return _exactly_these((_coconut_case_x_9.real, _coconut_case_x_9.imag))  #115 (line in Coconut source)
        _coconut_case_instance_4 = _coconut.instance_of(UTCTime, _coconut.typing.cast(UTCTime, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #116 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_4):  #116 (line in Coconut source)
            _coconut_case_x_10 = _coconut_sentinel  #116 (line in Coconut source)
            return _time(_coconut_case_x_10)  #116 (line in Coconut source)
        if _coconut.isinstance(x, list):  #117 (line in Coconut source)
            _coconut_case_x_11 = _coconut_sentinel  #117 (line in Coconut source)
            return _long(_coconut_case_x_11)  #117 (line in Coconut source)
        _coconut_case_instance_5 = _coconut.instance_of(NonEmpty, _coconut.typing.cast(NonEmpty, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #118 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_5):  #118 (line in Coconut source)
            _coconut_case_x_12 = _coconut_sentinel  #118 (line in Coconut source)
            return _long([_coconut_case_x_12.head, *_coconut_case_x_12.tail])  #118 (line in Coconut source)
        _coconut_case_instance_6 = _coconut.instance_of(Seq, _coconut.typing.cast(Seq, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #119 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_6):  #119 (line in Coconut source)
            _coconut_case_x_13 = _coconut_sentinel  #119 (line in Coconut source)
            return _exactly_these(_coconut_case_x_13.items)  #119 (line in Coconut source)
        _coconut_case_instance_7 = _coconut.instance_of(_abc.Mapping, _coconut.typing.cast(_abc.Mapping, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #120 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_7):  #120 (line in Coconut source)
            _coconut_case_x_14 = _coconut_sentinel  #120 (line in Coconut source)
            return encodeMapLen(len(_coconut_case_x_14)) + _all((part for key in _sorted(_coconut_case_x_14) for part in (key, _coconut_case_x_14[key])))  #121 (line in Coconut source)
        _coconut_case_instance_8 = _coconut.instance_of(_abc.Set, _coconut.typing.cast(_abc.Set, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #122 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_8):  #122 (line in Coconut source)
            _coconut_case_x_15 = _coconut_sentinel  #122 (line in Coconut source)
            return _exactly_these(_sorted(_coconut_case_x_15))  #122 (line in Coconut source)
        _coconut_case_instance_9 = _coconut.instance_of(Wrapper, _coconut.typing.cast(Wrapper, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #123 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_9):  #123 (line in Coconut source)
            _coconut_case_x_16 = _coconut_sentinel  #123 (line in Coconut source)
            return encode(_coconut_case_x_16.unwrap())  #123 (line in Coconut source)
        _coconut_case_instance_10 = _coconut.instance_of(Node, _coconut.typing.cast(Node, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #124 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_10):  #124 (line in Coconut source)
            _coconut_case_x_17 = _coconut_sentinel  #124 (line in Coconut source)
            return _exactly_these((_coconut_case_x_17.rootLabel, _coconut_case_x_17.subForest))  #124 (line in Coconut source)
        _coconut_case_x_18 = _coconut_sentinel  #125 (line in Coconut source)
        if type(_coconut_case_x_18) is tuple:  #125 (line in Coconut source)
            return _exactly_these(_coconut_case_x_18)  #125 (line in Coconut source)
        _coconut_case_x_19 = _coconut_sentinel  #126 (line in Coconut source)
        if (hasattr)(type(_coconut_case_x_19), "_fields") or _dataclasses.is_dataclass(_coconut_case_x_19):  #126 (line in Coconut source)
            _coconut_where_fields_0 = [getattr(_coconut_case_x_19, name) for name in field_names(type(_coconut_case_x_19))]  #128 (line in Coconut source)
            _coconut_where_which_0 = _constructors(type(_coconut_case_x_19)).index(type(_coconut_case_x_19))  #129 (line in Coconut source)
            return encodeListLen(len(_coconut_where_fields_0) + 1) + encodeInteger(_coconut_where_which_0) + _all(_coconut_where_fields_0)  #127 (line in Coconut source)

        _coconut_case_instance_11 = _coconut.instance_of(_abc.Iterable, _coconut.typing.cast(_abc.Iterable, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #130 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_11):  #130 (line in Coconut source)
            _coconut_case_x_20 = _coconut_sentinel  #130 (line in Coconut source)
            return _exactly_these(list(_coconut_case_x_20))  #130 (line in Coconut source)
        _coconut_case_x_21 = _coconut_sentinel  #131 (line in Coconut source)
        return noInstance("Serialise", _coconut_case_x_21)  #131 (line in Coconut source)


else:  #98 (line in Coconut source)
    @_coconut_tco  #98 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'Encoding'})  #98 (line in Coconut source)
    def encode(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #98 (line in Coconut source)
        """
    encode :: Serialise a => a -> Encoding
    """  #98 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #98 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #98 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #98 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #98 (line in Coconut source)
        if not _coconut_match_check_0:  #103 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #103 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #103 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #103 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_0  #103 (line in Coconut source)
                if not _coconut_match_kwargs:  #103 (line in Coconut source)
                    _coconut_match_check_0 = True  #103 (line in Coconut source)
            if _coconut_match_check_0:  #103 (line in Coconut source)
                x = _coconut_match_set_name_x  #103 (line in Coconut source)
                if (defines)(x, "__encode__"):  #103 (line in Coconut source)

                    return _coconut_tail_call_of(method(x, "__encode__"))()  #103 (line in Coconut source)
                else:  #103 (line in Coconut source)
                    _coconut_match_check_0 = False  #103 (line in Coconut source)

        if not _coconut_match_check_0:  #104 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #104 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #104 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #104 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_1, (bool, int)):  #104 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_1  #104 (line in Coconut source)
                    if not _coconut_match_kwargs:  #104 (line in Coconut source)
                        _coconut_match_check_0 = True  #104 (line in Coconut source)
            if _coconut_match_check_0:  #104 (line in Coconut source)
                x = _coconut_match_set_name_x  #104 (line in Coconut source)

                if (_coconut.isinstance)(x, bool):  #105 (line in Coconut source)
                    return _coconut_tail_call_of(encodeTerm)(x)  #105 (line in Coconut source)
                return _coconut_tail_call_of(encodeInteger)(x)  #105 (line in Coconut source)

        if not _coconut_match_check_0:  #107 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #107 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #107 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #107 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_2, float):  #107 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_2  #107 (line in Coconut source)
                    if not _coconut_match_kwargs:  #107 (line in Coconut source)
                        _coconut_match_check_0 = True  #107 (line in Coconut source)
            if _coconut_match_check_0:  #107 (line in Coconut source)
                x = _coconut_match_set_name_x  #107 (line in Coconut source)

                return _coconut_tail_call_of(encodeDouble)(x)  #107 (line in Coconut source)

        if not _coconut_match_check_0:  #108 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #108 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #108 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #108 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_3, (str, bytes)):  #108 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_3  #108 (line in Coconut source)
                    if not _coconut_match_kwargs:  #108 (line in Coconut source)
                        _coconut_match_check_0 = True  #108 (line in Coconut source)
            if _coconut_match_check_0:  #108 (line in Coconut source)
                x = _coconut_match_set_name_x  #108 (line in Coconut source)

                return _coconut_tail_call_of(encodeTerm)(x)  #108 (line in Coconut source)

        if not _coconut_match_check_0:  #109 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #109 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #109 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #109 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_4  #109 (line in Coconut source)
                if not _coconut_match_kwargs:  #109 (line in Coconut source)
                    _coconut_match_check_0 = True  #109 (line in Coconut source)
            if _coconut_match_check_0:  #109 (line in Coconut source)
                x = _coconut_match_set_name_x  #109 (line in Coconut source)
                if x is None or type(x) is tuple and not x:  #109 (line in Coconut source)

                    return encodeNull  #109 (line in Coconut source)
                else:  #109 (line in Coconut source)
                    _coconut_match_check_0 = False  #109 (line in Coconut source)

        if not _coconut_match_check_0:  #110 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #110 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #110 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #110 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_5, (TTagged, TSimple)):  #110 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_5  #110 (line in Coconut source)
                    if not _coconut_match_kwargs:  #110 (line in Coconut source)
                        _coconut_match_check_0 = True  #110 (line in Coconut source)
            if _coconut_match_check_0:  #110 (line in Coconut source)
                x = _coconut_match_set_name_x  #110 (line in Coconut source)

                return _coconut_tail_call_of(encodeTerm)(x)  #110 (line in Coconut source)

        if not _coconut_match_check_0:  #111 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #111 (line in Coconut source)
            if _coconut_match_args_len == 1:  #111 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #111 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #111 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #111 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #111 (line in Coconut source)
                        if not _coconut_match_kwargs:  #111 (line in Coconut source)
                            _coconut_match_check_0 = True  #111 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_7 is None:  #111 (line in Coconut source)
                        _coconut_match_check_0 = None  #111 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_6, Nothing, 'Nothing', 0, ())  #111 (line in Coconut source)
            if _coconut_match_check_0:  #111 (line in Coconut source)

                return _coconut_tail_call_of(encodeListLen)(0)  #111 (line in Coconut source)

        if not _coconut_match_check_0:  #112 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #112 (line in Coconut source)
            if _coconut_match_args_len == 1:  #112 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #112 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #112 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, Just, 'Just', 1)  # type: _coconut_matched_fields  #112 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #112 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_9[0]  #112 (line in Coconut source)
                        if not _coconut_match_kwargs:  #112 (line in Coconut source)
                            _coconut_match_check_0 = True  #112 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_9 is None:  #112 (line in Coconut source)
                        _coconut_match_check_0 = None  #112 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_8, Just, 'Just', 1, ())  #112 (line in Coconut source)
            if _coconut_match_check_0:  #112 (line in Coconut source)
                x = _coconut_match_set_name_x  #112 (line in Coconut source)

                return encodeListLen(1) + encode(x)  #112 (line in Coconut source)

        if not _coconut_match_check_0:  #113 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #113 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #113 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #113 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_10, Fixed):  #113 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_10  #113 (line in Coconut source)
                    if not _coconut_match_kwargs:  #113 (line in Coconut source)
                        _coconut_match_check_0 = True  #113 (line in Coconut source)
            if _coconut_match_check_0:  #113 (line in Coconut source)
                x = _coconut_match_set_name_x  #113 (line in Coconut source)

                return _coconut_tail_call_of(encodeInteger)(x.__fromEnum__())  #113 (line in Coconut source)

        if not _coconut_match_check_0:  #114 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #114 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #114 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #114 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_11, _Fraction):  #114 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_11  #114 (line in Coconut source)
                    if not _coconut_match_kwargs:  #114 (line in Coconut source)
                        _coconut_match_check_0 = True  #114 (line in Coconut source)
            if _coconut_match_check_0:  #114 (line in Coconut source)
                x = _coconut_match_set_name_x  #114 (line in Coconut source)

                return _coconut_tail_call_of(_exactly_these)((x.numerator, x.denominator))  #114 (line in Coconut source)

        if not _coconut_match_check_0:  #115 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #115 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #115 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #115 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_12, complex):  #115 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_12  #115 (line in Coconut source)
                    if not _coconut_match_kwargs:  #115 (line in Coconut source)
                        _coconut_match_check_0 = True  #115 (line in Coconut source)
            if _coconut_match_check_0:  #115 (line in Coconut source)
                x = _coconut_match_set_name_x  #115 (line in Coconut source)

                return _coconut_tail_call_of(_exactly_these)((x.real, x.imag))  #115 (line in Coconut source)

        if not _coconut_match_check_0:  #116 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #116 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #116 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #116 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_13, UTCTime):  #116 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_13  #116 (line in Coconut source)
                    if not _coconut_match_kwargs:  #116 (line in Coconut source)
                        _coconut_match_check_0 = True  #116 (line in Coconut source)
            if _coconut_match_check_0:  #116 (line in Coconut source)
                x = _coconut_match_set_name_x  #116 (line in Coconut source)

                return _coconut_tail_call_of(_time)(x)  #116 (line in Coconut source)

        if not _coconut_match_check_0:  #117 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #117 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #117 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #117 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_14, list):  #117 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_14  #117 (line in Coconut source)
                    if not _coconut_match_kwargs:  #117 (line in Coconut source)
                        _coconut_match_check_0 = True  #117 (line in Coconut source)
            if _coconut_match_check_0:  #117 (line in Coconut source)
                x = _coconut_match_set_name_x  #117 (line in Coconut source)

                return _coconut_tail_call_of(_long)(x)  #117 (line in Coconut source)

        if not _coconut_match_check_0:  #118 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #118 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #118 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #118 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_15, NonEmpty):  #118 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_15  #118 (line in Coconut source)
                    if not _coconut_match_kwargs:  #118 (line in Coconut source)
                        _coconut_match_check_0 = True  #118 (line in Coconut source)
            if _coconut_match_check_0:  #118 (line in Coconut source)
                x = _coconut_match_set_name_x  #118 (line in Coconut source)

                return _coconut_tail_call_of(_long)([x.head, *x.tail])  #118 (line in Coconut source)

        if not _coconut_match_check_0:  #119 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #119 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #119 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #119 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_16, Seq):  #119 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_16  #119 (line in Coconut source)
                    if not _coconut_match_kwargs:  #119 (line in Coconut source)
                        _coconut_match_check_0 = True  #119 (line in Coconut source)
            if _coconut_match_check_0:  #119 (line in Coconut source)
                x = _coconut_match_set_name_x  #119 (line in Coconut source)

                return _coconut_tail_call_of(_exactly_these)(x.items)  #119 (line in Coconut source)

        if not _coconut_match_check_0:  #120 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #120 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #120 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #120 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_17, _abc.Mapping):  #120 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_17  #120 (line in Coconut source)
                    if not _coconut_match_kwargs:  #120 (line in Coconut source)
                        _coconut_match_check_0 = True  #120 (line in Coconut source)
            if _coconut_match_check_0:  #120 (line in Coconut source)
                x = _coconut_match_set_name_x  #120 (line in Coconut source)

                return encodeMapLen(len(x)) + _all((part for key in _sorted(x) for part in (key, x[key])))  #121 (line in Coconut source)

        if not _coconut_match_check_0:  #122 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #122 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #122 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #122 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_18, _abc.Set):  #122 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_18  #122 (line in Coconut source)
                    if not _coconut_match_kwargs:  #122 (line in Coconut source)
                        _coconut_match_check_0 = True  #122 (line in Coconut source)
            if _coconut_match_check_0:  #122 (line in Coconut source)
                x = _coconut_match_set_name_x  #122 (line in Coconut source)

                return _coconut_tail_call_of(_exactly_these)(_sorted(x))  #122 (line in Coconut source)

        if not _coconut_match_check_0:  #123 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #123 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #123 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #123 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_19, Wrapper):  #123 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_19  #123 (line in Coconut source)
                    if not _coconut_match_kwargs:  #123 (line in Coconut source)
                        _coconut_match_check_0 = True  #123 (line in Coconut source)
            if _coconut_match_check_0:  #123 (line in Coconut source)
                x = _coconut_match_set_name_x  #123 (line in Coconut source)

                return _coconut_tail_call_of(encode)(x.unwrap())  #123 (line in Coconut source)

        if not _coconut_match_check_0:  #124 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #124 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #124 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #124 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_20, Node):  #124 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_20  #124 (line in Coconut source)
                    if not _coconut_match_kwargs:  #124 (line in Coconut source)
                        _coconut_match_check_0 = True  #124 (line in Coconut source)
            if _coconut_match_check_0:  #124 (line in Coconut source)
                x = _coconut_match_set_name_x  #124 (line in Coconut source)

                return _coconut_tail_call_of(_exactly_these)((x.rootLabel, x.subForest))  #124 (line in Coconut source)

        if not _coconut_match_check_0:  #125 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #125 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #125 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #125 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_21  #125 (line in Coconut source)
                if not _coconut_match_kwargs:  #125 (line in Coconut source)
                    _coconut_match_check_0 = True  #125 (line in Coconut source)
            if _coconut_match_check_0:  #125 (line in Coconut source)
                x = _coconut_match_set_name_x  #125 (line in Coconut source)
                if type(x) is tuple:  #125 (line in Coconut source)

                    return _coconut_tail_call_of(_exactly_these)(x)  #125 (line in Coconut source)
                else:  #125 (line in Coconut source)
                    _coconut_match_check_0 = False  #125 (line in Coconut source)

        if not _coconut_match_check_0:  #126 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #126 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #126 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #126 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_22  #126 (line in Coconut source)
                if not _coconut_match_kwargs:  #126 (line in Coconut source)
                    _coconut_match_check_0 = True  #126 (line in Coconut source)
            if _coconut_match_check_0:  #126 (line in Coconut source)
                x = _coconut_match_set_name_x  #126 (line in Coconut source)
                if (hasattr)(type(x), "_fields") or _dataclasses.is_dataclass(x):  #126 (line in Coconut source)

                    _coconut_where_fields_0 = [getattr(x, name) for name in field_names(type(x))]  #128 (line in Coconut source)
                    _coconut_where_which_0 = _constructors(type(x)).index(type(x))  #129 (line in Coconut source)
                    return encodeListLen(len(_coconut_where_fields_0) + 1) + encodeInteger(_coconut_where_which_0) + _all(_coconut_where_fields_0)  #127 (line in Coconut source)

                else:  #126 (line in Coconut source)
                    _coconut_match_check_0 = False  #126 (line in Coconut source)

        if not _coconut_match_check_0:  #130 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #130 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #130 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #130 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_23, _abc.Iterable):  #130 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_23  #130 (line in Coconut source)
                    if not _coconut_match_kwargs:  #130 (line in Coconut source)
                        _coconut_match_check_0 = True  #130 (line in Coconut source)
            if _coconut_match_check_0:  #130 (line in Coconut source)
                x = _coconut_match_set_name_x  #130 (line in Coconut source)

                return _coconut_tail_call_of(_exactly_these)(list(x))  #130 (line in Coconut source)

        if not _coconut_match_check_0:  #131 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #131 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #131 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #131 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_24  #131 (line in Coconut source)
                if not _coconut_match_kwargs:  #131 (line in Coconut source)
                    _coconut_match_check_0 = True  #131 (line in Coconut source)
            if _coconut_match_check_0:  #131 (line in Coconut source)
                x = _coconut_match_set_name_x  #131 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("Serialise", x)  #131 (line in Coconut source)



        if not _coconut_match_check_0:  #98 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def encode', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #98 (line in Coconut source)




def _constructors(cls: T.Any) -> T.Tuple[T.Any, ...]:  #134 (line in Coconut source)
    """A union's constructors, given it or one of them, or just the type itself."""  #135 (line in Coconut source)
    return _union_variants((cls if (__coconut_none_coalesce_0__ := _union_of(cls)) is None else __coconut_none_coalesce_0__)) or (cls,)  #136 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_constructors)  #134 (line in Coconut source)


def _time(t: UTCTime) -> Encoding:  #139 (line in Coconut source)
    """RFC 8943's extended time: the seconds, and the picoseconds."""  #140 (line in Coconut source)
    _coconut_where_seconds_0, _coconut_where_picoseconds_0 = divmod(  #146 (line in Coconut source)
        Pico(nominalDiffTimeToSeconds(utcTimeToPOSIXSeconds(t))).__fromEnum__(),  #147 (line in Coconut source)
        10**12)  #148 (line in Coconut source)


    # Reading:


    return (  #141 (line in Coconut source)
        encodeTag(1000)  #142 (line in Coconut source)
        + encodeMapLen(2)  #143 (line in Coconut source)
        + _all((1, _coconut_where_seconds_0, -12, _coconut_where_picoseconds_0)))  #144 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_time)  #139 (line in Coconut source)


def _expected(what: str, term: Term) -> T.NoReturn:  #155 (line in Coconut source)
    raise DeserialiseFailure(f"expected {what}, but got {_kind(term)}")  #156 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_expected)  #155 (line in Coconut source)


if TYPE_CHECKING:  #159 (line in Coconut source)
    def _kind(term: Term) -> str:  #159 (line in Coconut source)

        _coconut_case_fields_2 = _coconut_match_fields(None, TTagged, 'TTagged', 2)  # type: _coconut_matched_fields  #169 (line in Coconut source)
        if term is None:  #161 (line in Coconut source)
            return "null"  #161 (line in Coconut source)
        if _coconut.isinstance(term, bool):  #162 (line in Coconut source)
            return "a bool"  #162 (line in Coconut source)
        if _coconut.isinstance(term, int):  #163 (line in Coconut source)
            return "an integer"  #163 (line in Coconut source)
        if _coconut.isinstance(term, float):  #164 (line in Coconut source)
            return "a float"  #164 (line in Coconut source)
        if _coconut.isinstance(term, str):  #165 (line in Coconut source)
            return "a string"  #165 (line in Coconut source)
        if _coconut.isinstance(term, bytes):  #166 (line in Coconut source)
            return "bytes"  #166 (line in Coconut source)
        if _coconut.isinstance(term, list):  #167 (line in Coconut source)
            xs = term  #167 (line in Coconut source)
            return f"a list of length {len(xs)}"  #167 (line in Coconut source)
        if _coconut.isinstance(term, dict):  #168 (line in Coconut source)
            return "a map"  #168 (line in Coconut source)
        if _coconut.isinstance(term, TTagged):  #169 (line in Coconut source)
            tag = _coconut.data_fields_tuple(_coconut.fields_of(TTagged)(term))[0]  #169 (line in Coconut source)
            return f"something with the tag {tag}"  #169 (line in Coconut source)
        return repr(term)  #170 (line in Coconut source)


else:  #159 (line in Coconut source)
    @_coconut_match_params('0 term', {"term": 'Term', "return": 'str'})  #159 (line in Coconut source)
    def _kind(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #159 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #159 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #159 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #159 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #159 (line in Coconut source)
        if not _coconut_match_check_1:  #161 (line in Coconut source)
            if _coconut_match_args_len == 1:  #161 (line in Coconut source)
                if _coconut_match_args[0] is None:  #161 (line in Coconut source)
                    if not _coconut_match_kwargs:  #161 (line in Coconut source)
                        _coconut_match_check_1 = True  #161 (line in Coconut source)
            if _coconut_match_check_1:  #161 (line in Coconut source)

                return "null"  #161 (line in Coconut source)

        if not _coconut_match_check_1:  #162 (line in Coconut source)
            if _coconut_match_args_len == 1:  #162 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_args[0], bool):  #162 (line in Coconut source)
                    if not _coconut_match_kwargs:  #162 (line in Coconut source)
                        _coconut_match_check_1 = True  #162 (line in Coconut source)
            if _coconut_match_check_1:  #162 (line in Coconut source)

                return "a bool"  #162 (line in Coconut source)

        if not _coconut_match_check_1:  #163 (line in Coconut source)
            if _coconut_match_args_len == 1:  #163 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_args[0], int):  #163 (line in Coconut source)
                    if not _coconut_match_kwargs:  #163 (line in Coconut source)
                        _coconut_match_check_1 = True  #163 (line in Coconut source)
            if _coconut_match_check_1:  #163 (line in Coconut source)

                return "an integer"  #163 (line in Coconut source)

        if not _coconut_match_check_1:  #164 (line in Coconut source)
            if _coconut_match_args_len == 1:  #164 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_args[0], float):  #164 (line in Coconut source)
                    if not _coconut_match_kwargs:  #164 (line in Coconut source)
                        _coconut_match_check_1 = True  #164 (line in Coconut source)
            if _coconut_match_check_1:  #164 (line in Coconut source)

                return "a float"  #164 (line in Coconut source)

        if not _coconut_match_check_1:  #165 (line in Coconut source)
            if _coconut_match_args_len == 1:  #165 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_args[0], str):  #165 (line in Coconut source)
                    if not _coconut_match_kwargs:  #165 (line in Coconut source)
                        _coconut_match_check_1 = True  #165 (line in Coconut source)
            if _coconut_match_check_1:  #165 (line in Coconut source)

                return "a string"  #165 (line in Coconut source)

        if not _coconut_match_check_1:  #166 (line in Coconut source)
            if _coconut_match_args_len == 1:  #166 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_args[0], bytes):  #166 (line in Coconut source)
                    if not _coconut_match_kwargs:  #166 (line in Coconut source)
                        _coconut_match_check_1 = True  #166 (line in Coconut source)
            if _coconut_match_check_1:  #166 (line in Coconut source)

                return "bytes"  #166 (line in Coconut source)

        if not _coconut_match_check_1:  #167 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #167 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("xs" in _coconut_match_kwargs)):  #167 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("xs")  #167 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_25, list):  #167 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_25  #167 (line in Coconut source)
                    if not _coconut_match_kwargs:  #167 (line in Coconut source)
                        _coconut_match_check_1 = True  #167 (line in Coconut source)
            if _coconut_match_check_1:  #167 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #167 (line in Coconut source)

                return f"a list of length {len(xs)}"  #167 (line in Coconut source)

        if not _coconut_match_check_1:  #168 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #168 (line in Coconut source)
            if _coconut_match_args_len == 1:  #168 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_args[0], dict):  #168 (line in Coconut source)
                    if not _coconut_match_kwargs:  #168 (line in Coconut source)
                        _coconut_match_check_1 = True  #168 (line in Coconut source)
            if _coconut_match_check_1:  #168 (line in Coconut source)

                return "a map"  #168 (line in Coconut source)

        if not _coconut_match_check_1:  #169 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #169 (line in Coconut source)
            if _coconut_match_args_len == 1:  #169 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[0]  #169 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_26, TTagged if TYPE_CHECKING or _coconut_type(TTagged) is _coconut_type else _coconut_checkable(TTagged)):  #169 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_fields(_coconut_match_temp_26, TTagged, 'TTagged', 2)  # type: _coconut_matched_fields  #169 (line in Coconut source)
                    if _coconut_match_temp_27 is not None:  #169 (line in Coconut source)
                        _coconut_match_set_name_tag = _coconut_match_temp_27[0]  #169 (line in Coconut source)
                        if not _coconut_match_kwargs:  #169 (line in Coconut source)
                            _coconut_match_check_1 = True  #169 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_27 is None:  #169 (line in Coconut source)
                        _coconut_match_check_1 = None  #169 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_26, TTagged, 'TTagged', 2, ())  #169 (line in Coconut source)
            if _coconut_match_check_1:  #169 (line in Coconut source)
                tag = _coconut_match_set_name_tag  #169 (line in Coconut source)

                return f"something with the tag {tag}"  #169 (line in Coconut source)

        if not _coconut_match_check_1:  #170 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #170 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("term" in _coconut_match_kwargs)):  #170 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("term")  #170 (line in Coconut source)
                _coconut_match_set_name_term = _coconut_match_temp_28  #170 (line in Coconut source)
                if not _coconut_match_kwargs:  #170 (line in Coconut source)
                    _coconut_match_check_1 = True  #170 (line in Coconut source)
            if _coconut_match_check_1:  #170 (line in Coconut source)
                term = _coconut_match_set_name_term  #170 (line in Coconut source)

                return repr(term)  #170 (line in Coconut source)



        if not _coconut_match_check_1:  #159 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _kind', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #159 (line in Coconut source)




@_coconut_tco  #173 (line in Coconut source)
def _of_type(cls: T.Any, what: str, term: Term) -> T.Any:  #173 (line in Coconut source)
    if (isinstance)(term, cls):  #174 (line in Coconut source)
        return term  #174 (line in Coconut source)
    return _coconut_tail_call_of(_expected)(what, term)  #174 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_of_type)  #173 (line in Coconut source)


@_coconut_tco  #177 (line in Coconut source)
def _integer(term: Term) -> int:  #177 (line in Coconut source)
    if (_coconut.isinstance)(term, int) and not (_coconut.isinstance)(term, bool):  #178 (line in Coconut source)
        return term  #178 (line in Coconut source)
    return _coconut_tail_call_of(_expected)(  #178 (line in Coconut source)
        "an integer", term)  #179 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_integer)  #177 (line in Coconut source)


@_coconut_tco  #183 (line in Coconut source)
def _list(term: Term) -> T.List[Term]:  #183 (line in Coconut source)
    return _coconut_tail_call_of(_of_type)(list, "a list", term)  #183 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_list)  #183 (line in Coconut source)


@_coconut_tco  #186 (line in Coconut source)
def _list_of(n: int, term: Term) -> T.List[Term]:  #186 (line in Coconut source)
    if (_coconut.isinstance)(term, list) and len(term) == n:  #187 (line in Coconut source)
        return term  #187 (line in Coconut source)
    return _coconut_tail_call_of(_expected)(  #187 (line in Coconut source)
        f"a list of length {n}", term)  #188 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_list_of)  #186 (line in Coconut source)


def _arg(args: _coconut.typing.Sequence[T.Any], i: int) -> T.Any:  #192 (line in Coconut source)
    return args[i] if i < len(args) else T.Any  #192 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_arg)  #192 (line in Coconut source)


def _elements(args: _coconut.typing.Sequence[T.Any], term: Term) -> T.List[T.Any]:  #195 (line in Coconut source)
    return list(_coconut.map(_coconut_partial(decode, _arg(args, 0)), _list(term)))  #196 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_elements)  #195 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #199 (line in Coconut source)

@_coconut_tco  #204 (line in Coconut source)
def decode(tp: TypeForm[_coconut_typevar_A_0], term: Term) -> _coconut_typevar_A_0:  #199 (line in Coconut source)
    """
    decode :: Serialise a => Decoder s a
    -- the value of a type that a Term stands for, or a DeserialiseFailure.
    --  T.Any is the Term itself
    """  #204 (line in Coconut source)
    _coconut_where_origin_0, _coconut_where_args_0 = type_parts(tp)  #206 (line in Coconut source)


    return _coconut_tail_call_of(_decode)(_coconut_where_origin_0, _coconut_where_args_0, term)  #205 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(decode)  #199 (line in Coconut source)


def _is_class(origin: T.Any, classes: T.Any) -> bool:  #209 (line in Coconut source)
    return (_coconut.isinstance)(origin, type) and (issubclass)(origin, classes)  #210 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_class)  #209 (line in Coconut source)


if TYPE_CHECKING:  #213 (line in Coconut source)
    @_coconut_tco  #213 (line in Coconut source)
    def _decode(origin: T.Any, args: T.Tuple[T.Any, ...], term: Term) -> T.Any:  #213 (line in Coconut source)

        _coconut_case_origin_0 = origin  #215 (line in Coconut source)
        if (defines)(_coconut_case_origin_0, "__decode__"):  #219 (line in Coconut source)
            return method(_coconut_case_origin_0, "__decode__")(term, *args)  #220 (line in Coconut source)
        _coconut_case_origin_1 = _coconut_sentinel  #221 (line in Coconut source)
        if _coconut_case_origin_1 in (T.Any, object):  #221 (line in Coconut source)
            return term  #221 (line in Coconut source)
        _coconut_case_origin_2 = _coconut_sentinel  #222 (line in Coconut source)
        if _coconut_case_origin_2 in (None, type(None)):  #222 (line in Coconut source)
            return None if term is None else _expected("null", term)  #223 (line in Coconut source)
        _coconut_case_item_3 = origin  #224 (line in Coconut source)
        if _coconut.bool():  #224 (line in Coconut source)
            return _of_type(bool, "a bool", term)  #224 (line in Coconut source)
        _coconut_case_item_4 = origin  #225 (line in Coconut source)
        if _coconut.bool():  #225 (line in Coconut source)
            return _integer(term)  #225 (line in Coconut source)
        _coconut_case_origin_3 = _coconut_sentinel  #226 (line in Coconut source)
        if (_is_class)(_coconut_case_origin_3, FixedInt):  #226 (line in Coconut source)
            return _fits(_coconut_case_origin_3, _integer(term))  #226 (line in Coconut source)
        _coconut_case_origin_4 = _coconut_sentinel  #227 (line in Coconut source)
        if (_is_class)(_coconut_case_origin_4, Natural):  #227 (line in Coconut source)
            _coconut_where_n_0 = _integer(term)  #229 (line in Coconut source)
            return Natural(_coconut_where_n_0) if _coconut_where_n_0 >= 0 else _expected("a natural number", term)  #228 (line in Coconut source)

        _coconut_case_origin_5 = _coconut_sentinel  #230 (line in Coconut source)
        if (_is_class)(_coconut_case_origin_5, Fixed):  #230 (line in Coconut source)
            return _coconut_case_origin_5.MkFixed(_integer(term))  #230 (line in Coconut source)
        _coconut_case_item_5 = origin  #231 (line in Coconut source)
        if _coconut.bool():  #231 (line in Coconut source)
            return term if (_coconut.isinstance)(term, float) else float(_integer(term))  #233 (line in Coconut source)
        _coconut_case_item_6 = origin  #234 (line in Coconut source)
        if _coconut.bool():  #234 (line in Coconut source)
            return _of_type(str, "a string", term)  #234 (line in Coconut source)
        _coconut_case_item_7 = origin  #235 (line in Coconut source)
        if _coconut.bool():  #235 (line in Coconut source)
            return _of_type(bytes, "bytes", term)  #235 (line in Coconut source)
        _coconut_case_item_8 = origin  #236 (line in Coconut source)
        if _coconut.bool():  #236 (line in Coconut source)
            return _ratio(*map(_integer, _list_of(2, term)))  #236 (line in Coconut source)
        _coconut_case_item_9 = origin  #237 (line in Coconut source)
        if _coconut.bool():  #237 (line in Coconut source)
            return complex(*map(_coconut_partial(decode, float), _list_of(2, term)))  #237 (line in Coconut source)
        _coconut_case_item_10 = origin  #238 (line in Coconut source)
        if _coconut.bool():  #238 (line in Coconut source)
            return _read_time(term)  #238 (line in Coconut source)
        if _coconut.bool():  #239 (line in Coconut source)
            return _any_of(args, term)  #239 (line in Coconut source)
        _coconut_case_origin_6 = _coconut_sentinel  #240 (line in Coconut source)
        if _coconut_case_origin_6 in (Maybe, Just):  #244 (line in Coconut source)
            return _maybe(_arg(args, 0), _list(term))  #245 (line in Coconut source)
        _coconut_case_item_11 = origin  #246 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((args,)))  #246 (line in Coconut source)
        _coconut_case_item_12 = args  #246 (line in Coconut source)
        if _coconut.bool():  #246 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_12, _coconut.abc.Sequence)  #246 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_12) == 2  #246 (line in Coconut source)
            _coconut_case_item_13 = _coconut_case_item_12[1]  # pyright: ignore[reportGeneralTypeIssues]  #246 (line in Coconut source)
            tp = _coconut_case_item_12[0]  # pyright: ignore[reportGeneralTypeIssues]  #246 (line in Coconut source)
            return tuple(_elements((tp,), term))  #246 (line in Coconut source)
        _coconut_case_item_14 = origin  #247 (line in Coconut source)
        if _coconut.bool():  #248 (line in Coconut source)
            _coconut_case_args_0 = _coconut_sentinel  #247 (line in Coconut source)
            return (tuple(map(decode, _coconut_case_args_0, _list_of(len(_coconut_case_args_0), term)))  #248 (line in Coconut source)
                if  #249 (line in Coconut source)
                _coconut_case_args_0 else ()  #250 (line in Coconut source)
                if term is None  #251 (line in Coconut source)
                else _expected("null", term))  #252 (line in Coconut source)
        _coconut_case_item_15 = origin  #254 (line in Coconut source)
        if _coconut.bool():  #254 (line in Coconut source)
            _coconut_case_args_1 = _coconut_sentinel  #254 (line in Coconut source)
            return _non_empty(_elements(_coconut_case_args_1, term))  #254 (line in Coconut source)
        _coconut_case_item_16 = origin  #255 (line in Coconut source)
        if _coconut.bool():  #255 (line in Coconut source)
            _coconut_case_args_2 = _coconut_sentinel  #255 (line in Coconut source)
            return Seq(*_elements(_coconut_case_args_2, term))  #255 (line in Coconut source)
        _coconut_case_item_17 = origin  #256 (line in Coconut source)
        if _coconut.bool():  #256 (line in Coconut source)
            _coconut_case_args_3 = _coconut_sentinel  #256 (line in Coconut source)
            _coconut_where_root_0, _coconut_where_trees_0 = _list_of(2, term)  #261 (line in Coconut source)
            return Node(  #257 (line in Coconut source)
                decode(_arg(_coconut_case_args_3, 0), _coconut_where_root_0),  #258 (line in Coconut source)
                [_decode(Node, _coconut_case_args_3, tree) for tree in _list(_coconut_where_trees_0)])  #259 (line in Coconut source)

        _coconut_case_origin_7 = _coconut_case_args_4 = _coconut_sentinel  #262 (line in Coconut source)
        if (_is_class)(_coconut_case_origin_7, Wrapper):  #262 (line in Coconut source)
            return _coconut_case_origin_7(decode(next(iter(field_types(_coconut_case_origin_7, _coconut_case_args_4).values())), term))  #263 (line in Coconut source)
        _coconut_case_origin_8 = _coconut_case_args_5 = _coconut_sentinel  #264 (line in Coconut source)
        if (hasattr)(_coconut_case_origin_8, "_fields") or _dataclasses.is_dataclass(_coconut_case_origin_8) or _union_variants(_coconut_case_origin_8):  #268 (line in Coconut source)
            return _data(_coconut_case_origin_8, _coconut_case_args_5, _list(term))  #271 (line in Coconut source)
        _coconut_case_origin_9 = _coconut_case_args_6 = _coconut_sentinel  #272 (line in Coconut source)
        if (_is_class)(_coconut_case_origin_9, _abc.Mapping):  #272 (line in Coconut source)
            _coconut_where_items_0 = _of_type(dict, "a map", term).items()  #274 (line in Coconut source)
            return _coconut_frozendict({decode(_arg(_coconut_case_args_6, 0), k): decode(_arg(_coconut_case_args_6, 1), x) for k, x in _coconut_where_items_0})  #273 (line in Coconut source)

        _coconut_case_origin_10 = _coconut_case_args_7 = _coconut_sentinel  #275 (line in Coconut source)
        if (_is_class)(_coconut_case_origin_10, _abc.Set):  #279 (line in Coconut source)
            return frozenset(_elements(_coconut_case_args_7, term))  #280 (line in Coconut source)
        _coconut_case_origin_11 = _coconut_case_args_8 = _coconut_sentinel  #281 (line in Coconut source)
        if (_is_class)(_coconut_case_origin_11, (list, _abc.Sequence)) or _coconut_case_origin_11 is _abc.Iterable:  #285 (line in Coconut source)
            return _elements(_coconut_case_args_8, term)  #287 (line in Coconut source)
        _coconut_case_origin_12 = _coconut_sentinel  #288 (line in Coconut source)
        return noInstance("Serialise", _coconut_case_origin_12)  #288 (line in Coconut source)


else:  #213 (line in Coconut source)
    @_coconut_tco  #213 (line in Coconut source)
    @_coconut_match_params('0 origin, args, term', {"origin": 'T.Any', "args": 'T.Tuple[T.Any, ...]', "term": 'Term', "return": 'T.Any'})  #213 (line in Coconut source)
    def _decode(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #213 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #213 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #213 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #213 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #213 (line in Coconut source)
        if not _coconut_match_check_2:  #215 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #215 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("term" in _coconut_match_kwargs)):  #215 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #215 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #215 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("term")  #215 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_29  #215 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_30  #215 (line in Coconut source)
                _coconut_match_set_name_term = _coconut_match_temp_31  #215 (line in Coconut source)
                if not _coconut_match_kwargs:  #215 (line in Coconut source)
                    _coconut_match_check_2 = True  #215 (line in Coconut source)
            if _coconut_match_check_2:  #215 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #215 (line in Coconut source)
                args = _coconut_match_set_name_args  #215 (line in Coconut source)
                term = _coconut_match_set_name_term  #215 (line in Coconut source)
                if (defines)(origin, "__decode__"):  #219 (line in Coconut source)

                    return _coconut_tail_call_of(method(origin, "__decode__"))(term, *args)  #220 (line in Coconut source)
                else:  #219 (line in Coconut source)
                    _coconut_match_check_2 = False  #215 (line in Coconut source)

        if not _coconut_match_check_2:  #221 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #221 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("term" in _coconut_match_kwargs)):  #221 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #221 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("term")  #221 (line in Coconut source)
                _coconut_match_set_name_term = _coconut_match_temp_32  #221 (line in Coconut source)
                if not _coconut_match_kwargs:  #221 (line in Coconut source)
                    _coconut_match_check_2 = True  #221 (line in Coconut source)
            if _coconut_match_check_2:  #221 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #221 (line in Coconut source)
                term = _coconut_match_set_name_term  #221 (line in Coconut source)
                if origin in (T.Any, object):  #221 (line in Coconut source)

                    return term  #221 (line in Coconut source)
                else:  #221 (line in Coconut source)
                    _coconut_match_check_2 = False  #221 (line in Coconut source)

        if not _coconut_match_check_2:  #222 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #222 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("term" in _coconut_match_kwargs)):  #222 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #222 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("term")  #222 (line in Coconut source)
                _coconut_match_set_name_term = _coconut_match_temp_33  #222 (line in Coconut source)
                if not _coconut_match_kwargs:  #222 (line in Coconut source)
                    _coconut_match_check_2 = True  #222 (line in Coconut source)
            if _coconut_match_check_2:  #222 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #222 (line in Coconut source)
                term = _coconut_match_set_name_term  #222 (line in Coconut source)
                if origin in (None, type(None)):  #222 (line in Coconut source)

                    if term is None:  #223 (line in Coconut source)
                        return None  #223 (line in Coconut source)
                    return _coconut_tail_call_of(_expected)("null", term)  #223 (line in Coconut source)
                else:  #222 (line in Coconut source)
                    _coconut_match_check_2 = False  #222 (line in Coconut source)

        if not _coconut_match_check_2:  #224 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #224 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("term" in _coconut_match_kwargs)):  #224 (line in Coconut source)
                if _coconut_match_args[0] == bool:  #224 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("term")  #224 (line in Coconut source)
                    _coconut_match_set_name_term = _coconut_match_temp_34  #224 (line in Coconut source)
                    if not _coconut_match_kwargs:  #224 (line in Coconut source)
                        _coconut_match_check_2 = True  #224 (line in Coconut source)
            if _coconut_match_check_2:  #224 (line in Coconut source)
                term = _coconut_match_set_name_term  #224 (line in Coconut source)

                return _coconut_tail_call_of(_of_type)(bool, "a bool", term)  #224 (line in Coconut source)

        if not _coconut_match_check_2:  #225 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #225 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("term" in _coconut_match_kwargs)):  #225 (line in Coconut source)
                if _coconut_match_args[0] == int:  #225 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("term")  #225 (line in Coconut source)
                    _coconut_match_set_name_term = _coconut_match_temp_35  #225 (line in Coconut source)
                    if not _coconut_match_kwargs:  #225 (line in Coconut source)
                        _coconut_match_check_2 = True  #225 (line in Coconut source)
            if _coconut_match_check_2:  #225 (line in Coconut source)
                term = _coconut_match_set_name_term  #225 (line in Coconut source)

                return _coconut_tail_call_of(_integer)(term)  #225 (line in Coconut source)

        if not _coconut_match_check_2:  #226 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #226 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("term" in _coconut_match_kwargs)):  #226 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #226 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("term")  #226 (line in Coconut source)
                _coconut_match_set_name_term = _coconut_match_temp_36  #226 (line in Coconut source)
                if not _coconut_match_kwargs:  #226 (line in Coconut source)
                    _coconut_match_check_2 = True  #226 (line in Coconut source)
            if _coconut_match_check_2:  #226 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #226 (line in Coconut source)
                term = _coconut_match_set_name_term  #226 (line in Coconut source)
                if (_is_class)(origin, FixedInt):  #226 (line in Coconut source)

                    return _coconut_tail_call_of(_fits)(origin, _integer(term))  #226 (line in Coconut source)
                else:  #226 (line in Coconut source)
                    _coconut_match_check_2 = False  #226 (line in Coconut source)

        if not _coconut_match_check_2:  #227 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #227 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("term" in _coconut_match_kwargs)):  #227 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #227 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("term")  #227 (line in Coconut source)
                _coconut_match_set_name_term = _coconut_match_temp_37  #227 (line in Coconut source)
                if not _coconut_match_kwargs:  #227 (line in Coconut source)
                    _coconut_match_check_2 = True  #227 (line in Coconut source)
            if _coconut_match_check_2:  #227 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #227 (line in Coconut source)
                term = _coconut_match_set_name_term  #227 (line in Coconut source)
                if (_is_class)(origin, Natural):  #227 (line in Coconut source)

                    _coconut_where_n_0 = _integer(term)  #229 (line in Coconut source)
                    if _coconut_where_n_0 >= 0:  #228 (line in Coconut source)
                        return _coconut_tail_call_of(Natural)(_coconut_where_n_0)  #228 (line in Coconut source)
                    return _coconut_tail_call_of(_expected)("a natural number", term)  #228 (line in Coconut source)

                else:  #227 (line in Coconut source)
                    _coconut_match_check_2 = False  #227 (line in Coconut source)

        if not _coconut_match_check_2:  #230 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #230 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("term" in _coconut_match_kwargs)):  #230 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #230 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("term")  #230 (line in Coconut source)
                _coconut_match_set_name_term = _coconut_match_temp_38  #230 (line in Coconut source)
                if not _coconut_match_kwargs:  #230 (line in Coconut source)
                    _coconut_match_check_2 = True  #230 (line in Coconut source)
            if _coconut_match_check_2:  #230 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #230 (line in Coconut source)
                term = _coconut_match_set_name_term  #230 (line in Coconut source)
                if (_is_class)(origin, Fixed):  #230 (line in Coconut source)

                    return _coconut_tail_call_of(origin.MkFixed)(_integer(term))  #230 (line in Coconut source)
                else:  #230 (line in Coconut source)
                    _coconut_match_check_2 = False  #230 (line in Coconut source)

        if not _coconut_match_check_2:  #231 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #231 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("term" in _coconut_match_kwargs)):  #231 (line in Coconut source)
                if _coconut_match_args[0] == float:  #231 (line in Coconut source)
                    _coconut_match_temp_39 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("term")  #231 (line in Coconut source)
                    _coconut_match_set_name_term = _coconut_match_temp_39  #231 (line in Coconut source)
                    if not _coconut_match_kwargs:  #231 (line in Coconut source)
                        _coconut_match_check_2 = True  #231 (line in Coconut source)
            if _coconut_match_check_2:  #231 (line in Coconut source)
                term = _coconut_match_set_name_term  #231 (line in Coconut source)
                # (an int can be in a field that's a float)
                return term if (_coconut.isinstance)(term, float) else float(_integer(term))  #233 (line in Coconut source)

        if not _coconut_match_check_2:  #234 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #234 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("term" in _coconut_match_kwargs)):  #234 (line in Coconut source)
                if _coconut_match_args[0] == str:  #234 (line in Coconut source)
                    _coconut_match_temp_40 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("term")  #234 (line in Coconut source)
                    _coconut_match_set_name_term = _coconut_match_temp_40  #234 (line in Coconut source)
                    if not _coconut_match_kwargs:  #234 (line in Coconut source)
                        _coconut_match_check_2 = True  #234 (line in Coconut source)
            if _coconut_match_check_2:  #234 (line in Coconut source)
                term = _coconut_match_set_name_term  #234 (line in Coconut source)

                return _coconut_tail_call_of(_of_type)(str, "a string", term)  #234 (line in Coconut source)

        if not _coconut_match_check_2:  #235 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #235 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("term" in _coconut_match_kwargs)):  #235 (line in Coconut source)
                if _coconut_match_args[0] == bytes:  #235 (line in Coconut source)
                    _coconut_match_temp_41 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("term")  #235 (line in Coconut source)
                    _coconut_match_set_name_term = _coconut_match_temp_41  #235 (line in Coconut source)
                    if not _coconut_match_kwargs:  #235 (line in Coconut source)
                        _coconut_match_check_2 = True  #235 (line in Coconut source)
            if _coconut_match_check_2:  #235 (line in Coconut source)
                term = _coconut_match_set_name_term  #235 (line in Coconut source)

                return _coconut_tail_call_of(_of_type)(bytes, "bytes", term)  #235 (line in Coconut source)

        if not _coconut_match_check_2:  #236 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #236 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("term" in _coconut_match_kwargs)):  #236 (line in Coconut source)
                if _coconut_match_args[0] == _Fraction:  #236 (line in Coconut source)
                    _coconut_match_temp_42 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("term")  #236 (line in Coconut source)
                    _coconut_match_set_name_term = _coconut_match_temp_42  #236 (line in Coconut source)
                    if not _coconut_match_kwargs:  #236 (line in Coconut source)
                        _coconut_match_check_2 = True  #236 (line in Coconut source)
            if _coconut_match_check_2:  #236 (line in Coconut source)
                term = _coconut_match_set_name_term  #236 (line in Coconut source)

                return _coconut_tail_call_of(_ratio)(*map(_integer, _list_of(2, term)))  #236 (line in Coconut source)

        if not _coconut_match_check_2:  #237 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #237 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("term" in _coconut_match_kwargs)):  #237 (line in Coconut source)
                if _coconut_match_args[0] == complex:  #237 (line in Coconut source)
                    _coconut_match_temp_43 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("term")  #237 (line in Coconut source)
                    _coconut_match_set_name_term = _coconut_match_temp_43  #237 (line in Coconut source)
                    if not _coconut_match_kwargs:  #237 (line in Coconut source)
                        _coconut_match_check_2 = True  #237 (line in Coconut source)
            if _coconut_match_check_2:  #237 (line in Coconut source)
                term = _coconut_match_set_name_term  #237 (line in Coconut source)

                return _coconut_tail_call_of(complex)(*map(_coconut_partial(decode, float), _list_of(2, term)))  #237 (line in Coconut source)

        if not _coconut_match_check_2:  #238 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #238 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("term" in _coconut_match_kwargs)):  #238 (line in Coconut source)
                if _coconut_match_args[0] == UTCTime:  #238 (line in Coconut source)
                    _coconut_match_temp_44 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("term")  #238 (line in Coconut source)
                    _coconut_match_set_name_term = _coconut_match_temp_44  #238 (line in Coconut source)
                    if not _coconut_match_kwargs:  #238 (line in Coconut source)
                        _coconut_match_check_2 = True  #238 (line in Coconut source)
            if _coconut_match_check_2:  #238 (line in Coconut source)
                term = _coconut_match_set_name_term  #238 (line in Coconut source)

                return _coconut_tail_call_of(_read_time)(term)  #238 (line in Coconut source)

        if not _coconut_match_check_2:  #239 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #239 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("term" in _coconut_match_kwargs)):  #239 (line in Coconut source)
                if _coconut_match_args[0] == T.Union:  #239 (line in Coconut source)
                    _coconut_match_temp_45 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #239 (line in Coconut source)
                    _coconut_match_temp_46 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("term")  #239 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_45  #239 (line in Coconut source)
                    _coconut_match_set_name_term = _coconut_match_temp_46  #239 (line in Coconut source)
                    if not _coconut_match_kwargs:  #239 (line in Coconut source)
                        _coconut_match_check_2 = True  #239 (line in Coconut source)
            if _coconut_match_check_2:  #239 (line in Coconut source)
                args = _coconut_match_set_name_args  #239 (line in Coconut source)
                term = _coconut_match_set_name_term  #239 (line in Coconut source)

                return _coconut_tail_call_of(_any_of)(args, term)  #239 (line in Coconut source)

        if not _coconut_match_check_2:  #240 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #240 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("term" in _coconut_match_kwargs)):  #240 (line in Coconut source)
                _coconut_match_temp_47 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #240 (line in Coconut source)
                _coconut_match_temp_48 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #240 (line in Coconut source)
                _coconut_match_temp_49 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("term")  #240 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_47  #240 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_48  #240 (line in Coconut source)
                _coconut_match_set_name_term = _coconut_match_temp_49  #240 (line in Coconut source)
                if not _coconut_match_kwargs:  #240 (line in Coconut source)
                    _coconut_match_check_2 = True  #240 (line in Coconut source)
            if _coconut_match_check_2:  #240 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #240 (line in Coconut source)
                args = _coconut_match_set_name_args  #240 (line in Coconut source)
                term = _coconut_match_set_name_term  #240 (line in Coconut source)
                if origin in (Maybe, Just):  #244 (line in Coconut source)

                    return _coconut_tail_call_of(_maybe)(_arg(args, 0), _list(term))  #245 (line in Coconut source)
                else:  #244 (line in Coconut source)
                    _coconut_match_check_2 = False  #240 (line in Coconut source)

        if not _coconut_match_check_2:  #246 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #246 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("term" in _coconut_match_kwargs)):  #246 (line in Coconut source)
                if _coconut_match_args[0] == tuple:  #246 (line in Coconut source)
                    _coconut_match_temp_50 = _coconut_match_args[1]  #246 (line in Coconut source)
                    _coconut_match_temp_51 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("term")  #246 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_50, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_50, _coconut.list) or _coconut.isinstance(_coconut_match_temp_50, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_50, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_50) == 2):  #246 (line in Coconut source)
                        _coconut_match_set_name_tp = _coconut_match_temp_50[0]  #246 (line in Coconut source)
                        _coconut_match_set_name_term = _coconut_match_temp_51  #246 (line in Coconut source)
                        if _coconut_match_temp_50[1] == (...):  #246 (line in Coconut source)
                            if not _coconut_match_kwargs:  #246 (line in Coconut source)
                                _coconut_match_check_2 = True  #246 (line in Coconut source)
            if _coconut_match_check_2:  #246 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #246 (line in Coconut source)
                term = _coconut_match_set_name_term  #246 (line in Coconut source)
                if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_50, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_50, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_50, _coconut.str_like_types)):  #246 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(==tuple, (tp, ==(...)), term)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #246 (line in Coconut source)

                return tuple(_elements((tp,), term))  #246 (line in Coconut source)

        if not _coconut_match_check_2:  #247 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #247 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("term" in _coconut_match_kwargs)):  #247 (line in Coconut source)
                if _coconut_match_args[0] == tuple:  #247 (line in Coconut source)
                    _coconut_match_temp_52 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #247 (line in Coconut source)
                    _coconut_match_temp_53 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("term")  #247 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_52  #247 (line in Coconut source)
                    _coconut_match_set_name_term = _coconut_match_temp_53  #247 (line in Coconut source)
                    if not _coconut_match_kwargs:  #247 (line in Coconut source)
                        _coconut_match_check_2 = True  #247 (line in Coconut source)
            if _coconut_match_check_2:  #247 (line in Coconut source)
                args = _coconut_match_set_name_args  #247 (line in Coconut source)
                term = _coconut_match_set_name_term  #247 (line in Coconut source)

                if args:  #249 (line in Coconut source)
                    return tuple(map(decode, args, _list_of(len(args), term)))  #248 (line in Coconut source)
                if term is None:  #251 (line in Coconut source)
                    return ()  #251 (line in Coconut source)
                return _coconut_tail_call_of(_expected)("null", term)  #252 (line in Coconut source)

        if not _coconut_match_check_2:  #254 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #254 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("term" in _coconut_match_kwargs)):  #254 (line in Coconut source)
                if _coconut_match_args[0] == NonEmpty:  #254 (line in Coconut source)
                    _coconut_match_temp_54 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #254 (line in Coconut source)
                    _coconut_match_temp_55 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("term")  #254 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_54  #254 (line in Coconut source)
                    _coconut_match_set_name_term = _coconut_match_temp_55  #254 (line in Coconut source)
                    if not _coconut_match_kwargs:  #254 (line in Coconut source)
                        _coconut_match_check_2 = True  #254 (line in Coconut source)
            if _coconut_match_check_2:  #254 (line in Coconut source)
                args = _coconut_match_set_name_args  #254 (line in Coconut source)
                term = _coconut_match_set_name_term  #254 (line in Coconut source)

                return _coconut_tail_call_of(_non_empty)(_elements(args, term))  #254 (line in Coconut source)

        if not _coconut_match_check_2:  #255 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #255 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("term" in _coconut_match_kwargs)):  #255 (line in Coconut source)
                if _coconut_match_args[0] == Seq:  #255 (line in Coconut source)
                    _coconut_match_temp_56 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #255 (line in Coconut source)
                    _coconut_match_temp_57 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("term")  #255 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_56  #255 (line in Coconut source)
                    _coconut_match_set_name_term = _coconut_match_temp_57  #255 (line in Coconut source)
                    if not _coconut_match_kwargs:  #255 (line in Coconut source)
                        _coconut_match_check_2 = True  #255 (line in Coconut source)
            if _coconut_match_check_2:  #255 (line in Coconut source)
                args = _coconut_match_set_name_args  #255 (line in Coconut source)
                term = _coconut_match_set_name_term  #255 (line in Coconut source)

                return _coconut_tail_call_of(Seq)(*_elements(args, term))  #255 (line in Coconut source)

        if not _coconut_match_check_2:  #256 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #256 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("term" in _coconut_match_kwargs)):  #256 (line in Coconut source)
                if _coconut_match_args[0] == Node:  #256 (line in Coconut source)
                    _coconut_match_temp_58 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #256 (line in Coconut source)
                    _coconut_match_temp_59 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("term")  #256 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_58  #256 (line in Coconut source)
                    _coconut_match_set_name_term = _coconut_match_temp_59  #256 (line in Coconut source)
                    if not _coconut_match_kwargs:  #256 (line in Coconut source)
                        _coconut_match_check_2 = True  #256 (line in Coconut source)
            if _coconut_match_check_2:  #256 (line in Coconut source)
                args = _coconut_match_set_name_args  #256 (line in Coconut source)
                term = _coconut_match_set_name_term  #256 (line in Coconut source)

                _coconut_where_root_0, _coconut_where_trees_0 = _list_of(2, term)  #261 (line in Coconut source)
                return _coconut_tail_call_of(Node)(  #257 (line in Coconut source)
                    decode(_arg(args, 0), _coconut_where_root_0),  #258 (line in Coconut source)
                    [_decode(Node, args, tree) for tree in _list(_coconut_where_trees_0)])  #259 (line in Coconut source)


        if not _coconut_match_check_2:  #262 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #262 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("term" in _coconut_match_kwargs)):  #262 (line in Coconut source)
                _coconut_match_temp_60 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #262 (line in Coconut source)
                _coconut_match_temp_61 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #262 (line in Coconut source)
                _coconut_match_temp_62 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("term")  #262 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_60  #262 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_61  #262 (line in Coconut source)
                _coconut_match_set_name_term = _coconut_match_temp_62  #262 (line in Coconut source)
                if not _coconut_match_kwargs:  #262 (line in Coconut source)
                    _coconut_match_check_2 = True  #262 (line in Coconut source)
            if _coconut_match_check_2:  #262 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #262 (line in Coconut source)
                args = _coconut_match_set_name_args  #262 (line in Coconut source)
                term = _coconut_match_set_name_term  #262 (line in Coconut source)
                if (_is_class)(origin, Wrapper):  #262 (line in Coconut source)

                    return _coconut_tail_call_of(origin)(decode(next(iter(field_types(origin, args).values())), term))  #263 (line in Coconut source)
                else:  #262 (line in Coconut source)
                    _coconut_match_check_2 = False  #262 (line in Coconut source)

        if not _coconut_match_check_2:  #264 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #264 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("term" in _coconut_match_kwargs)):  #264 (line in Coconut source)
                _coconut_match_temp_63 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #264 (line in Coconut source)
                _coconut_match_temp_64 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #264 (line in Coconut source)
                _coconut_match_temp_65 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("term")  #264 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_63  #264 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_64  #264 (line in Coconut source)
                _coconut_match_set_name_term = _coconut_match_temp_65  #264 (line in Coconut source)
                if not _coconut_match_kwargs:  #264 (line in Coconut source)
                    _coconut_match_check_2 = True  #264 (line in Coconut source)
            if _coconut_match_check_2:  #264 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #264 (line in Coconut source)
                args = _coconut_match_set_name_args  #264 (line in Coconut source)
                term = _coconut_match_set_name_term  #264 (line in Coconut source)
                if (hasattr)(origin, "_fields") or _dataclasses.is_dataclass(origin) or _union_variants(origin):  #268 (line in Coconut source)

                    return _coconut_tail_call_of(_data)(origin, args, _list(term))  #271 (line in Coconut source)
                else:  #268 (line in Coconut source)
                    _coconut_match_check_2 = False  #264 (line in Coconut source)

        if not _coconut_match_check_2:  #272 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #272 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("term" in _coconut_match_kwargs)):  #272 (line in Coconut source)
                _coconut_match_temp_66 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #272 (line in Coconut source)
                _coconut_match_temp_67 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #272 (line in Coconut source)
                _coconut_match_temp_68 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("term")  #272 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_66  #272 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_67  #272 (line in Coconut source)
                _coconut_match_set_name_term = _coconut_match_temp_68  #272 (line in Coconut source)
                if not _coconut_match_kwargs:  #272 (line in Coconut source)
                    _coconut_match_check_2 = True  #272 (line in Coconut source)
            if _coconut_match_check_2:  #272 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #272 (line in Coconut source)
                args = _coconut_match_set_name_args  #272 (line in Coconut source)
                term = _coconut_match_set_name_term  #272 (line in Coconut source)
                if (_is_class)(origin, _abc.Mapping):  #272 (line in Coconut source)

                    _coconut_where_items_0 = _of_type(dict, "a map", term).items()  #274 (line in Coconut source)
                    return _coconut_frozendict({decode(_arg(args, 0), k): decode(_arg(args, 1), x) for k, x in _coconut_where_items_0})  #273 (line in Coconut source)

                else:  #272 (line in Coconut source)
                    _coconut_match_check_2 = False  #272 (line in Coconut source)

        if not _coconut_match_check_2:  #275 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #275 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("term" in _coconut_match_kwargs)):  #275 (line in Coconut source)
                _coconut_match_temp_69 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #275 (line in Coconut source)
                _coconut_match_temp_70 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #275 (line in Coconut source)
                _coconut_match_temp_71 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("term")  #275 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_69  #275 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_70  #275 (line in Coconut source)
                _coconut_match_set_name_term = _coconut_match_temp_71  #275 (line in Coconut source)
                if not _coconut_match_kwargs:  #275 (line in Coconut source)
                    _coconut_match_check_2 = True  #275 (line in Coconut source)
            if _coconut_match_check_2:  #275 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #275 (line in Coconut source)
                args = _coconut_match_set_name_args  #275 (line in Coconut source)
                term = _coconut_match_set_name_term  #275 (line in Coconut source)
                if (_is_class)(origin, _abc.Set):  #279 (line in Coconut source)

                    return frozenset(_elements(args, term))  #280 (line in Coconut source)
                else:  #279 (line in Coconut source)
                    _coconut_match_check_2 = False  #275 (line in Coconut source)

        if not _coconut_match_check_2:  #281 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #281 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("term" in _coconut_match_kwargs)):  #281 (line in Coconut source)
                _coconut_match_temp_72 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #281 (line in Coconut source)
                _coconut_match_temp_73 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #281 (line in Coconut source)
                _coconut_match_temp_74 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("term")  #281 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_72  #281 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_73  #281 (line in Coconut source)
                _coconut_match_set_name_term = _coconut_match_temp_74  #281 (line in Coconut source)
                if not _coconut_match_kwargs:  #281 (line in Coconut source)
                    _coconut_match_check_2 = True  #281 (line in Coconut source)
            if _coconut_match_check_2:  #281 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #281 (line in Coconut source)
                args = _coconut_match_set_name_args  #281 (line in Coconut source)
                term = _coconut_match_set_name_term  #281 (line in Coconut source)
                if (_is_class)(origin, (list, _abc.Sequence)) or origin is _abc.Iterable:  #285 (line in Coconut source)

                    return _coconut_tail_call_of(_elements)(args, term)  #287 (line in Coconut source)
                else:  #285 (line in Coconut source)
                    _coconut_match_check_2 = False  #281 (line in Coconut source)

        if not _coconut_match_check_2:  #288 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #288 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs):  #288 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #288 (line in Coconut source)
                if not _coconut_match_kwargs:  #288 (line in Coconut source)
                    _coconut_match_check_2 = True  #288 (line in Coconut source)
            if _coconut_match_check_2:  #288 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #288 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("Serialise", origin)  #288 (line in Coconut source)



        if _coconut_match_check_2 is False:  #213 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _decode', _coconut_match_args, _coconut_match_kwargs)  #213 (line in Coconut source)




@_coconut_tco  #291 (line in Coconut source)
def _fits(tp: T.Any, n: int) -> T.Any:  #291 (line in Coconut source)
    _coconut_where_x_0 = tp(n)  #293 (line in Coconut source)


    if _coconut_where_x_0 == n:  #292 (line in Coconut source)
        return _coconut_where_x_0  #292 (line in Coconut source)
    return _coconut_tail_call_of(_expected)(f"a number in the range of {tp.__name__}", n)  #292 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fits)  #291 (line in Coconut source)


@_coconut_tco  #296 (line in Coconut source)
def _ratio(n: int, d: int) -> _Fraction:  #296 (line in Coconut source)
    if d:  #297 (line in Coconut source)
        return _coconut_tail_call_of(_Fraction)(n, d)  #297 (line in Coconut source)
    return _coconut_tail_call_of(_expected)("a denominator that isn't zero", d)  #297 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_ratio)  #296 (line in Coconut source)


@_coconut_tco  #300 (line in Coconut source)
def _any_of(tps: _coconut.typing.Sequence[T.Any], term: Term) -> T.Any:  #300 (line in Coconut source)
    """What the first type that can makes of it."""  #301 (line in Coconut source)
    tried = [safe_call(decode, tp, term) for tp in tps]  #302 (line in Coconut source)
    worked = [result for result in tried if result]  #303 (line in Coconut source)
    if worked:  #304 (line in Coconut source)
        return worked[0].result  #304 (line in Coconut source)
    return _coconut_tail_call_of(_expected)(" or ".join(_coconut.map(str, tps)), term)  #304 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_any_of)  #300 (line in Coconut source)


@_coconut_tco  #307 (line in Coconut source)
def _maybe(tp: T.Any, terms: T.List[Term]) -> Maybe[T.Any]:  #307 (line in Coconut source)
    _coconut_case_match_to_0 = terms  #308 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #309 (line in Coconut source)
    if not TYPE_CHECKING:  #309 (line in Coconut source)
        _coconut_case_fact_0 = _coconut.len(_coconut_case_match_to_0) if (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0)) else -1  #309 (line in Coconut source)
    if TYPE_CHECKING or _coconut_case_fact_0 == 0:  #309 (line in Coconut source)
        if TYPE_CHECKING:  #309 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #309 (line in Coconut source)
            _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #309 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 0):  #309 (line in Coconut source)
            _coconut_case_match_check_0 = True  #309 (line in Coconut source)
        if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #309 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case []\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #309 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #309 (line in Coconut source)
        return nothing  #310 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #311 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 1:  #311 (line in Coconut source)
            if TYPE_CHECKING:  #311 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #311 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #311 (line in Coconut source)
                _coconut_match_set_name_term = _coconut.unmatched  #311 (line in Coconut source)
                term = _coconut.unmatched  #311 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 1):  #311 (line in Coconut source)
                _coconut_match_set_name_term = _coconut_case_match_to_0[0]  #311 (line in Coconut source)
                _coconut_case_match_check_0 = True  #311 (line in Coconut source)
            if _coconut_case_match_check_0:  #311 (line in Coconut source)
                term = _coconut_match_set_name_term  #311 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #311 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case [term]\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #311 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #311 (line in Coconut source)
            return _coconut_tail_call_of(Just)(decode(tp, term))  #312 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #313 (line in Coconut source)
        _expected("a list of length 0 or 1", terms)  #314 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_maybe)  #307 (line in Coconut source)


@_coconut_tco  #317 (line in Coconut source)
def _non_empty(xs: T.List[T.Any]) -> NonEmpty[T.Any]:  #317 (line in Coconut source)
    if xs:  #318 (line in Coconut source)
        return _coconut_tail_call_of(NonEmpty)(xs[0], xs[1:])  #318 (line in Coconut source)
    return _coconut_tail_call_of(_expected)("a list that isn't empty", xs)  #318 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_non_empty)  #317 (line in Coconut source)


@_coconut_tco  #321 (line in Coconut source)
def _data(origin: T.Any, args: _coconut.typing.Sequence[T.Any], terms: T.List[Term]) -> T.Any:  #321 (line in Coconut source)
    """A constructor's number, and then its fields."""  #322 (line in Coconut source)
    cons = _constructors(origin)  #323 (line in Coconut source)
    which = _integer(terms[0]) if terms else _expected("a constructor", terms)  #324 (line in Coconut source)
    if not 0 <= which < len(cons):  #325 (line in Coconut source)
        _expected(f"one of the {len(cons)} constructors of {origin.__name__}", which)  #326 (line in Coconut source)
    con = cons[which]  #327 (line in Coconut source)
    tps = field_types(con, tuple(args), origin).values()  #328 (line in Coconut source)
    return _coconut_tail_call_of(con)(*map(decode, tps, _list_of(len(tps) + 1, terms)[1:]))  #329 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_data)  #321 (line in Coconut source)


if TYPE_CHECKING:  #332 (line in Coconut source)
    @_coconut_tco  #332 (line in Coconut source)
    def _read_time(term: Term) -> UTCTime:  #332 (line in Coconut source)
        """A time as _time writes it, or one of CBOR's own two kinds of them."""  #332 (line in Coconut source)

        _coconut_case_fields_3 = _coconut_match_fields(None, TTagged, 'TTagged', 2)  # type: _coconut_matched_fields  #335 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, TTagged, 'TTagged', 2)  # type: _coconut_matched_fields  #341 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, TTagged, 'TTagged', 2)  # type: _coconut_matched_fields  #343 (line in Coconut source)
        if _coconut.isinstance(term, TTagged) and _coconut.bool():  #335 (line in Coconut source)
            _coconut_case_item_18 = _coconut.data_fields_tuple(_coconut.fields_of(TTagged)(term))[0]  #335 (line in Coconut source)
            assert _coconut_case_item_18 == 0  #335 (line in Coconut source)
            _coconut_case_item_19 = _coconut.data_fields_tuple(_coconut.fields_of(TTagged)(term))[1]  #335 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_19, str)  #335 (line in Coconut source)
            text = _coconut_case_item_19  #335 (line in Coconut source)
            _coconut_case_match_to_1 = (asTypeOf)(iso8601ParseM(UTCTime, text), nothing)  #336 (line in Coconut source)
            _coconut_case_match_check_1 = False  # type: _coconut.bool  #337 (line in Coconut source)
            if TYPE_CHECKING:  #337 (line in Coconut source)
                _coconut_match_set_name_t = _coconut.unmatched  #337 (line in Coconut source)
                t = _coconut.unmatched  #337 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #337 (line in Coconut source)
                _coconut_match_temp_75 = _coconut_match_fields(_coconut_case_match_to_1, Just, 'Just', 1)  # type: _coconut_matched_fields  #337 (line in Coconut source)
                if _coconut_match_temp_75 is not None:  #337 (line in Coconut source)
                    _coconut_match_set_name_t = _coconut_match_temp_75[0]  #337 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #337 (line in Coconut source)
            if _coconut_case_match_check_1:  #337 (line in Coconut source)
                t = _coconut_match_set_name_t  #337 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #337 (line in Coconut source)
                return t  #338 (line in Coconut source)
            if _coconut_case_match_check_1 is False:  #339 (line in Coconut source)
                _expected("a date from RFC 3339", text)  #340 (line in Coconut source)

            return None  #335 (line in Coconut source)
        if _coconut.isinstance(term, TTagged) and _coconut.bool():  #341 (line in Coconut source)
            n = _coconut_sentinel  #341 (line in Coconut source)
            _coconut_case_item_20 = _coconut.data_fields_tuple(_coconut.fields_of(TTagged)(term))[0]  #341 (line in Coconut source)
            assert _coconut_case_item_20 == 1  #341 (line in Coconut source)
            _coconut_case_item_21 = _coconut.data_fields_tuple(_coconut.fields_of(TTagged)(term))[1]  #341 (line in Coconut source)
            return posixSecondsToUTCTime(secondsToNominalDiffTime(_Fraction(n)))  #342 (line in Coconut source)
        if _coconut.isinstance(term, TTagged) and _coconut.bool():  #344 (line in Coconut source)
            seconds = picoseconds = _coconut_sentinel  #343 (line in Coconut source)
            _coconut_case_item_22 = _coconut.data_fields_tuple(_coconut.fields_of(TTagged)(term))[0]  #344 (line in Coconut source)
            assert _coconut_case_item_22 == 1000  #344 (line in Coconut source)
            _coconut_case_item_23 = _coconut.data_fields_tuple(_coconut.fields_of(TTagged)(term))[1]  #344 (line in Coconut source)
            return posixSecondsToUTCTime(secondsToNominalDiffTime(  #346 (line in Coconut source)
                seconds + _Fraction(picoseconds, 10**12)))  #347 (line in Coconut source)
        return _expected("a time", term)  #349 (line in Coconut source)


else:  #332 (line in Coconut source)
    @_coconut_tco  #332 (line in Coconut source)
    @_coconut_match_params('0 term', {"term": 'Term', "return": 'UTCTime'})  #332 (line in Coconut source)
    def _read_time(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #332 (line in Coconut source)
        """A time as _time writes it, or one of CBOR's own two kinds of them."""  #332 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #332 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #332 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #332 (line in Coconut source)
        if not TYPE_CHECKING:  #332 (line in Coconut source)
            _coconut_match_temp_76 = _coconut_sentinel  #332 (line in Coconut source)
        if not _coconut_match_check_3:  #335 (line in Coconut source)
            if _coconut_match_args_len == 1:  #335 (line in Coconut source)
                _coconut_match_temp_77 = _coconut_match_args[0]  #335 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_77, TTagged if TYPE_CHECKING or _coconut_type(TTagged) is _coconut_type else _coconut_checkable(TTagged)):  #335 (line in Coconut source)
                    _coconut_match_temp_76 = _coconut_match_fields(_coconut_match_temp_77, TTagged, 'TTagged', 2)  # type: _coconut_matched_fields  #335 (line in Coconut source)
                    if (_coconut_match_temp_76 is not None) and (_coconut_match_temp_76[0] == 0) and ((_coconut.isinstance)(_coconut_match_temp_76[1], str)):  #335 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_76[1]  #335 (line in Coconut source)
                        if not _coconut_match_kwargs:  #335 (line in Coconut source)
                            _coconut_match_check_3 = True  #335 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_76 is None:  #335 (line in Coconut source)
                        _coconut_match_check_3 = None  #335 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_77, TTagged, 'TTagged', 2, ())  #335 (line in Coconut source)
            if _coconut_match_check_3:  #335 (line in Coconut source)
                text = _coconut_match_set_name_text  #335 (line in Coconut source)

                _coconut_case_match_to_1 = (asTypeOf)(iso8601ParseM(UTCTime, text), nothing)  #336 (line in Coconut source)
                _coconut_case_match_check_1 = False  # type: _coconut.bool  #337 (line in Coconut source)
                if TYPE_CHECKING:  #337 (line in Coconut source)
                    _coconut_match_set_name_t = _coconut.unmatched  #337 (line in Coconut source)
                    t = _coconut.unmatched  #337 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_1, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #337 (line in Coconut source)
                    _coconut_match_temp_75 = _coconut_match_fields(_coconut_case_match_to_1, Just, 'Just', 1)  # type: _coconut_matched_fields  #337 (line in Coconut source)
                    if _coconut_match_temp_75 is not None:  #337 (line in Coconut source)
                        _coconut_match_set_name_t = _coconut_match_temp_75[0]  #337 (line in Coconut source)
                        _coconut_case_match_check_1 = True  #337 (line in Coconut source)
                if _coconut_case_match_check_1:  #337 (line in Coconut source)
                    t = _coconut_match_set_name_t  #337 (line in Coconut source)
                if _coconut_case_match_check_1 is True:  #337 (line in Coconut source)
                    return t  #338 (line in Coconut source)
                if _coconut_case_match_check_1 is False:  #339 (line in Coconut source)
                    _expected("a date from RFC 3339", text)  #340 (line in Coconut source)

        if not _coconut_match_check_3:  #341 (line in Coconut source)
            if _coconut_match_args_len == 1:  #341 (line in Coconut source)
                _coconut_match_temp_78 = _coconut_match_args[0]  #341 (line in Coconut source)
                if (not TYPE_CHECKING and _coconut_match_temp_76 is _coconut_match_temp_78 or _coconut.isinstance(_coconut_match_temp_78, TTagged if TYPE_CHECKING or _coconut_type(TTagged) is _coconut_type else _coconut_checkable(TTagged))):  #341 (line in Coconut source)
                    _coconut_match_temp_79 = _coconut_match_fields(_coconut_match_temp_78, TTagged, 'TTagged', 2) if TYPE_CHECKING or _coconut_match_temp_76 is not _coconut_match_temp_78 else _coconut_match_temp_78  # type: _coconut_matched_fields  #341 (line in Coconut source)
                    if (_coconut_match_temp_79 is not None) and (_coconut_match_temp_79[0] == 1) and ((_coconut.isinstance)(_coconut_match_temp_79[1], (int, float))):  #341 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_79[1]  #341 (line in Coconut source)
                        if not _coconut_match_kwargs:  #341 (line in Coconut source)
                            _coconut_match_check_3 = True  #341 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_79 is None:  #341 (line in Coconut source)
                        _coconut_match_check_3 = None  #341 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_78, TTagged, 'TTagged', 2, ())  #341 (line in Coconut source)
            if _coconut_match_check_3:  #341 (line in Coconut source)
                n = _coconut_match_set_name_n  #341 (line in Coconut source)

                return _coconut_tail_call_of(posixSecondsToUTCTime)(secondsToNominalDiffTime(_Fraction(n)))  #342 (line in Coconut source)

        if not _coconut_match_check_3:  #343 (line in Coconut source)
            if _coconut_match_args_len == 1:  #343 (line in Coconut source)
                _coconut_match_temp_80 = _coconut_match_args[0]  #343 (line in Coconut source)
                if (not TYPE_CHECKING and _coconut_match_temp_76 is _coconut_match_temp_80 or  #343 (line in Coconut source)
                    _coconut.isinstance(_coconut_match_temp_80, TTagged if TYPE_CHECKING or  #344 (line in Coconut source)
                    _coconut_type(  #343 (line in Coconut source)
                    TTagged) is _coconut_type else _coconut_checkable(TTagged))):  #344 (line in Coconut source)
                    _coconut_match_temp_81 = _coconut_match_fields(_coconut_match_temp_80, TTagged, 'TTagged', 2) if TYPE_CHECKING or _coconut_match_temp_76 is not _coconut_match_temp_80 else _coconut_match_temp_80  # type: _coconut_matched_fields  #343 (line in Coconut source)
                    if (_coconut_match_temp_81 is not None) and (_coconut_match_temp_81[0] == 1000):  #343 (line in Coconut source)
                        _coconut_match_temp_82 = _coconut_match_temp_81[1]  #343 (line in Coconut source)
                        if (_coconut.isinstance(_coconut_match_temp_82, _coconut.dict) or _coconut.isinstance(_coconut_match_temp_82, _coconut.abc.Mapping)):  #343 (line in Coconut source)
                            _coconut_match_temp_83 = _coconut_match_temp_82.get(1, _coconut.missing_item)  #343 (line in Coconut source)
                            _coconut_match_temp_84 = _coconut_match_temp_82.get(-12, _coconut.missing_item)  #343 (line in Coconut source)
                            if (_coconut_match_temp_83 is not _coconut.missing_item) and ((_coconut.isinstance)(  #343 (line in Coconut source)
                                _coconut_match_temp_83, int)) and (_coconut_match_temp_84 is not _coconut.missing_item):  #344 (line in Coconut source)
                                _coconut_match_set_name_seconds = _coconut_match_temp_83  #343 (line in Coconut source)
                                if (_coconut.isinstance)(_coconut_match_temp_84, int):  #343 (line in Coconut source)
                                    _coconut_match_set_name_picoseconds = _coconut_match_temp_84  #343 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #343 (line in Coconut source)
                                        _coconut_match_check_3 = True  #343 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_81 is None:  #343 (line in Coconut source)
                        _coconut_match_check_3 = None  #343 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_80, TTagged, 'TTagged', 2, ())  #343 (line in Coconut source)
            if _coconut_match_check_3:  #343 (line in Coconut source)
                seconds = _coconut_match_set_name_seconds  #343 (line in Coconut source)
                picoseconds = _coconut_match_set_name_picoseconds  #343 (line in Coconut source)

                return _coconut_tail_call_of(posixSecondsToUTCTime)(secondsToNominalDiffTime(  #346 (line in Coconut source)
                    seconds + _Fraction(picoseconds, 10**12)))  #347 (line in Coconut source)

        if not _coconut_match_check_3:  #349 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("term" in _coconut_match_kwargs)):  #349 (line in Coconut source)
                _coconut_match_temp_85 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("term")  #349 (line in Coconut source)
                _coconut_match_set_name_term = _coconut_match_temp_85  #349 (line in Coconut source)
                if not _coconut_match_kwargs:  #349 (line in Coconut source)
                    _coconut_match_check_3 = True  #349 (line in Coconut source)
            if _coconut_match_check_3:  #349 (line in Coconut source)
                term = _coconut_match_set_name_term  #349 (line in Coconut source)

                return _coconut_tail_call_of(_expected)("a time", term)  #349 (line in Coconut source)



        if not _coconut_match_check_3:  #332 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _read_time', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_3 is None and _coconut_match_left_out_2)  #332 (line in Coconut source)




__all__ = ["Serialise", "DeserialiseFailure", "encode", "decode"]  #352 (line in Coconut source)
