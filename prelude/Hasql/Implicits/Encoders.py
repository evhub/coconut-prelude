#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x45e27789

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Hasql/Implicits/Encoders.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Hasql.Implicits.Encoders: the encoder that fits a type (the hasql-implicits
package).

An int is an int8 unless it's one of Data.Int's Int16 or Int32, a float is a
float8, and a UTCTime a timestamptz. A list is an array, in as many dimensions
as it has lists in it, and a Maybe can be NULL. A type of one's own has an
encoder if it defines __encodeValue__:

    data Color(name: str):
        @staticmethod
        def __encodeValue__() -> Value[T.Any] = enum(nothing, "color", .name)
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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



import collections.abc as _abc  #15 (line in Coconut source)
if TYPE_CHECKING:  #16 (line in Coconut source)
    import typing as T  #16 (line in Coconut source)
else:  #16 (line in Coconut source)
    try:  #16 (line in Coconut source)
        T = _coconut.typing  #16 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #16 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #16 (line in Coconut source)

from prelude.base.instances import defines  #18 (line in Coconut source)
from prelude.base.instances import method  #18 (line in Coconut source)
from prelude.base.types import Just  #19 (line in Coconut source)
from prelude.base.types import Maybe  #19 (line in Coconut source)
from prelude.base.types import Nothing  #19 (line in Coconut source)
from prelude.base.types import error  #19 (line in Coconut source)
from prelude.Data.Aeson.Types import Value as _JSON  #20 (line in Coconut source)
from prelude.Data.Int import Int16  #21 (line in Coconut source)
from prelude.Data.Int import Int32  #21 (line in Coconut source)
from prelude.Data.IP import AddrRange  #22 (line in Coconut source)
from prelude.Data.Scientific import Scientific  #23 (line in Coconut source)
from prelude.Data.Time.Calendar import Day  #24 (line in Coconut source)
from prelude.Data.Time.Clock import DiffTime  #25 (line in Coconut source)
from prelude.Data.Time.Clock import UTCTime  #25 (line in Coconut source)
from prelude.Data.Time.LocalTime import LocalTime  #26 (line in Coconut source)
from prelude.Data.Time.LocalTime import TimeOfDay  #26 (line in Coconut source)
from prelude.Data.Time.LocalTime import TimeZone  #26 (line in Coconut source)
from prelude.Data.UUID import UUID  #27 (line in Coconut source)
import prelude.Hasql.Encoders as _E  #28 (line in Coconut source)
from prelude.Hasql.Encoders import Value  #29 (line in Coconut source)
from prelude.Hasql.Internal import NonNullable  #30 (line in Coconut source)
from prelude.Hasql.Internal import Nullable  #30 (line in Coconut source)
from prelude.Hasql.Internal import NullableOrNot  #30 (line in Coconut source)
from prelude.typevars import TypeForm  #31 (line in Coconut source)
from prelude.util import type_parts  #32 (line in Coconut source)


#: the encoder of each type, of which the first one that fits is taken
_ENCODERS: T.Tuple[(_coconut.typing.Tuple[T.Any, Value[T.Any]]), ...] = (  #36 (line in Coconut source)
    (bool, _E.bool),  #37 (line in Coconut source)
    (Int16, _E.int2),  #38 (line in Coconut source)
    (Int32, _E.int4),  #39 (line in Coconut source)
    (int, _E.int8),  #40 (line in Coconut source)
    (float, _E.float8),  #41 (line in Coconut source)
    (str, _E.text),  #42 (line in Coconut source)
    (bytes, _E.bytea),  #43 (line in Coconut source)
    (Scientific, _E.numeric),  #44 (line in Coconut source)
    (UTCTime, _E.timestamptz),  #45 (line in Coconut source)
    (UUID, _E.uuid),  #46 (line in Coconut source)
    (Day, _E.date),  #47 (line in Coconut source)
    (DiffTime, _E.interval),  #48 (line in Coconut source)
    (TimeOfDay, _E.time),  #49 (line in Coconut source)
    (LocalTime, _E.timestamp),  #50 (line in Coconut source)
    (AddrRange, _E.inet),  #51 (line in Coconut source)
    (_JSON, _E.jsonb))  #52 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #36 (line in Coconut source)

_LISTS = (list, _abc.Sequence, _abc.Iterable)  #55 (line in Coconut source)


def _is_list(origin: T.Any, args: T.Tuple[T.Any, ...]) -> bool:  #58 (line in Coconut source)
    return origin in _LISTS or origin is tuple and len(args) == 2 and args[1] is ...  #59 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_list)  #58 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #62 (line in Coconut source)

@_coconut_tco  #65 (line in Coconut source)
def defaultParam(tp: TypeForm[_coconut_typevar_A_0]) -> NullableOrNot[Value[_coconut_typevar_A_0]]:  #62 (line in Coconut source)
    """
    defaultParam :: DefaultParamEncoder a => NullableOrNot Value a
    """  #65 (line in Coconut source)
    return _coconut_tail_call_of(_default)(type_parts(tp))  #66 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(defaultParam)  #62 (line in Coconut source)


if TYPE_CHECKING:  #69 (line in Coconut source)
    @_coconut_tco  #69 (line in Coconut source)
    def _default(parts: (_coconut.typing.Tuple[T.Any, T.Tuple[T.Any, ...]])) -> NullableOrNot[Value[T.Any]]:  #69 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((parts,)))  #71 (line in Coconut source)
        _coconut_case_item_0 = parts  #71 (line in Coconut source)
        if _coconut.bool():  #71 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, _coconut.abc.Sequence)  #71 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_0) == 2  #71 (line in Coconut source)
            _coconut_case_item_1 = _coconut_case_item_0[0]  # pyright: ignore[reportGeneralTypeIssues]  #71 (line in Coconut source)
            _coconut_case_item_2 = _coconut_case_item_0[1]  # pyright: ignore[reportGeneralTypeIssues]  #71 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_2, (_coconut.str, _coconut.bytes))  #71 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_2) == 1  #71 (line in Coconut source)
            _coconut_case_tp_0 = _coconut_case_item_2[0]  # pyright: ignore[reportGeneralTypeIssues]  #71 (line in Coconut source)
            return Nullable(valueEncoder(_coconut_case_tp_0))  #71 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((parts,)))  #72 (line in Coconut source)
        _coconut_case_item_3 = parts  #72 (line in Coconut source)
        if _coconut.bool():  #72 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3, _coconut.abc.Sequence)  #72 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_3) == 2  #72 (line in Coconut source)
            _coconut_case_item_4 = _coconut_case_item_3[0]  # pyright: ignore[reportGeneralTypeIssues]  #72 (line in Coconut source)
            _coconut_case_item_5 = _coconut_case_item_3[1]  # pyright: ignore[reportGeneralTypeIssues]  #72 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_5, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_5, (_coconut.str, _coconut.bytes))  #72 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_5) == 1  #72 (line in Coconut source)
            _coconut_case_tp_1 = _coconut_case_item_5[0]  # pyright: ignore[reportGeneralTypeIssues]  #72 (line in Coconut source)
            return Nullable(valueEncoder(_coconut_case_tp_1))  #72 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((parts,)))  #73 (line in Coconut source)
        if _coconut.isinstance(parts, _coconut.abc.Sequence) and _coconut.len(parts) == 2:  #73 (line in Coconut source)
            origin = parts[0]  # pyright: ignore[reportGeneralTypeIssues]  #73 (line in Coconut source)
            args = parts[1]  # pyright: ignore[reportGeneralTypeIssues]  #73 (line in Coconut source)
            return NonNullable(_encoder(origin, args))  #73 (line in Coconut source)


        raise _coconut.NotImplementedError  #69 (line in Coconut source)
else:  #69 (line in Coconut source)
    @_coconut_tco  #69 (line in Coconut source)
    @_coconut_match_params('1 parts', {"parts": '(_coconut.typing.Tuple[T.Any, T.Tuple[T.Any, ...]])', "return": 'NullableOrNot[Value[T.Any]]'})  #69 (line in Coconut source)
    def _default(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #69 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #69 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #69 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #69 (line in Coconut source)
        if not _coconut_match_check_0:  #71 (line in Coconut source)
            if not TYPE_CHECKING:  #71 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.len(_coconut_match_args[0]) if (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list) or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[0], "ndim", 1) != 0)) else -1) if _coconut_match_args_len == 1 else -1  #71 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #71 (line in Coconut source)
                if _coconut_match_args_len == 1:  #71 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #71 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 2) and (_coconut_match_temp_0[0] == Maybe):  #71 (line in Coconut source)
                        _coconut_match_temp_1 = _coconut_match_temp_0[1]  #71 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_1) == 1):  #71 (line in Coconut source)
                            _coconut_match_set_name_tp = _coconut_match_temp_1[0]  #71 (line in Coconut source)
                            if not _coconut_match_kwargs:  #71 (line in Coconut source)
                                _coconut_match_check_0 = True  #71 (line in Coconut source)
                if _coconut_match_check_0:  #71 (line in Coconut source)
                    tp = _coconut_match_set_name_tp  #71 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #71 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((==Maybe, (tp,)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #71 (line in Coconut source)

                    return _coconut_tail_call_of(Nullable)(valueEncoder(tp))  #71 (line in Coconut source)

        if not _coconut_match_check_0:  #72 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #72 (line in Coconut source)
                if _coconut_match_args_len == 1:  #72 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0]  #72 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_2, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_2) == 2) and (_coconut_match_temp_2[0] == Just):  #72 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_temp_2[1]  #72 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list) or _coconut.isinstance(_coconut_match_temp_3, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_3, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_3) == 1):  #72 (line in Coconut source)
                            _coconut_match_set_name_tp = _coconut_match_temp_3[0]  #72 (line in Coconut source)
                            if not _coconut_match_kwargs:  #72 (line in Coconut source)
                                _coconut_match_check_0 = True  #72 (line in Coconut source)
                if _coconut_match_check_0:  #72 (line in Coconut source)
                    tp = _coconut_match_set_name_tp  #72 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_3, _coconut.str_like_types)):  #72 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((==Just, (tp,)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #72 (line in Coconut source)

                    return _coconut_tail_call_of(Nullable)(valueEncoder(tp))  #72 (line in Coconut source)

        if not _coconut_match_check_0:  #73 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #73 (line in Coconut source)
                if _coconut_match_args_len == 1:  #73 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0]  #73 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list) or _coconut.isinstance(_coconut_match_temp_4, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_4, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_4) == 2):  #73 (line in Coconut source)
                        _coconut_match_set_name_origin = _coconut_match_temp_4[0]  #73 (line in Coconut source)
                        _coconut_match_set_name_args = _coconut_match_temp_4[1]  #73 (line in Coconut source)
                        if not _coconut_match_kwargs:  #73 (line in Coconut source)
                            _coconut_match_check_0 = True  #73 (line in Coconut source)
                if _coconut_match_check_0:  #73 (line in Coconut source)
                    origin = _coconut_match_set_name_origin  #73 (line in Coconut source)
                    args = _coconut_match_set_name_args  #73 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_4, _coconut.str_like_types)):  #73 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((origin, args))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #73 (line in Coconut source)

                    return _coconut_tail_call_of(NonNullable)(_encoder(origin, args))  #73 (line in Coconut source)



        if _coconut_match_check_0 is False:  #69 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _default', _coconut_match_args, _coconut_match_kwargs)  #69 (line in Coconut source)




@_coconut_tco  #76 (line in Coconut source)
def valueEncoder(tp: T.Any) -> Value[T.Any]:  #76 (line in Coconut source)
    return _coconut_tail_call_of(_encoder)(*type_parts(tp))  #76 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(valueEncoder)  #76 (line in Coconut source)


if TYPE_CHECKING:  #79 (line in Coconut source)
    @_coconut_tco  #79 (line in Coconut source)
    def _encoder(origin: T.Any, args: T.Tuple[T.Any, ...]) -> Value[T.Any]:  #79 (line in Coconut source)

        _coconut_case_origin_0 = origin  #81 (line in Coconut source)
        if (defines)(_coconut_case_origin_0, "__encodeValue__"):  #81 (line in Coconut source)
            return method(_coconut_case_origin_0, "__encodeValue__")()  #82 (line in Coconut source)
        _coconut_case_item_6 = origin  #83 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((args,)))  #83 (line in Coconut source)
        _coconut_case_item_7 = args  #83 (line in Coconut source)
        if _coconut.bool():  #83 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_7, _coconut.abc.Sequence)  #83 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_7) == 2  #83 (line in Coconut source)
            _coconut_case_item_8 = _coconut_case_item_7[0]  # pyright: ignore[reportGeneralTypeIssues]  #83 (line in Coconut source)
            _coconut_case_item_9 = _coconut_case_item_7[1]  # pyright: ignore[reportGeneralTypeIssues]  #83 (line in Coconut source)
            return _E.timetz  #83 (line in Coconut source)
        _coconut_case_origin_1 = _coconut_sentinel  #84 (line in Coconut source)
        if _is_list(_coconut_case_origin_1, args):  #84 (line in Coconut source)
            return _E.array(_dimensions(args[0]))  #84 (line in Coconut source)
        _coconut_case_origin_2 = _coconut_sentinel  #85 (line in Coconut source)
        found = next(  #86 (line in Coconut source)
            (encoder for cls, encoder in _ENCODERS if _is_kind_of(_coconut_case_origin_2, cls)), None)  #87 (line in Coconut source)
        return (error(  #89 (line in Coconut source)
            f"no encoder for {getattr(_coconut_case_origin_2, '__name__', _coconut_case_origin_2)!r}: give it an __encodeValue__") if  #90 (line in Coconut source)
            found is None else found)  #89 (line in Coconut source)


else:  #79 (line in Coconut source)
    @_coconut_tco  #79 (line in Coconut source)
    @_coconut_match_params('0 origin, args', {"origin": 'T.Any', "args": 'T.Tuple[T.Any, ...]', "return": 'Value[T.Any]'})  #79 (line in Coconut source)
    def _encoder(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #79 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #79 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #79 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #79 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #79 (line in Coconut source)
        if not _coconut_match_check_1:  #81 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("origin" not in _coconut_match_kwargs):  #81 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #81 (line in Coconut source)
                if not _coconut_match_kwargs:  #81 (line in Coconut source)
                    _coconut_match_check_1 = True  #81 (line in Coconut source)
            if _coconut_match_check_1:  #81 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #81 (line in Coconut source)
                if (defines)(origin, "__encodeValue__"):  #81 (line in Coconut source)

                    return _coconut_tail_call_of(method(origin, "__encodeValue__"))()  #82 (line in Coconut source)
                else:  #81 (line in Coconut source)
                    _coconut_match_check_1 = False  #81 (line in Coconut source)

        if not _coconut_match_check_1:  #83 (line in Coconut source)
            if _coconut_match_args_len == 2:  #83 (line in Coconut source)
                if _coconut_match_args[0] == tuple:  #83 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[1]  #83 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list) or _coconut.isinstance(_coconut_match_temp_5, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_5, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_5) == 2) and (_coconut_match_temp_5[0] == TimeOfDay) and (_coconut_match_temp_5[1] == TimeZone):  #83 (line in Coconut source)
                        if not _coconut_match_kwargs:  #83 (line in Coconut source)
                            _coconut_match_check_1 = True  #83 (line in Coconut source)
            if _coconut_match_check_1:  #83 (line in Coconut source)
                if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_5, _coconut.str_like_types)):  #83 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(==tuple, (==TimeOfDay, ==TimeZone))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #83 (line in Coconut source)

                return _E.timetz  #83 (line in Coconut source)

        if not _coconut_match_check_1:  #84 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #84 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)):  #84 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #84 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #84 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_6  #84 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_7  #84 (line in Coconut source)
                if not _coconut_match_kwargs:  #84 (line in Coconut source)
                    _coconut_match_check_1 = True  #84 (line in Coconut source)
            if _coconut_match_check_1:  #84 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #84 (line in Coconut source)
                args = _coconut_match_set_name_args  #84 (line in Coconut source)
                if _is_list(origin, args):  #84 (line in Coconut source)

                    return _coconut_tail_call_of(_E.array)(_dimensions(args[0]))  #84 (line in Coconut source)
                else:  #84 (line in Coconut source)
                    _coconut_match_check_1 = False  #84 (line in Coconut source)

        if not _coconut_match_check_1:  #85 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #85 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("origin" not in _coconut_match_kwargs):  #85 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #85 (line in Coconut source)
                if not _coconut_match_kwargs:  #85 (line in Coconut source)
                    _coconut_match_check_1 = True  #85 (line in Coconut source)
            if _coconut_match_check_1:  #85 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #85 (line in Coconut source)

                found = next(  #86 (line in Coconut source)
                    (encoder for cls, encoder in _ENCODERS if _is_kind_of(origin, cls)), None)  #87 (line in Coconut source)
                if found is None:  #89 (line in Coconut source)
                    return _coconut_tail_call_of(error)(  #89 (line in Coconut source)
                        f"no encoder for {getattr(origin, '__name__', origin)!r}: give it an __encodeValue__")  #90 (line in Coconut source)
                return found  #89 (line in Coconut source)



        if _coconut_match_check_1 is False:  #79 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _encoder', _coconut_match_args, _coconut_match_kwargs)  #79 (line in Coconut source)




def _is_kind_of(tp: T.Any, cls: T.Any) -> bool:  #94 (line in Coconut source)
    return tp is cls or (py_isinstance)(tp, type) and issubclass(tp, cls)  #95 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_kind_of)  #94 (line in Coconut source)


@_coconut_tco  #98 (line in Coconut source)
def _dimensions(tp: T.Any) -> _E.Array[T.Any]:  #98 (line in Coconut source)
    """The array of a list of these."""  #99 (line in Coconut source)
    _coconut_where_origin_0, _coconut_where_args_0 = type_parts(tp)  #103 (line in Coconut source)
    _coconut_where_is_nested_0 = not (defines)(_coconut_where_origin_0, "__encodeValue__") and _is_list(_coconut_where_origin_0, _coconut_where_args_0)  #104 (line in Coconut source)


    # Types from values:


    return _coconut_tail_call_of(_E.dimension)(  #100 (line in Coconut source)
        _dimensions(_coconut_where_args_0[0]) if _coconut_where_is_nested_0 else _E.element(defaultParam(tp)))  #101 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_dimensions)  #98 (line in Coconut source)


if TYPE_CHECKING:  #110 (line in Coconut source)
    @_coconut_tco  #110 (line in Coconut source)
    def _type_of(x: T.Any) -> T.Any:  #110 (line in Coconut source)
        """The type of a value, or None if it says too little: an empty list, or Nothing."""  #110 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #113 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #114 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, TimeOfDay, 'TimeOfDay', 3)  # type: _coconut_matched_fields  #118 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #113 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_0):  #113 (line in Coconut source)
            return None  #113 (line in Coconut source)
        if _coconut.isinstance(x, Just):  #114 (line in Coconut source)
            _coconut_case_x_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(x))[0]  #114 (line in Coconut source)
            inner = _type_of(_coconut_case_x_0)  #115 (line in Coconut source)
            return None if inner is None else T.cast(T.Any, Maybe)[inner]  #116 (line in Coconut source)
        _coconut_case_x_1 = x  #117 (line in Coconut source)
        if (defines)(_coconut_case_x_1, "__encodeValue__"):  #117 (line in Coconut source)
            return type(_coconut_case_x_1)  #117 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((x,)))  #118 (line in Coconut source)
        _coconut_case_item_10 = x  #118 (line in Coconut source)
        if _coconut.bool():  #118 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_10, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_10, (_coconut.str, _coconut.bytes))  #118 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_10) == 2  #118 (line in Coconut source)
            _coconut_case_item_11 = _coconut_case_item_10[0]  # pyright: ignore[reportGeneralTypeIssues]  #118 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_11, TimeOfDay)  #118 (line in Coconut source)
            _coconut_case_item_12 = _coconut_case_item_10[1]  # pyright: ignore[reportGeneralTypeIssues]  #118 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_12, TimeZone)  #118 (line in Coconut source)
            return T.Tuple[TimeOfDay, TimeZone]  #118 (line in Coconut source)
        _coconut_case_x_2 = _coconut_sentinel  #119 (line in Coconut source)
        if (isinstance)(_coconut_case_x_2, _JSON):  #119 (line in Coconut source)
            return _JSON  #119 (line in Coconut source)
        _coconut_case_x_3 = _coconut_sentinel  #120 (line in Coconut source)
        if (_coconut.isinstance)(_coconut_case_x_3, (str, bytes)):  #120 (line in Coconut source)
            return type(_coconut_case_x_3)  #120 (line in Coconut source)
        _coconut_case_x_4 = _coconut_sentinel  #121 (line in Coconut source)
        if (_coconut.isinstance)(_coconut_case_x_4, list) or type(_coconut_case_x_4) is tuple:  #121 (line in Coconut source)
            return _list_type(_coconut_case_x_4)  #121 (line in Coconut source)
        _coconut_case_x_5 = _coconut_sentinel  #122 (line in Coconut source)
        return type(_coconut_case_x_5)  #122 (line in Coconut source)


else:  #110 (line in Coconut source)
    @_coconut_tco  #110 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'T.Any'})  #110 (line in Coconut source)
    def _type_of(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #110 (line in Coconut source)
        """The type of a value, or None if it says too little: an empty list, or Nothing."""  #110 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #110 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #110 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #110 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #110 (line in Coconut source)
        if not _coconut_match_check_2:  #113 (line in Coconut source)
            if _coconut_match_args_len == 1:  #113 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #113 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #113 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #113 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #113 (line in Coconut source)
                        if not _coconut_match_kwargs:  #113 (line in Coconut source)
                            _coconut_match_check_2 = True  #113 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_9 is None:  #113 (line in Coconut source)
                        _coconut_match_check_2 = None  #113 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_8, Nothing, 'Nothing', 0, ())  #113 (line in Coconut source)
            if _coconut_match_check_2:  #113 (line in Coconut source)

                return None  #113 (line in Coconut source)

        if not _coconut_match_check_2:  #114 (line in Coconut source)
            if _coconut_match_args_len == 1:  #114 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0]  #114 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #114 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_10, Just, 'Just', 1)  # type: _coconut_matched_fields  #114 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #114 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_11[0]  #114 (line in Coconut source)
                        if not _coconut_match_kwargs:  #114 (line in Coconut source)
                            _coconut_match_check_2 = True  #114 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_11 is None:  #114 (line in Coconut source)
                        _coconut_match_check_2 = None  #114 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_10, Just, 'Just', 1, ())  #114 (line in Coconut source)
            if _coconut_match_check_2:  #114 (line in Coconut source)
                x = _coconut_match_set_name_x  #114 (line in Coconut source)

                inner = _type_of(x)  #115 (line in Coconut source)
                return None if inner is None else T.cast(T.Any, Maybe)[inner]  #116 (line in Coconut source)

        if not _coconut_match_check_2:  #117 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #117 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #117 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #117 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_12  #117 (line in Coconut source)
                if not _coconut_match_kwargs:  #117 (line in Coconut source)
                    _coconut_match_check_2 = True  #117 (line in Coconut source)
            if _coconut_match_check_2:  #117 (line in Coconut source)
                x = _coconut_match_set_name_x  #117 (line in Coconut source)
                if (defines)(x, "__encodeValue__"):  #117 (line in Coconut source)

                    return type(x)  #117 (line in Coconut source)
                else:  #117 (line in Coconut source)
                    _coconut_match_check_2 = False  #117 (line in Coconut source)

        if not _coconut_match_check_2:  #118 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #118 (line in Coconut source)
            if _coconut_match_args_len == 1:  #118 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[0]  #118 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_13, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_13, _coconut.list) or _coconut.isinstance(_coconut_match_temp_13, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_13, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_13) == 2):  #118 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_temp_13[0]  #118 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_temp_13[1]  #118 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_temp_14, TimeOfDay if TYPE_CHECKING or _coconut_type(TimeOfDay) is _coconut_type else _coconut_checkable(TimeOfDay))) and (_coconut.isinstance(_coconut_match_temp_15, TimeZone if TYPE_CHECKING or _coconut_type(TimeZone) is _coconut_type else _coconut_checkable(TimeZone))):  #118 (line in Coconut source)
                        _coconut_match_temp_16 = _coconut_match_fields(_coconut_match_temp_14, TimeOfDay, 'TimeOfDay', 3)  # type: _coconut_matched_fields  #118 (line in Coconut source)
                        _coconut_match_temp_17 = _coconut_match_fields(_coconut_match_temp_15, TimeZone, 'TimeZone', 0, star=True)  #118 (line in Coconut source)
                        if (_coconut_match_temp_16 is not None) and (_coconut_match_temp_17 is not None):  #118 (line in Coconut source)
                            if not _coconut_match_kwargs:  #118 (line in Coconut source)
                                _coconut_match_check_2 = True  #118 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_16 is None:  #118 (line in Coconut source)
                            _coconut_match_check_2 = None  #118 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_14, TimeOfDay, 'TimeOfDay', 3, ())  #118 (line in Coconut source)
            if _coconut_match_check_2:  #118 (line in Coconut source)
                if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_13, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_13, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_13, _coconut.str_like_types)):  #118 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((TimeOfDay(_, _, _), TimeZone(*_)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #118 (line in Coconut source)

                return T.Tuple[TimeOfDay, TimeZone]  #118 (line in Coconut source)

        if not _coconut_match_check_2:  #119 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #119 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #119 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #119 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_18  #119 (line in Coconut source)
                if not _coconut_match_kwargs:  #119 (line in Coconut source)
                    _coconut_match_check_2 = True  #119 (line in Coconut source)
            if _coconut_match_check_2:  #119 (line in Coconut source)
                x = _coconut_match_set_name_x  #119 (line in Coconut source)
                if (isinstance)(x, _JSON):  #119 (line in Coconut source)

                    return _JSON  #119 (line in Coconut source)
                else:  #119 (line in Coconut source)
                    _coconut_match_check_2 = False  #119 (line in Coconut source)

        if not _coconut_match_check_2:  #120 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #120 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #120 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #120 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_19  #120 (line in Coconut source)
                if not _coconut_match_kwargs:  #120 (line in Coconut source)
                    _coconut_match_check_2 = True  #120 (line in Coconut source)
            if _coconut_match_check_2:  #120 (line in Coconut source)
                x = _coconut_match_set_name_x  #120 (line in Coconut source)
                if (_coconut.isinstance)(x, (str, bytes)):  #120 (line in Coconut source)

                    return type(x)  #120 (line in Coconut source)
                else:  #120 (line in Coconut source)
                    _coconut_match_check_2 = False  #120 (line in Coconut source)

        if not _coconut_match_check_2:  #121 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #121 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #121 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #121 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_20  #121 (line in Coconut source)
                if not _coconut_match_kwargs:  #121 (line in Coconut source)
                    _coconut_match_check_2 = True  #121 (line in Coconut source)
            if _coconut_match_check_2:  #121 (line in Coconut source)
                x = _coconut_match_set_name_x  #121 (line in Coconut source)
                if (_coconut.isinstance)(x, list) or type(x) is tuple:  #121 (line in Coconut source)

                    return _coconut_tail_call_of(_list_type)(x)  #121 (line in Coconut source)
                else:  #121 (line in Coconut source)
                    _coconut_match_check_2 = False  #121 (line in Coconut source)

        if not _coconut_match_check_2:  #122 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #122 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #122 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #122 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_21  #122 (line in Coconut source)
                if not _coconut_match_kwargs:  #122 (line in Coconut source)
                    _coconut_match_check_2 = True  #122 (line in Coconut source)
            if _coconut_match_check_2:  #122 (line in Coconut source)
                x = _coconut_match_set_name_x  #122 (line in Coconut source)

                return type(x)  #122 (line in Coconut source)



        if not _coconut_match_check_2:  #110 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _type_of', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_0)  #110 (line in Coconut source)




def _list_type(xs: _coconut.typing.Sequence[T.Any]) -> T.Any:  #125 (line in Coconut source)
    found = [tp for tp in map(_type_of, xs) if tp is not None]  #126 (line in Coconut source)
    if not found:  #127 (line in Coconut source)
        return None  #128 (line in Coconut source)
    # (one int among floats is a float, too)
    tp = float if _coconut.frozenset([*found]) == _coconut.frozenset([int, float]) else found[0]  #130 (line in Coconut source)
    is_nullable = any(((isinstance)(x, (Nothing, Just)) for x in xs))  #131 (line in Coconut source)
    return T.List[  #132 (line in Coconut source)
        T.cast(T.Any, Maybe)[tp] if is_nullable and T.get_origin(tp) is not Maybe else tp]  #133 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_list_type)  #125 (line in Coconut source)


if TYPE_CHECKING:  #137 (line in Coconut source)
    @_coconut_tco  #137 (line in Coconut source)
    def _literal(x: T.Any) -> str:  #137 (line in Coconut source)
        """What's left of a value without a type, as it's written in SQL."""  #137 (line in Coconut source)

        _coconut_case_fields_3 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #140 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #141 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #140 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_1):  #140 (line in Coconut source)
            return "NULL"  #140 (line in Coconut source)
        if _coconut.isinstance(x, Just):  #141 (line in Coconut source)
            _coconut_case_x_6 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(x))[0]  #141 (line in Coconut source)
            return _literal(_coconut_case_x_6)  #141 (line in Coconut source)
        xs = x  #142 (line in Coconut source)
        return "{" + ",".join(map(_literal, xs)) + "}"  #142 (line in Coconut source)


else:  #137 (line in Coconut source)
    @_coconut_tco  #137 (line in Coconut source)
    @_coconut_match_params('1 x', {"x": 'T.Any', "return": 'str'})  #137 (line in Coconut source)
    def _literal(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #137 (line in Coconut source)
        """What's left of a value without a type, as it's written in SQL."""  #137 (line in Coconut source)
        while True:  #137 (line in Coconut source)

            _coconut_match_check_3 = False  # type: _coconut.bool  #137 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #137 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #137 (line in Coconut source)
            if not _coconut_match_check_3:  #140 (line in Coconut source)
                if _coconut_match_args_len == 1:  #140 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_args[0]  #140 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_22, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #140 (line in Coconut source)
                        _coconut_match_temp_23 = _coconut_match_fields(_coconut_match_temp_22, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #140 (line in Coconut source)
                        if _coconut_match_temp_23 is not None:  #140 (line in Coconut source)
                            if not _coconut_match_kwargs:  #140 (line in Coconut source)
                                _coconut_match_check_3 = True  #140 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_23 is None:  #140 (line in Coconut source)
                            _coconut_match_check_3 = None  #140 (line in Coconut source)
                            _coconut_match_left_out_1 = (_coconut_match_temp_22, Nothing, 'Nothing', 0, ())  #140 (line in Coconut source)
                if _coconut_match_check_3:  #140 (line in Coconut source)

                    return "NULL"  #140 (line in Coconut source)

            if not _coconut_match_check_3:  #141 (line in Coconut source)
                if _coconut_match_args_len == 1:  #141 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_args[0]  #141 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_24, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #141 (line in Coconut source)
                        _coconut_match_temp_25 = _coconut_match_fields(_coconut_match_temp_24, Just, 'Just', 1)  # type: _coconut_matched_fields  #141 (line in Coconut source)
                        if _coconut_match_temp_25 is not None:  #141 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_25[0]  #141 (line in Coconut source)
                            if not _coconut_match_kwargs:  #141 (line in Coconut source)
                                _coconut_match_check_3 = True  #141 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_25 is None:  #141 (line in Coconut source)
                            _coconut_match_check_3 = None  #141 (line in Coconut source)
                            _coconut_match_left_out_1 = (_coconut_match_temp_24, Just, 'Just', 1, ())  #141 (line in Coconut source)
                if _coconut_match_check_3:  #141 (line in Coconut source)
                    x = _coconut_match_set_name_x  #141 (line in Coconut source)

                    try:  #141 (line in Coconut source)
                        _coconut_tre_check_0 = _literal is _coconut_recursive_func_0  #141 (line in Coconut source)
                    except _coconut.NameError:  #141 (line in Coconut source)
                        _coconut_tre_check_0 = False  #141 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #141 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = (x,), {}  #141 (line in Coconut source)
                        continue  #141 (line in Coconut source)
                    else:  #141 (line in Coconut source)
                        return _coconut_tail_call_of(_literal)(x)  #141 (line in Coconut source)


            if not _coconut_match_check_3:  #142 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("xs" in _coconut_match_kwargs)):  #142 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("xs")  #142 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_26  #142 (line in Coconut source)
                    if not _coconut_match_kwargs:  #142 (line in Coconut source)
                        _coconut_match_check_3 = True  #142 (line in Coconut source)
                if _coconut_match_check_3:  #142 (line in Coconut source)
                    xs = _coconut_match_set_name_xs  #142 (line in Coconut source)

                    return "{" + ",".join(map(_literal, xs)) + "}"  #142 (line in Coconut source)



            if not _coconut_match_check_3:  #137 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _literal', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_3 is None and _coconut_match_left_out_1)  #137 (line in Coconut source)
            return None  #137 (line in Coconut source)

    _coconut_recursive_func_0 = _literal  #137 (line in Coconut source)



@_coconut_tco  #145 (line in Coconut source)
def encoderOf(x: T.Any) -> NullableOrNot[Value[T.Any]]:  #145 (line in Coconut source)
    """
    The encoder that fits a value. (Haskell knows its type; here it's found
    out. The server works out what an empty list or a Nothing are)
    """  #149 (line in Coconut source)
    if x is None:  #150 (line in Coconut source)
        raise TypeError(  #151 (line in Coconut source)
            "NULL is Nothing(), not None, and other values that can be NULL are Just(x)")  #152 (line in Coconut source)
    tp = _type_of(x)  #154 (line in Coconut source)
    if tp is not None:  #155 (line in Coconut source)
        return _coconut_tail_call_of(defaultParam)(tp)  #156 (line in Coconut source)
    if (isinstance)(x, Nothing):  #158 (line in Coconut source)
        return _coconut_tail_call_of(Nullable)(_E.unknown)  #158 (line in Coconut source)
    if (isinstance)(x, Just):  #159 (line in Coconut source)
        return _coconut_tail_call_of(Nullable)(_untyped)  #159 (line in Coconut source)
    return _coconut_tail_call_of(NonNullable)(_untyped)  #160 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encoderOf)  #145 (line in Coconut source)


_untyped: Value[T.Any] = _E.unknown.__contramap__(lambda x: _literal(x).encode())  #164 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #164 (line in Coconut source)


__all__ = ["defaultParam", "valueEncoder", "encoderOf"]  #167 (line in Coconut source)
