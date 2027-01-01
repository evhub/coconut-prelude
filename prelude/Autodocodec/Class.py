#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x341a0ea7

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../prelude-source/Autodocodec/Class.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Autodocodec.Class: which codec a type has.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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



import collections.abc as _abc  #5 (line in Coconut source)
if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

from prelude.base.foldable import toList  #8 (line in Coconut source)
from prelude.base.instances import defines  #9 (line in Coconut source)
from prelude.base.instances import method  #9 (line in Coconut source)
from prelude.base.types import Either  #10 (line in Coconut source)
from prelude.base.types import Just  #10 (line in Coconut source)
from prelude.base.types import Maybe  #10 (line in Coconut source)
from prelude.base.types import nothing  #10 (line in Coconut source)
from prelude.base.types import Ordering  #10 (line in Coconut source)
from prelude.Autodocodec.Codec import bimapCodec  #11 (line in Coconut source)
from prelude.Autodocodec.Codec import boolCodec  #11 (line in Coconut source)
from prelude.Autodocodec.Codec import boundedIntegralCodec  #11 (line in Coconut source)
from prelude.Autodocodec.Codec import Codec  #11 (line in Coconut source)
from prelude.Autodocodec.Codec import CodecOf  #11 (line in Coconut source)
from prelude.Autodocodec.Codec import dimapCodec  #11 (line in Coconut source)
from prelude.Autodocodec.Codec import disjointEitherCodec  #11 (line in Coconut source)
from prelude.Autodocodec.Codec import floatCodec  #11 (line in Coconut source)
from prelude.Autodocodec.Codec import integerCodec  #11 (line in Coconut source)
from prelude.Autodocodec.Codec import JSONCodec  #11 (line in Coconut source)
from prelude.Autodocodec.Codec import JSONObjectCodec  #11 (line in Coconut source)
from prelude.Autodocodec.Codec import listCodec  #11 (line in Coconut source)
from prelude.Autodocodec.Codec import mapCodec  #11 (line in Coconut source)
from prelude.Autodocodec.Codec import matchChoicesCodec  #11 (line in Coconut source)
from prelude.Autodocodec.Codec import maybeCodec  #11 (line in Coconut source)
from prelude.Autodocodec.Codec import naturalCodec  #11 (line in Coconut source)
from prelude.Autodocodec.Codec import nonEmptyCodec  #11 (line in Coconut source)
from prelude.Autodocodec.Codec import nullCodec  #11 (line in Coconut source)
from prelude.Autodocodec.Codec import ObjectOfCodec  #11 (line in Coconut source)
from prelude.Autodocodec.Codec import optionalCodec  #11 (line in Coconut source)
from prelude.Autodocodec.Codec import optionalFieldOrNullWith  #11 (line in Coconut source)
from prelude.Autodocodec.Codec import optionalFieldOrNullWithDefaultWith  #11 (line in Coconut source)
from prelude.Autodocodec.Codec import optionalFieldOrNullWithOmittedDefaultWith  #11 (line in Coconut source)
from prelude.Autodocodec.Codec import optionalFieldWith  #11 (line in Coconut source)
from prelude.Autodocodec.Codec import optionalFieldWithDefaultWith  #11 (line in Coconut source)
from prelude.Autodocodec.Codec import optionalFieldWithOmittedDefaultWith  #11 (line in Coconut source)
from prelude.Autodocodec.Codec import requiredFieldWith  #11 (line in Coconut source)
from prelude.Autodocodec.Codec import rmapCodec  #11 (line in Coconut source)
from prelude.Autodocodec.Codec import scientificCodec  #11 (line in Coconut source)
from prelude.Autodocodec.Codec import shownBoundedEnumCodec  #11 (line in Coconut source)
from prelude.Autodocodec.Codec import textCodec  #11 (line in Coconut source)
from prelude.Autodocodec.Codec import unsafeCodecViaAesonString  #11 (line in Coconut source)
from prelude.Autodocodec.Codec import valueCodec  #11 (line in Coconut source)
from prelude.Autodocodec.Codec import vectorCodec  #11 (line in Coconut source)
from prelude.Data.Aeson import Number  #47 (line in Coconut source)
from prelude.Data.Aeson import parseJSON  #47 (line in Coconut source)
from prelude.Data.Aeson import toJSON  #47 (line in Coconut source)
from prelude.Data.Aeson import Value  #47 (line in Coconut source)
from prelude.Data.DList import DList  #48 (line in Coconut source)
from prelude.Data.DList import fromList as dlist_from_list  #48 (line in Coconut source)
from prelude.Data.Int import FixedInt  #49 (line in Coconut source)
from prelude.Data.List.NonEmpty import NonEmpty  #50 (line in Coconut source)
from prelude.Data.Scientific import Scientific  #51 (line in Coconut source)
from prelude.Data.Sequence import fromList as seq_from_list  #52 (line in Coconut source)
from prelude.Data.Sequence import Seq  #52 (line in Coconut source)
from prelude.Data.Time import Day  #53 (line in Coconut source)
from prelude.Data.Time import DiffTime  #53 (line in Coconut source)
from prelude.Data.Time import LocalTime  #53 (line in Coconut source)
from prelude.Data.Time import NominalDiffTime  #53 (line in Coconut source)
from prelude.Data.Time import TimeOfDay  #53 (line in Coconut source)
from prelude.Data.Time import UTCTime  #53 (line in Coconut source)
from prelude.Data.Time import ZonedTime  #53 (line in Coconut source)
from prelude.Numeric.Natural import Natural  #62 (line in Coconut source)
from prelude.typevars import TypeForm  #63 (line in Coconut source)
from prelude.util import type_parts  #64 (line in Coconut source)

if TYPE_CHECKING:  #66 (line in Coconut source)
    _AnyCodec = _coconut.TypeAliasType("_AnyCodec", 'Codec[T.Any, T.Any]')  # type: _coconut.typing.TypeAlias  #66 (line in Coconut source)
else:  #66 (line in Coconut source)
    _AnyCodec = _coconut_type_alias('_AnyCodec', 'Codec[T.Any, T.Any]', _coconut.globals())  #66 (line in Coconut source)



_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #69 (line in Coconut source)

@_coconut_tco  #74 (line in Coconut source)
def codec(tp: TypeForm[_coconut_typevar_A_0]) -> JSONCodec[_coconut_typevar_A_0]:  #69 (line in Coconut source)
    """
    codec :: HasCodec value => JSONCodec value
    -- a type defines its own as a static __codec__ (which is given the type's
    --  arguments, if it has any)
    """  #74 (line in Coconut source)
    _coconut_where_origin_0, _coconut_where_args_0 = type_parts(tp)  #76 (line in Coconut source)


    return _coconut_tail_call_of(_codec)(_coconut_where_origin_0, _coconut_where_args_0, tp)  #75 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(codec)  #69 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #79 (line in Coconut source)

@_coconut_tco  #84 (line in Coconut source)
def objectCodec(tp: TypeForm[_coconut_typevar_A_1]) -> JSONObjectCodec[_coconut_typevar_A_1]:  #79 (line in Coconut source)
    """
    objectCodec :: HasObjectCodec object => JSONObjectCodec object
    -- a type defines its own as a static __objectCodec__, which makes its
    --  fields easy to put into another object
    """  #84 (line in Coconut source)
    if (defines)(type_parts(tp)[0], "__objectCodec__"):  #87 (line in Coconut source)
        return _coconut_tail_call_of(CodecOf)(tp, _coconut_partial(_own, "__objectCodec__"))  #86 (line in Coconut source)
    return _coconut_tail_call_of(_has_none)("HasObjectCodec", "__objectCodec__", tp)  #88 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(objectCodec)  #79 (line in Coconut source)


@memoize(1024)  #92 (line in Coconut source)
@_coconut_tco  #93 (line in Coconut source)
@_coconut_lazy_annotated  #93 (line in Coconut source)
def _own(name: str, tp: T.Any) -> _AnyCodec:  #93 (line in Coconut source)
    _coconut_where_origin_1, _coconut_where_args_1 = type_parts(tp)  #94 (line in Coconut source)


    return _coconut_tail_call_of(method(_coconut_where_origin_1, name))(*_coconut_where_args_1)  #93 (line in Coconut source)


def _has_none(cls: str, name: str, tp: T.Any) -> T.NoReturn:  #97 (line in Coconut source)
    raise TypeError(  #98 (line in Coconut source)
        f'no {cls} instance for {getattr(tp, "__name__", None) or repr(tp)} (which a static {name} would be)')  #99 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_has_none)  #97 (line in Coconut source)


_AS_TEXT = (Day, LocalTime, UTCTime, TimeOfDay, ZonedTime)  #103 (line in Coconut source)


if TYPE_CHECKING:  #106 (line in Coconut source)
    @_coconut_tco  #106 (line in Coconut source)
    def _codec(origin: T.Any, args: T.Tuple[T.Any, ...], tp: T.Any) -> _AnyCodec:  #106 (line in Coconut source)

        _coconut_case_origin_0 = origin  #108 (line in Coconut source)
        _coconut_case_tp_0 = tp  #108 (line in Coconut source)
        if (defines)(_coconut_case_origin_0, "__codec__"):  #108 (line in Coconut source)
            return CodecOf(_coconut_case_tp_0, _coconut_partial(_own, "__codec__"))  #108 (line in Coconut source)
        _coconut_case_item_0 = origin  #109 (line in Coconut source)
        if _coconut.bool():  #109 (line in Coconut source)
            return boolCodec  #109 (line in Coconut source)
        _coconut_case_item_1 = origin  #110 (line in Coconut source)
        if _coconut.bool():  #110 (line in Coconut source)
            return integerCodec  #110 (line in Coconut source)
        _coconut_case_item_2 = origin  #111 (line in Coconut source)
        if _coconut.bool():  #111 (line in Coconut source)
            return textCodec  #111 (line in Coconut source)
        _coconut_case_item_3 = origin  #112 (line in Coconut source)
        if _coconut.bool():  #112 (line in Coconut source)
            return floatCodec  #112 (line in Coconut source)
        _coconut_case_item_4 = origin  #113 (line in Coconut source)
        if _coconut.bool():  #113 (line in Coconut source)
            return scientificCodec  #113 (line in Coconut source)
        _coconut_case_item_5 = origin  #114 (line in Coconut source)
        if _coconut.bool():  #114 (line in Coconut source)
            return valueCodec  #114 (line in Coconut source)
        _coconut_case_origin_1 = _coconut_sentinel  #115 (line in Coconut source)
        if _coconut_case_origin_1 is T.Any or _coconut_case_origin_1 is object:  #115 (line in Coconut source)
            return bimapCodec(  #115 (line in Coconut source)
                _coconut_partial(parseJSON, T.Any), toJSON, valueCodec)  #116 (line in Coconut source)
        _coconut_case_origin_2 = _coconut_sentinel  #118 (line in Coconut source)
        if _coconut_case_origin_2 is None or _coconut_case_origin_2 is type(None):  #118 (line in Coconut source)
            return dimapCodec(  #118 (line in Coconut source)
                const(None), const(()), nullCodec)  #119 (line in Coconut source)
        if _coconut.bool():  #121 (line in Coconut source)
            return _of_union(  #121 (line in Coconut source)
                [arg for arg in args if arg is not type(None)], type(None) in args)  #122 (line in Coconut source)
        _coconut_case_item_6 = origin  #124 (line in Coconut source)
        if _coconut.bool():  #124 (line in Coconut source)
            return maybeCodec(_argument(args))  #124 (line in Coconut source)
        _coconut_case_item_7 = origin  #125 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((args,)))  #125 (line in Coconut source)
        _coconut_case_item_8 = args  #125 (line in Coconut source)
        if _coconut.bool():  #125 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_8, _coconut.abc.Sequence)  #125 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_8) == 2  #125 (line in Coconut source)
            left = _coconut_case_item_8[0]  # pyright: ignore[reportGeneralTypeIssues]  #125 (line in Coconut source)
            right = _coconut_case_item_8[1]  # pyright: ignore[reportGeneralTypeIssues]  #125 (line in Coconut source)
            return disjointEitherCodec(  #125 (line in Coconut source)
                ObjectOfCodec(None, requiredField("Left", left)),  #126 (line in Coconut source)
                ObjectOfCodec(None, requiredField("Right", right)))  #127 (line in Coconut source)
        _coconut_case_item_9 = origin  #129 (line in Coconut source)
        if _coconut.bool():  #129 (line in Coconut source)
            return shownBoundedEnumCodec(Ordering)  #129 (line in Coconut source)
        _coconut_case_item_10 = origin  #130 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((args,)))  #130 (line in Coconut source)
        _coconut_case_item_11 = args  #130 (line in Coconut source)
        if _coconut.bool():  #130 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_11, _coconut.abc.Sequence)  #130 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_11) == 2  #130 (line in Coconut source)
            _coconut_case_item_12 = _coconut_case_item_11[1]  # pyright: ignore[reportGeneralTypeIssues]  #130 (line in Coconut source)
            elem = _coconut_case_item_11[0]  # pyright: ignore[reportGeneralTypeIssues]  #130 (line in Coconut source)
            return vectorCodec(codec(elem))  #130 (line in Coconut source)
        _coconut_case_item_13 = origin  #131 (line in Coconut source)
        _coconut_case_item_14 = args  #131 (line in Coconut source)
        _coconut_case_item_15 = tp  #131 (line in Coconut source)
        if _coconut.bool():  #131 (line in Coconut source)
            return vectorCodec(codec(T.Any))  #131 (line in Coconut source)
        _coconut_case_origin_3 = _coconut_case_args_0 = _coconut_sentinel  #132 (line in Coconut source)
        if _coconut_case_origin_3 in _LISTS:  #132 (line in Coconut source)
            return listCodec(_argument(_coconut_case_args_0))  #132 (line in Coconut source)
        _coconut_case_origin_4 = _coconut_case_args_1 = _coconut_sentinel  #133 (line in Coconut source)
        if _coconut_case_origin_4 in _SETS:  #133 (line in Coconut source)
            return dimapCodec(  #133 (line in Coconut source)
                frozenset, sorted, vectorCodec(_argument(_coconut_case_args_1)))  #134 (line in Coconut source)
        _coconut_case_item_16 = origin  #136 (line in Coconut source)
        if _coconut.bool():  #136 (line in Coconut source)
            _coconut_case_args_2 = _coconut_sentinel  #136 (line in Coconut source)
            return dimapCodec(  #136 (line in Coconut source)
                seq_from_list, toList, vectorCodec(_argument(_coconut_case_args_2)))  #137 (line in Coconut source)
        _coconut_case_item_17 = origin  #139 (line in Coconut source)
        if _coconut.bool():  #139 (line in Coconut source)
            _coconut_case_args_3 = _coconut_sentinel  #139 (line in Coconut source)
            return dimapCodec(  #139 (line in Coconut source)
                dlist_from_list, toList, vectorCodec(_argument(_coconut_case_args_3)))  #140 (line in Coconut source)
        _coconut_case_item_18 = origin  #142 (line in Coconut source)
        if _coconut.bool():  #142 (line in Coconut source)
            _coconut_case_args_4 = _coconut_sentinel  #142 (line in Coconut source)
            return nonEmptyCodec(_argument(_coconut_case_args_4))  #142 (line in Coconut source)
        _coconut_case_origin_5 = _coconut_case_args_5 = _coconut_sentinel  #143 (line in Coconut source)
        if _coconut_case_origin_5 in _MAPPINGS:  #143 (line in Coconut source)
            _coconut_where_key_0, _coconut_where_value_0 = _coconut_case_args_5 or (str, T.Any)  #148 (line in Coconut source)
            return (rmapCodec(frozendict, T.cast(_AnyCodec, mapCodec(codec(_coconut_where_value_0), _coconut_where_key_0))) if  #144 (line in Coconut source)
                _coconut_case_origin_5 is frozendict  #145 (line in Coconut source)
                else mapCodec(codec(_coconut_where_value_0), _coconut_where_key_0))  #146 (line in Coconut source)

        _coconut_case_item_19 = origin  #149 (line in Coconut source)
        if _coconut.bool():  #149 (line in Coconut source)
            return naturalCodec  #149 (line in Coconut source)
        _coconut_case_origin_6 = _coconut_sentinel  #150 (line in Coconut source)
        if _is_subclass(_coconut_case_origin_6, FixedInt):  #150 (line in Coconut source)
            return boundedIntegralCodec(_coconut_case_origin_6)  #150 (line in Coconut source)
        _coconut_case_origin_7 = _coconut_sentinel  #151 (line in Coconut source)
        if _coconut_case_origin_7 in _AS_TEXT:  #151 (line in Coconut source)
            return unsafeCodecViaAesonString(  #151 (line in Coconut source)
                _coconut_case_origin_7, _coconut_case_origin_7.__name__)  #152 (line in Coconut source)
        _coconut_case_origin_8 = _coconut_sentinel  #154 (line in Coconut source)
        if _coconut_case_origin_8 in (NominalDiffTime, DiffTime):  #158 (line in Coconut source)
            return T.cast(T.Any, bimapCodec)(  #159 (line in Coconut source)
                lambda n: parseJSON(_coconut_case_origin_8, Number(n)),  #160 (line in Coconut source)
                lambda x: T.cast(Number, toJSON(x)).n,  #161 (line in Coconut source)
                scientificCodec)  #162 (line in Coconut source)
        return _has_none("HasCodec", "__codec__", tp)  #164 (line in Coconut source)


else:  #106 (line in Coconut source)
    @_coconut_tco  #106 (line in Coconut source)
    @_coconut_match_params('0 origin, args, tp', {"origin": 'T.Any', "args": 'T.Tuple[T.Any, ...]', "tp": 'T.Any', "return": '_AnyCodec'})  #106 (line in Coconut source)
    def _codec(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #106 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #106 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #106 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #106 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #106 (line in Coconut source)
        if not _coconut_match_check_0:  #108 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #108 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("tp" in _coconut_match_kwargs)):  #108 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #108 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("tp")  #108 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_0  #108 (line in Coconut source)
                if not _coconut_match_kwargs:  #108 (line in Coconut source)
                    _coconut_match_check_0 = True  #108 (line in Coconut source)
            if _coconut_match_check_0:  #108 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #108 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #108 (line in Coconut source)
                if (defines)(origin, "__codec__"):  #108 (line in Coconut source)

                    return _coconut_tail_call_of(CodecOf)(tp, _coconut_partial(_own, "__codec__"))  #108 (line in Coconut source)
                else:  #108 (line in Coconut source)
                    _coconut_match_check_0 = False  #108 (line in Coconut source)

        if not _coconut_match_check_0:  #109 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #109 (line in Coconut source)
            if _coconut_match_args_len == 3:  #109 (line in Coconut source)
                if _coconut_match_args[0] == bool:  #109 (line in Coconut source)
                    if not _coconut_match_kwargs:  #109 (line in Coconut source)
                        _coconut_match_check_0 = True  #109 (line in Coconut source)
            if _coconut_match_check_0:  #109 (line in Coconut source)

                return boolCodec  #109 (line in Coconut source)

        if not _coconut_match_check_0:  #110 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #110 (line in Coconut source)
            if _coconut_match_args_len == 3:  #110 (line in Coconut source)
                if _coconut_match_args[0] == int:  #110 (line in Coconut source)
                    if not _coconut_match_kwargs:  #110 (line in Coconut source)
                        _coconut_match_check_0 = True  #110 (line in Coconut source)
            if _coconut_match_check_0:  #110 (line in Coconut source)

                return integerCodec  #110 (line in Coconut source)

        if not _coconut_match_check_0:  #111 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #111 (line in Coconut source)
            if _coconut_match_args_len == 3:  #111 (line in Coconut source)
                if _coconut_match_args[0] == str:  #111 (line in Coconut source)
                    if not _coconut_match_kwargs:  #111 (line in Coconut source)
                        _coconut_match_check_0 = True  #111 (line in Coconut source)
            if _coconut_match_check_0:  #111 (line in Coconut source)

                return textCodec  #111 (line in Coconut source)

        if not _coconut_match_check_0:  #112 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #112 (line in Coconut source)
            if _coconut_match_args_len == 3:  #112 (line in Coconut source)
                if _coconut_match_args[0] == float:  #112 (line in Coconut source)
                    if not _coconut_match_kwargs:  #112 (line in Coconut source)
                        _coconut_match_check_0 = True  #112 (line in Coconut source)
            if _coconut_match_check_0:  #112 (line in Coconut source)

                return floatCodec  #112 (line in Coconut source)

        if not _coconut_match_check_0:  #113 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #113 (line in Coconut source)
            if _coconut_match_args_len == 3:  #113 (line in Coconut source)
                if _coconut_match_args[0] == Scientific:  #113 (line in Coconut source)
                    if not _coconut_match_kwargs:  #113 (line in Coconut source)
                        _coconut_match_check_0 = True  #113 (line in Coconut source)
            if _coconut_match_check_0:  #113 (line in Coconut source)

                return scientificCodec  #113 (line in Coconut source)

        if not _coconut_match_check_0:  #114 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #114 (line in Coconut source)
            if _coconut_match_args_len == 3:  #114 (line in Coconut source)
                if _coconut_match_args[0] == Value:  #114 (line in Coconut source)
                    if not _coconut_match_kwargs:  #114 (line in Coconut source)
                        _coconut_match_check_0 = True  #114 (line in Coconut source)
            if _coconut_match_check_0:  #114 (line in Coconut source)

                return valueCodec  #114 (line in Coconut source)

        if not _coconut_match_check_0:  #115 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #115 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs):  #115 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #115 (line in Coconut source)
                if not _coconut_match_kwargs:  #115 (line in Coconut source)
                    _coconut_match_check_0 = True  #115 (line in Coconut source)
            if _coconut_match_check_0:  #115 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #115 (line in Coconut source)
                if origin is T.Any or origin is object:  #115 (line in Coconut source)

                    return _coconut_tail_call_of(bimapCodec)(_coconut_partial(  #115 (line in Coconut source)
                        parseJSON, T.Any), toJSON, valueCodec)  #116 (line in Coconut source)
                else:  #115 (line in Coconut source)
                    _coconut_match_check_0 = False  #115 (line in Coconut source)

        if not _coconut_match_check_0:  #118 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #118 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs):  #118 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #118 (line in Coconut source)
                if not _coconut_match_kwargs:  #118 (line in Coconut source)
                    _coconut_match_check_0 = True  #118 (line in Coconut source)
            if _coconut_match_check_0:  #118 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #118 (line in Coconut source)
                if origin is None or origin is type(None):  #118 (line in Coconut source)

                    return _coconut_tail_call_of(dimapCodec)(  #118 (line in Coconut source)
                        const(None), const(()), nullCodec)  #119 (line in Coconut source)
                else:  #118 (line in Coconut source)
                    _coconut_match_check_0 = False  #118 (line in Coconut source)

        if not _coconut_match_check_0:  #121 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #121 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("args" not in _coconut_match_kwargs):  #121 (line in Coconut source)
                if _coconut_match_args[0] == T.Union:  #121 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[1]  #121 (line in Coconut source)
                    if not _coconut_match_kwargs:  #121 (line in Coconut source)
                        _coconut_match_check_0 = True  #121 (line in Coconut source)
            if _coconut_match_check_0:  #121 (line in Coconut source)
                args = _coconut_match_set_name_args  #121 (line in Coconut source)

                return _coconut_tail_call_of(_of_union)(  #121 (line in Coconut source)
                    [arg for arg in args if arg is not type(None)], type(None) in args)  #122 (line in Coconut source)

        if not _coconut_match_check_0:  #124 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #124 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("args" not in _coconut_match_kwargs):  #124 (line in Coconut source)
                if _coconut_match_args[0] == Maybe:  #124 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[1]  #124 (line in Coconut source)
                    if not _coconut_match_kwargs:  #124 (line in Coconut source)
                        _coconut_match_check_0 = True  #124 (line in Coconut source)
            if _coconut_match_check_0:  #124 (line in Coconut source)
                args = _coconut_match_set_name_args  #124 (line in Coconut source)

                return _coconut_tail_call_of(maybeCodec)(_argument(args))  #124 (line in Coconut source)

        if not _coconut_match_check_0:  #125 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #125 (line in Coconut source)
            if _coconut_match_args_len == 3:  #125 (line in Coconut source)
                if _coconut_match_args[0] == Either:  #125 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[1]  #125 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_1) == 2):  #125 (line in Coconut source)
                        _coconut_match_set_name_left = _coconut_match_temp_1[0]  #125 (line in Coconut source)
                        _coconut_match_set_name_right = _coconut_match_temp_1[1]  #125 (line in Coconut source)
                        if not _coconut_match_kwargs:  #125 (line in Coconut source)
                            _coconut_match_check_0 = True  #125 (line in Coconut source)
            if _coconut_match_check_0:  #125 (line in Coconut source)
                left = _coconut_match_set_name_left  #125 (line in Coconut source)
                right = _coconut_match_set_name_right  #125 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #125 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(==Either, (left, right), _)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #125 (line in Coconut source)

                return _coconut_tail_call_of(disjointEitherCodec)(  #125 (line in Coconut source)
                    ObjectOfCodec(None, requiredField("Left", left)),  #126 (line in Coconut source)
                    ObjectOfCodec(None, requiredField("Right", right)))  #127 (line in Coconut source)

        if not _coconut_match_check_0:  #129 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #129 (line in Coconut source)
            if _coconut_match_args_len == 3:  #129 (line in Coconut source)
                if _coconut_match_args[0] == Ordering:  #129 (line in Coconut source)
                    if not _coconut_match_kwargs:  #129 (line in Coconut source)
                        _coconut_match_check_0 = True  #129 (line in Coconut source)
            if _coconut_match_check_0:  #129 (line in Coconut source)

                return _coconut_tail_call_of(shownBoundedEnumCodec)(Ordering)  #129 (line in Coconut source)

        if not _coconut_match_check_0:  #130 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #130 (line in Coconut source)
            if _coconut_match_args_len == 3:  #130 (line in Coconut source)
                if _coconut_match_args[0] == tuple:  #130 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[1]  #130 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_2, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_2) == 2):  #130 (line in Coconut source)
                        _coconut_match_set_name_elem = _coconut_match_temp_2[0]  #130 (line in Coconut source)
                        if _coconut_match_temp_2[1] == ...:  #130 (line in Coconut source)
                            if not _coconut_match_kwargs:  #130 (line in Coconut source)
                                _coconut_match_check_0 = True  #130 (line in Coconut source)
            if _coconut_match_check_0:  #130 (line in Coconut source)
                elem = _coconut_match_set_name_elem  #130 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types)):  #130 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(==tuple, (elem, ==...), _)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #130 (line in Coconut source)

                return _coconut_tail_call_of(vectorCodec)(codec(elem))  #130 (line in Coconut source)

        if not _coconut_match_check_0:  #131 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #131 (line in Coconut source)
            if _coconut_match_args_len == 3:  #131 (line in Coconut source)
                if (_coconut_match_args[0] == tuple) and (_coconut_match_args[1] == ()) and (_coconut_match_args[2] == tuple):  #131 (line in Coconut source)
                    if not _coconut_match_kwargs:  #131 (line in Coconut source)
                        _coconut_match_check_0 = True  #131 (line in Coconut source)
            if _coconut_match_check_0:  #131 (line in Coconut source)

                return _coconut_tail_call_of(vectorCodec)(codec(T.Any))  #131 (line in Coconut source)

        if not _coconut_match_check_0:  #132 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #132 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #132 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #132 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #132 (line in Coconut source)
                if not _coconut_match_kwargs:  #132 (line in Coconut source)
                    _coconut_match_check_0 = True  #132 (line in Coconut source)
            if _coconut_match_check_0:  #132 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #132 (line in Coconut source)
                args = _coconut_match_set_name_args  #132 (line in Coconut source)
                if origin in _LISTS:  #132 (line in Coconut source)

                    return _coconut_tail_call_of(listCodec)(_argument(args))  #132 (line in Coconut source)
                else:  #132 (line in Coconut source)
                    _coconut_match_check_0 = False  #132 (line in Coconut source)

        if not _coconut_match_check_0:  #133 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #133 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #133 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #133 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #133 (line in Coconut source)
                if not _coconut_match_kwargs:  #133 (line in Coconut source)
                    _coconut_match_check_0 = True  #133 (line in Coconut source)
            if _coconut_match_check_0:  #133 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #133 (line in Coconut source)
                args = _coconut_match_set_name_args  #133 (line in Coconut source)
                if origin in _SETS:  #133 (line in Coconut source)

                    return _coconut_tail_call_of(dimapCodec)(  #133 (line in Coconut source)
                        frozenset, sorted, vectorCodec(_argument(args)))  #134 (line in Coconut source)
                else:  #133 (line in Coconut source)
                    _coconut_match_check_0 = False  #133 (line in Coconut source)

        if not _coconut_match_check_0:  #136 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #136 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("args" not in _coconut_match_kwargs):  #136 (line in Coconut source)
                if _coconut_match_args[0] == Seq:  #136 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[1]  #136 (line in Coconut source)
                    if not _coconut_match_kwargs:  #136 (line in Coconut source)
                        _coconut_match_check_0 = True  #136 (line in Coconut source)
            if _coconut_match_check_0:  #136 (line in Coconut source)
                args = _coconut_match_set_name_args  #136 (line in Coconut source)

                return _coconut_tail_call_of(dimapCodec)(  #136 (line in Coconut source)
                    seq_from_list, toList, vectorCodec(_argument(args)))  #137 (line in Coconut source)

        if not _coconut_match_check_0:  #139 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #139 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("args" not in _coconut_match_kwargs):  #139 (line in Coconut source)
                if _coconut_match_args[0] == DList:  #139 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[1]  #139 (line in Coconut source)
                    if not _coconut_match_kwargs:  #139 (line in Coconut source)
                        _coconut_match_check_0 = True  #139 (line in Coconut source)
            if _coconut_match_check_0:  #139 (line in Coconut source)
                args = _coconut_match_set_name_args  #139 (line in Coconut source)

                return _coconut_tail_call_of(dimapCodec)(  #139 (line in Coconut source)
                    dlist_from_list, toList, vectorCodec(_argument(args)))  #140 (line in Coconut source)

        if not _coconut_match_check_0:  #142 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #142 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("args" not in _coconut_match_kwargs):  #142 (line in Coconut source)
                if _coconut_match_args[0] == NonEmpty:  #142 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[1]  #142 (line in Coconut source)
                    if not _coconut_match_kwargs:  #142 (line in Coconut source)
                        _coconut_match_check_0 = True  #142 (line in Coconut source)
            if _coconut_match_check_0:  #142 (line in Coconut source)
                args = _coconut_match_set_name_args  #142 (line in Coconut source)

                return _coconut_tail_call_of(nonEmptyCodec)(_argument(args))  #142 (line in Coconut source)

        if not _coconut_match_check_0:  #143 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #143 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #143 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #143 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #143 (line in Coconut source)
                if not _coconut_match_kwargs:  #143 (line in Coconut source)
                    _coconut_match_check_0 = True  #143 (line in Coconut source)
            if _coconut_match_check_0:  #143 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #143 (line in Coconut source)
                args = _coconut_match_set_name_args  #143 (line in Coconut source)
                if origin in _MAPPINGS:  #143 (line in Coconut source)

                    _coconut_where_key_0, _coconut_where_value_0 = args or (str, T.Any)  #148 (line in Coconut source)
                    if origin is frozendict:  #145 (line in Coconut source)
                        return _coconut_tail_call_of(rmapCodec)(frozendict, T.cast(_AnyCodec, mapCodec(codec(_coconut_where_value_0), _coconut_where_key_0)))  #144 (line in Coconut source)
                    return _coconut_tail_call_of(mapCodec)(codec(_coconut_where_value_0), _coconut_where_key_0)  #145 (line in Coconut source)

                else:  #143 (line in Coconut source)
                    _coconut_match_check_0 = False  #143 (line in Coconut source)

        if not _coconut_match_check_0:  #149 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #149 (line in Coconut source)
            if _coconut_match_args_len == 3:  #149 (line in Coconut source)
                if _coconut_match_args[0] == Natural:  #149 (line in Coconut source)
                    if not _coconut_match_kwargs:  #149 (line in Coconut source)
                        _coconut_match_check_0 = True  #149 (line in Coconut source)
            if _coconut_match_check_0:  #149 (line in Coconut source)

                return naturalCodec  #149 (line in Coconut source)

        if not _coconut_match_check_0:  #150 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #150 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs):  #150 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #150 (line in Coconut source)
                if not _coconut_match_kwargs:  #150 (line in Coconut source)
                    _coconut_match_check_0 = True  #150 (line in Coconut source)
            if _coconut_match_check_0:  #150 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #150 (line in Coconut source)
                if _is_subclass(origin, FixedInt):  #150 (line in Coconut source)

                    return _coconut_tail_call_of(boundedIntegralCodec)(origin)  #150 (line in Coconut source)
                else:  #150 (line in Coconut source)
                    _coconut_match_check_0 = False  #150 (line in Coconut source)

        if not _coconut_match_check_0:  #151 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #151 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs):  #151 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #151 (line in Coconut source)
                if not _coconut_match_kwargs:  #151 (line in Coconut source)
                    _coconut_match_check_0 = True  #151 (line in Coconut source)
            if _coconut_match_check_0:  #151 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #151 (line in Coconut source)
                if origin in _AS_TEXT:  #151 (line in Coconut source)

                    return _coconut_tail_call_of(unsafeCodecViaAesonString)(  #151 (line in Coconut source)
                        origin, origin.__name__)  #152 (line in Coconut source)
                else:  #151 (line in Coconut source)
                    _coconut_match_check_0 = False  #151 (line in Coconut source)

        if not _coconut_match_check_0:  #154 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #154 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs):  #154 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #154 (line in Coconut source)
                if not _coconut_match_kwargs:  #154 (line in Coconut source)
                    _coconut_match_check_0 = True  #154 (line in Coconut source)
            if _coconut_match_check_0:  #154 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #154 (line in Coconut source)
                if origin in (NominalDiffTime, DiffTime):  #158 (line in Coconut source)

                    return T.cast(T.Any, bimapCodec)(  #159 (line in Coconut source)
                        lambda n: parseJSON(origin, Number(n)),  #160 (line in Coconut source)
                        lambda x: T.cast(Number, toJSON(x)).n,  #161 (line in Coconut source)
                        scientificCodec)  #162 (line in Coconut source)
                else:  #158 (line in Coconut source)
                    _coconut_match_check_0 = False  #154 (line in Coconut source)

        if not _coconut_match_check_0:  #164 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #164 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("tp" in _coconut_match_kwargs)):  #164 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("tp")  #164 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_3  #164 (line in Coconut source)
                if not _coconut_match_kwargs:  #164 (line in Coconut source)
                    _coconut_match_check_0 = True  #164 (line in Coconut source)
            if _coconut_match_check_0:  #164 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #164 (line in Coconut source)

                return _coconut_tail_call_of(_has_none)("HasCodec", "__codec__", tp)  #164 (line in Coconut source)



        if _coconut_match_check_0 is False:  #106 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _codec', _coconut_match_args, _coconut_match_kwargs)  #106 (line in Coconut source)




_LISTS = (list, _abc.Sequence, _abc.Iterable, _abc.Collection)  #167 (line in Coconut source)
_SETS = (frozenset, set, _abc.Set)  #168 (line in Coconut source)
_MAPPINGS = (dict, frozendict, _abc.Mapping)  #169 (line in Coconut source)


@_coconut_tco  #172 (line in Coconut source)
def _argument(args: T.Tuple[T.Any, ...]) -> _AnyCodec:  #172 (line in Coconut source)
    return _coconut_tail_call_of(codec)(args[0] if args else T.Any)  #173 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_argument)  #172 (line in Coconut source)


def _is_subclass(origin: T.Any, cls: type) -> bool:  #176 (line in Coconut source)
    return (_coconut.isinstance)(origin, type) and (issubclass)(origin, cls)  #177 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_subclass)  #176 (line in Coconut source)


if TYPE_CHECKING:  #180 (line in Coconut source)
    @_coconut_tco  #180 (line in Coconut source)
    def _of_union(types: T.List[T.Any], optional: bool) -> _AnyCodec:  #180 (line in Coconut source)
        """A Python union: the first type that can read something does, and a value's own type writes it."""  #180 (line in Coconut source)

        if _coconut.isinstance(optional, _coconut.bool) and optional is True:  #183 (line in Coconut source)
            return optionalCodec(_of_union(types, False))  #183 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((types,)))  #184 (line in Coconut source)
        if _coconut.isinstance(types, _coconut.abc.Sequence) and _coconut.len(types) == 1:  #184 (line in Coconut source)
            _coconut_case_tp_1 = types[0]  # pyright: ignore[reportGeneralTypeIssues]  #184 (line in Coconut source)
            return codec(_coconut_case_tp_1)  #184 (line in Coconut source)
        return matchChoicesCodec([  #185 (line in Coconut source)
                (_coconut_partial(_if_is, type_parts(tp)[0]), codec(tp))  #187 (line in Coconut source)
                for tp in types[:-1]],  #188 (line in Coconut source)
            codec(types[-1]))  #190 (line in Coconut source)


else:  #180 (line in Coconut source)
    @_coconut_tco  #180 (line in Coconut source)
    @_coconut_match_params('2 types, optional', {"types": 'T.List[T.Any]', "optional": 'bool', "return": '_AnyCodec'})  #180 (line in Coconut source)
    def _of_union(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #180 (line in Coconut source)
        """A Python union: the first type that can read something does, and a value's own type writes it."""  #180 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #180 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #180 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #180 (line in Coconut source)
        if not _coconut_match_check_1:  #183 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("types" not in _coconut_match_kwargs):  #183 (line in Coconut source)
                if _coconut_match_args[1] is True:  #183 (line in Coconut source)
                    _coconut_match_set_name_types = _coconut_match_args[0]  #183 (line in Coconut source)
                    if not _coconut_match_kwargs:  #183 (line in Coconut source)
                        _coconut_match_check_1 = True  #183 (line in Coconut source)
            if _coconut_match_check_1:  #183 (line in Coconut source)
                types = _coconut_match_set_name_types  #183 (line in Coconut source)

                return _coconut_tail_call_of(optionalCodec)(_of_union(types, False))  #183 (line in Coconut source)

        if not _coconut_match_check_1:  #184 (line in Coconut source)
            if _coconut_match_args_len == 2:  #184 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #184 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list) or _coconut.isinstance(_coconut_match_temp_4, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_4, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_4) == 1):  #184 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_match_temp_4[0]  #184 (line in Coconut source)
                    if not _coconut_match_kwargs:  #184 (line in Coconut source)
                        _coconut_match_check_1 = True  #184 (line in Coconut source)
            if _coconut_match_check_1:  #184 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #184 (line in Coconut source)
                if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_4, _coconut.str_like_types)):  #184 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([tp], _)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #184 (line in Coconut source)

                return _coconut_tail_call_of(codec)(tp)  #184 (line in Coconut source)

        if not _coconut_match_check_1:  #185 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("types" not in _coconut_match_kwargs):  #185 (line in Coconut source)
                _coconut_match_set_name_types = _coconut_match_args[0]  #185 (line in Coconut source)
                if not _coconut_match_kwargs:  #185 (line in Coconut source)
                    _coconut_match_check_1 = True  #185 (line in Coconut source)
            if _coconut_match_check_1:  #185 (line in Coconut source)
                types = _coconut_match_set_name_types  #185 (line in Coconut source)

                return _coconut_tail_call_of(matchChoicesCodec)(  #185 (line in Coconut source)
                        [(_coconut_partial(_if_is, type_parts(tp)[0]), codec(tp))  #187 (line in Coconut source)
                        for tp in types[:-1]],  #188 (line in Coconut source)
                    codec(types[-1]))  #190 (line in Coconut source)



        if _coconut_match_check_1 is False:  #180 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _of_union', _coconut_match_args, _coconut_match_kwargs)  #180 (line in Coconut source)




@_coconut_tco  #194 (line in Coconut source)
def _if_is(origin: T.Any, x: T.Any) -> Maybe[T.Any]:  #194 (line in Coconut source)
    # (True is an int for Python, but not for what's written)
    if (isinstance)(x, origin) and (origin is bool or not (_coconut.isinstance)(x, bool)):  #198 (line in Coconut source)
        return _coconut_tail_call_of(Just)(x)  #197 (line in Coconut source)
    return nothing  #199 (line in Coconut source)


# An object's fields:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_if_is)  #194 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #206 (line in Coconut source)

@_coconut_tco  #209 (line in Coconut source)
def requiredField(key: str, tp: TypeForm[_coconut_typevar_A_2], doc: _coconut.typing.Optional[str]=None) -> JSONObjectCodec[_coconut_typevar_A_2]:  #206 (line in Coconut source)
    """
    requiredField :: HasCodec output => Text -> Text -> ObjectCodec output output
    """  #209 (line in Coconut source)
    return _coconut_tail_call_of(requiredFieldWith)(key, codec(tp), doc)  #210 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(requiredField)  #206 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #213 (line in Coconut source)

@_coconut_tco  #221 (line in Coconut source)
def optionalField(  #213 (line in Coconut source)
    key: str,  #214 (line in Coconut source)
    tp: TypeForm[_coconut_typevar_A_3],  #215 (line in Coconut source)
    doc: _coconut.typing.Optional[str]=None  #216 (line in Coconut source)
    ) -> JSONObjectCodec[Maybe[_coconut_typevar_A_3]]:  #217 (line in Coconut source)
    """
    optionalField :: HasCodec output => Text -> Text -> ObjectCodec (Maybe output) (Maybe output)
    -- a field that's left out for Nothing (so tp is what it is if it's there)
    """  #221 (line in Coconut source)
    return _coconut_tail_call_of(optionalFieldWith)(key, codec(tp), doc)  #222 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(optionalField)  #213 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #225 (line in Coconut source)

@_coconut_tco  #233 (line in Coconut source)
def optionalFieldOrNull(  #225 (line in Coconut source)
    key: str,  #226 (line in Coconut source)
    tp: TypeForm[_coconut_typevar_A_4],  #227 (line in Coconut source)
    doc: _coconut.typing.Optional[str]=None  #228 (line in Coconut source)
    ) -> JSONObjectCodec[Maybe[_coconut_typevar_A_4]]:  #229 (line in Coconut source)
    """
    optionalFieldOrNull :: HasCodec output => Text -> Text -> ObjectCodec (Maybe output) (Maybe output)
    -- the field can also be null when it's read
    """  #233 (line in Coconut source)
    return _coconut_tail_call_of(optionalFieldOrNullWith)(key, codec(tp), doc)  #234 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(optionalFieldOrNull)  #225 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #237 (line in Coconut source)

@_coconut_tco  #246 (line in Coconut source)
def optionalFieldWithDefault(  #237 (line in Coconut source)
    key: str,  #238 (line in Coconut source)
    tp: TypeForm[_coconut_typevar_A_5],  #239 (line in Coconut source)
    default: _coconut_typevar_A_5,  #240 (line in Coconut source)
    doc: _coconut.typing.Optional[str]=None  #241 (line in Coconut source)
    ) -> JSONObjectCodec[_coconut_typevar_A_5]:  #242 (line in Coconut source)
    """
    optionalFieldWithDefault :: HasCodec output => Text -> output -> Text -> ObjectCodec output output
    -- default if it isn't there, but it's always written
    """  #246 (line in Coconut source)
    return _coconut_tail_call_of(optionalFieldWithDefaultWith)(key, codec(tp), default, doc)  #247 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(optionalFieldWithDefault)  #237 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #250 (line in Coconut source)

@_coconut_tco  #258 (line in Coconut source)
def optionalFieldOrNullWithDefault(  #250 (line in Coconut source)
    key: str,  #251 (line in Coconut source)
    tp: TypeForm[_coconut_typevar_A_6],  #252 (line in Coconut source)
    default: _coconut_typevar_A_6,  #253 (line in Coconut source)
    doc: _coconut.typing.Optional[str]=None  #254 (line in Coconut source)
    ) -> JSONObjectCodec[_coconut_typevar_A_6]:  #255 (line in Coconut source)
    """
    optionalFieldOrNullWithDefault :: (Eq output, HasCodec output) => Text -> output -> Text -> ObjectCodec output output
    """  #258 (line in Coconut source)
    return _coconut_tail_call_of(optionalFieldOrNullWithDefaultWith)(key, codec(tp), default, doc)  #259 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(optionalFieldOrNullWithDefault)  #250 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #262 (line in Coconut source)

@_coconut_tco  #271 (line in Coconut source)
def optionalFieldWithOmittedDefault(  #262 (line in Coconut source)
    key: str,  #263 (line in Coconut source)
    tp: TypeForm[_coconut_typevar_A_7],  #264 (line in Coconut source)
    default: _coconut_typevar_A_7,  #265 (line in Coconut source)
    doc: _coconut.typing.Optional[str]=None  #266 (line in Coconut source)
    ) -> JSONObjectCodec[_coconut_typevar_A_7]:  #267 (line in Coconut source)
    """
    optionalFieldWithOmittedDefault :: (Eq output, HasCodec output) => Text -> output -> Text -> ObjectCodec output output
    -- left out if it's the default
    """  #271 (line in Coconut source)
    return _coconut_tail_call_of(optionalFieldWithOmittedDefaultWith)(key, codec(tp), default, doc)  #272 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(optionalFieldWithOmittedDefault)  #262 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #275 (line in Coconut source)

@_coconut_tco  #283 (line in Coconut source)
def optionalFieldOrNullWithOmittedDefault(  #275 (line in Coconut source)
    key: str,  #276 (line in Coconut source)
    tp: TypeForm[_coconut_typevar_A_8],  #277 (line in Coconut source)
    default: _coconut_typevar_A_8,  #278 (line in Coconut source)
    doc: _coconut.typing.Optional[str]=None  #279 (line in Coconut source)
    ) -> JSONObjectCodec[_coconut_typevar_A_8]:  #280 (line in Coconut source)
    """
    optionalFieldOrNullWithOmittedDefault :: (Eq output, HasCodec output) => Text -> output -> Text -> ObjectCodec output output
    """  #283 (line in Coconut source)
    return _coconut_tail_call_of(optionalFieldOrNullWithOmittedDefaultWith)(key, codec(tp), default, doc)  #284 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(optionalFieldOrNullWithOmittedDefault)  #275 (line in Coconut source)


__all__ = [  #287 (line in Coconut source)
    "codec",  #288 (line in Coconut source)
    "objectCodec",  #289 (line in Coconut source)
    "optionalField",  #290 (line in Coconut source)
    "optionalFieldOrNull",  #291 (line in Coconut source)
    "optionalFieldOrNullWithDefault",  #292 (line in Coconut source)
    "optionalFieldOrNullWithOmittedDefault",  #293 (line in Coconut source)
    "optionalFieldWithDefault",  #294 (line in Coconut source)
    "optionalFieldWithOmittedDefault",  #295 (line in Coconut source)
    "requiredField"]  #296 (line in Coconut source)
