#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x14becd0e

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../../prelude-source/Database/PostgreSQL/Simple/Time/Implementation.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Database.PostgreSQL.Simple.Time.Implementation: the text that times are, in
the ISO datestyle, such as 2020-01-02 03:04:05.678+01.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__))))))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-4])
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



import re as _re  #6 (line in Coconut source)
if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #7 (line in Coconut source)
from fractions import Fraction as _Fraction  #8 (line in Coconut source)

from prelude.base.deriving import Ord  #10 (line in Coconut source)
from prelude.base.deriving import deriving  #10 (line in Coconut source)
from prelude.base.show import showsPrec  #11 (line in Coconut source)
from prelude.base.types import Either  #12 (line in Coconut source)
from prelude.base.types import Left  #12 (line in Coconut source)
from prelude.base.types import Right  #12 (line in Coconut source)
from prelude.base.types import maybe  #12 (line in Coconut source)
from prelude.Data.Time import Day  #13 (line in Coconut source)
from prelude.Data.Time import LocalTime  #13 (line in Coconut source)
from prelude.Data.Time import NominalDiffTime  #13 (line in Coconut source)
from prelude.Data.Time import TimeOfDay  #13 (line in Coconut source)
from prelude.Data.Time import TimeZone  #13 (line in Coconut source)
from prelude.Data.Time import UTCTime  #13 (line in Coconut source)
from prelude.Data.Time import ZonedTime  #13 (line in Coconut source)
from prelude.Data.Time import addDays  #13 (line in Coconut source)
from prelude.Data.Time import fromGregorianValid  #13 (line in Coconut source)
from prelude.Data.Time import minutesToTimeZone  #13 (line in Coconut source)
from prelude.Data.Time import timeOfDayToTime  #13 (line in Coconut source)
from prelude.Data.Time import timeToTimeOfDay  #13 (line in Coconut source)
from prelude.Data.Time import toGregorian  #13 (line in Coconut source)
from prelude.Data.Time.LocalTime import CalendarDiffTime  #28 (line in Coconut source)
from prelude.Data.Time.Format.ISO8601 import iso8601ParseM  #29 (line in Coconut source)
from prelude.Data.Time.Format.ISO8601 import iso8601Show  #29 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #33 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #43 (line in Coconut source)
if TYPE_CHECKING: _coconut_union_type_Unbounded: 'Unbounded[_coconut.typing.Any]'  #33 (line in Coconut source)
@deriving(Ord)  #32 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('Unbounded'))  #33 (line in Coconut source)
class _coconut_union_Unbounded(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_A_0]):  #33 (line in Coconut source)
    """
    data Unbounded a = NegInfinity | Finite a | PosInfinity
    -- a time in the database, which can be -infinity or infinity too
    """  #37 (line in Coconut source)
    __slots__ = ()  #33 (line in Coconut source)
    if TYPE_CHECKING:  #33 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_Unbounded[_coconut.typing.Any]], ...]]'  #33 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Unbounded[_coconut.typing.Any]]]'  #33 (line in Coconut source)
    else:  #33 (line in Coconut source)
        _coconut_union_variants = ('NegInfinity', 'Finite', 'PosInfinity')  #33 (line in Coconut source)

    if TYPE_CHECKING:  #43 (line in Coconut source)
        def __fmap__(self: _coconut.typing.Union[NegInfinity[_coconut_typevar_A_0], Finite[_coconut_typevar_A_0], PosInfinity[_coconut_typevar_A_0]], func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_0]) -> Unbounded[_coconut_typevar_B_0]:  # pyright: ignore[reportGeneralTypeIssues]  #43 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #43 (line in Coconut source)
                if _coconut.isinstance(self, Finite) or _coconut.isinstance(self, NegInfinity) or _coconut.isinstance(self, PosInfinity):  #43 (line in Coconut source)
                    pass  #43 (line in Coconut source)
                else:  #43 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #43 (line in Coconut source)
            if _coconut.isinstance(self, Finite):  #45 (line in Coconut source)
                time = self.time  #45 (line in Coconut source)
                return Finite(func(time))  #45 (line in Coconut source)
            if _coconut.isinstance(self, NegInfinity):  #46 (line in Coconut source)
                return NegInfinity()  #46 (line in Coconut source)
            if _coconut.isinstance(self, PosInfinity):  #47 (line in Coconut source)
                return PosInfinity()  #47 (line in Coconut source)

            raise _coconut.NotImplementedError  #43 (line in Coconut source)
    else:  #43 (line in Coconut source)
        @_coconut_match_params('1 self, func')  #43 (line in Coconut source)
        def __fmap__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #43 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #43 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #43 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #43 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #43 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #43 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #43 (line in Coconut source)
            if not _coconut_match_check_0:  #45 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #45 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #45 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #45 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #45 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_0, Finite):  #45 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_data_fields(_coconut_match_temp_0, Finite, 'Finite', 1)  #45 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_1  #45 (line in Coconut source)
                        if _coconut_match_temp_2 is not None:  #45 (line in Coconut source)
                            _coconut_match_set_name_time = _coconut_match_temp_2[0]  #45 (line in Coconut source)
                            if not _coconut_match_kwargs:  #45 (line in Coconut source)
                                _coconut_match_check_0 = True  #45 (line in Coconut source)
                if _coconut_match_check_0:  #45 (line in Coconut source)
                    time = _coconut_match_set_name_time  #45 (line in Coconut source)
                    func = _coconut_match_set_name_func  #45 (line in Coconut source)

                    return Finite(func(time))  #45 (line in Coconut source)

            if not _coconut_match_check_0:  #46 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #46 (line in Coconut source)
                if _coconut_match_args_len == 2:  #46 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[0]  #46 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_3, NegInfinity):  #46 (line in Coconut source)
                        _coconut_match_temp_4 = _coconut_match_data_fields(_coconut_match_temp_3, NegInfinity, 'NegInfinity', 0)  #46 (line in Coconut source)
                        if _coconut_match_temp_4 is not None:  #46 (line in Coconut source)
                            if not _coconut_match_kwargs:  #46 (line in Coconut source)
                                _coconut_match_check_0 = True  #46 (line in Coconut source)
                if _coconut_match_check_0:  #46 (line in Coconut source)

                    return NegInfinity()  #46 (line in Coconut source)

            if not _coconut_match_check_0:  #47 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #47 (line in Coconut source)
                if _coconut_match_args_len == 2:  #47 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[0]  #47 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_5, PosInfinity):  #47 (line in Coconut source)
                        _coconut_match_temp_6 = _coconut_match_data_fields(_coconut_match_temp_5, PosInfinity, 'PosInfinity', 0)  #47 (line in Coconut source)
                        if _coconut_match_temp_6 is not None:  #47 (line in Coconut source)
                            if not _coconut_match_kwargs:  #47 (line in Coconut source)
                                _coconut_match_check_0 = True  #47 (line in Coconut source)
                if _coconut_match_check_0:  #47 (line in Coconut source)

                    return PosInfinity()  #47 (line in Coconut source)


            if _coconut_match_check_0 is False:  #43 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __fmap__[B]', _coconut_match_args, _coconut_match_kwargs)  #43 (line in Coconut source)




    if TYPE_CHECKING:  #49 (line in Coconut source)
        @_coconut_tco  #49 (line in Coconut source)
        def __showsPrec__(self: _coconut.typing.Union[NegInfinity[_coconut_typevar_A_0], Finite[_coconut_typevar_A_0], PosInfinity[_coconut_typevar_A_0]], d: int) -> (_coconut.typing.Callable[[str], str]):  # pyright: ignore[reportGeneralTypeIssues]  #49 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #49 (line in Coconut source)
                if _coconut.isinstance(self, Finite) or _coconut.isinstance(self, NegInfinity) or _coconut.isinstance(self, PosInfinity):  #49 (line in Coconut source)
                    pass  #49 (line in Coconut source)
                else:  #49 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #49 (line in Coconut source)
            if _coconut.isinstance(self, Finite):  #51 (line in Coconut source)
                time = self.time  #51 (line in Coconut source)
                return showsPrec(d, time)  #51 (line in Coconut source)
            if _coconut.isinstance(self, NegInfinity):  #52 (line in Coconut source)
                return (_coconut_left_section(_coconut.operator.add, "-infinity"))  #52 (line in Coconut source)
            if _coconut.isinstance(self, PosInfinity):  #53 (line in Coconut source)
                return (_coconut_left_section(_coconut.operator.add, "infinity"))  #53 (line in Coconut source)


            raise _coconut.NotImplementedError  #49 (line in Coconut source)
    else:  #49 (line in Coconut source)
        @_coconut_tco  #49 (line in Coconut source)
        @_coconut_match_params('1 self, d', {"d": 'int', "return": '(_coconut.typing.Callable[[str], str])'}, classdict=_coconut.locals())  #49 (line in Coconut source)
        def __showsPrec__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #49 (line in Coconut source)

            _coconut_match_check_1 = False  # type: _coconut.bool  #49 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #49 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #49 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #49 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #49 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #49 (line in Coconut source)
            if not _coconut_match_check_1:  #51 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #51 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("d" in _coconut_match_kwargs)):  #51 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[0]  #51 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("d")  #51 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_7, Finite):  #51 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_data_fields(_coconut_match_temp_7, Finite, 'Finite', 1)  #51 (line in Coconut source)
                        _coconut_match_set_name_d = _coconut_match_temp_8  #51 (line in Coconut source)
                        if _coconut_match_temp_9 is not None:  #51 (line in Coconut source)
                            _coconut_match_set_name_time = _coconut_match_temp_9[0]  #51 (line in Coconut source)
                            if not _coconut_match_kwargs:  #51 (line in Coconut source)
                                _coconut_match_check_1 = True  #51 (line in Coconut source)
                if _coconut_match_check_1:  #51 (line in Coconut source)
                    time = _coconut_match_set_name_time  #51 (line in Coconut source)
                    d = _coconut_match_set_name_d  #51 (line in Coconut source)

                    return _coconut_tail_call_of(showsPrec)(d, time)  #51 (line in Coconut source)

            if not _coconut_match_check_1:  #52 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #52 (line in Coconut source)
                if _coconut_match_args_len == 2:  #52 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[0]  #52 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_10, NegInfinity):  #52 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut_match_data_fields(_coconut_match_temp_10, NegInfinity, 'NegInfinity', 0)  #52 (line in Coconut source)
                        if _coconut_match_temp_11 is not None:  #52 (line in Coconut source)
                            if not _coconut_match_kwargs:  #52 (line in Coconut source)
                                _coconut_match_check_1 = True  #52 (line in Coconut source)
                if _coconut_match_check_1:  #52 (line in Coconut source)

                    return (_coconut_left_section(_coconut.operator.add, "-infinity"))  #52 (line in Coconut source)

            if not _coconut_match_check_1:  #53 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #53 (line in Coconut source)
                if _coconut_match_args_len == 2:  #53 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[0]  #53 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_12, PosInfinity):  #53 (line in Coconut source)
                        _coconut_match_temp_13 = _coconut_match_data_fields(_coconut_match_temp_12, PosInfinity, 'PosInfinity', 0)  #53 (line in Coconut source)
                        if _coconut_match_temp_13 is not None:  #53 (line in Coconut source)
                            if not _coconut_match_kwargs:  #53 (line in Coconut source)
                                _coconut_match_check_1 = True  #53 (line in Coconut source)
                if _coconut_match_check_1:  #53 (line in Coconut source)

                    return (_coconut_left_section(_coconut.operator.add, "infinity"))  #53 (line in Coconut source)



            if _coconut_match_check_1 is False:  #49 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __showsPrec__', _coconut_match_args, _coconut_match_kwargs)  #49 (line in Coconut source)




    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #33 (line in Coconut source)
class NegInfinity(_coconut_union_Unbounded[_coconut_typevar_A_0], _coconut.collections.namedtuple("NegInfinity", ()), _coconut.union_variant):  #38 (line in Coconut source)
    __slots__ = ()  #38 (line in Coconut source)
    _coconut_is_data = True  #38 (line in Coconut source)
    __match_args__ = ()  #38 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #38 (line in Coconut source)
    def __eq__(self, other):  #38 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #38 (line in Coconut source)
    def __hash__(self):  #38 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #38 (line in Coconut source)
    if not TYPE_CHECKING:  #38 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #38 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #38 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #38 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #38 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #38 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #38 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #38 (line in Coconut source)

if TYPE_CHECKING:  #39 (line in Coconut source)
    class _coconut_data_fields_Finite(_coconut.typing.Tuple['_coconut_typevar_A_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #39 (line in Coconut source)
        __match_args__ = ('time',)  #39 (line in Coconut source)
        def __new__(cls, time: '_coconut_typevar_A_0'):  #39 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #39 (line in Coconut source)
        @_coconut.property  #39 (line in Coconut source)
        def time(self) -> '_coconut_typevar_A_0':  #39 (line in Coconut source)
            raise _coconut.NotImplementedError()  #39 (line in Coconut source)
else:  #39 (line in Coconut source)
    class _coconut_data_fields_Finite(_coconut.NamedTuple("Finite", [("time", '_coconut_typevar_A_0')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #39 (line in Coconut source)
        __slots__ = ()  #39 (line in Coconut source)
class Finite(_coconut_union_Unbounded[_coconut_typevar_A_0], _coconut_data_fields_Finite[_coconut_typevar_A_0], _coconut.union_variant):  #39 (line in Coconut source)
    __slots__ = ()  #39 (line in Coconut source)
    _coconut_is_data = True  #39 (line in Coconut source)
    __match_args__ = ('time',)  #39 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #39 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #39 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #39 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #39 (line in Coconut source)
    def __eq__(self, other):  #39 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #39 (line in Coconut source)
    def __hash__(self):  #39 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #39 (line in Coconut source)
    if not TYPE_CHECKING:  #39 (line in Coconut source)
        time: _coconut_typevar_A_0  #39 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #39 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #39 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #39 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #39 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #39 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #39 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (time,) = _coconut.data_field_getters(1)  #39 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #39 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('time',))  #39 (line in Coconut source)
class PosInfinity(_coconut_union_Unbounded[_coconut_typevar_A_0], _coconut.collections.namedtuple("PosInfinity", ()), _coconut.union_variant):  #40 (line in Coconut source)
    __slots__ = ()  #40 (line in Coconut source)
    _coconut_is_data = True  #40 (line in Coconut source)
    __match_args__ = ()  #40 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #40 (line in Coconut source)
    def __eq__(self, other):  #40 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #40 (line in Coconut source)
    def __hash__(self):  #40 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #40 (line in Coconut source)
    if not TYPE_CHECKING:  #40 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #40 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #40 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #40 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #40 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #40 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #40 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #40 (line in Coconut source)


if TYPE_CHECKING:  #33 (line in Coconut source)
    Unbounded: _coconut.typing.TypeAlias = _coconut.typing.Union[NegInfinity[_coconut_typevar_A_0], Finite[_coconut_typevar_A_0], PosInfinity[_coconut_typevar_A_0]]  #33 (line in Coconut source)
else:  #33 (line in Coconut source)
    _coconut_union_Unbounded.__union_variants__ = (NegInfinity, Finite, PosInfinity)  #33 (line in Coconut source)
    _coconut_union_Unbounded.__union__ = _coconut_union_Unbounded  #33 (line in Coconut source)
    Unbounded = _coconut_union_Unbounded  #33 (line in Coconut source)

if TYPE_CHECKING:  #56 (line in Coconut source)
    LocalTimestamp = _coconut.TypeAliasType("LocalTimestamp", 'Unbounded[LocalTime]')  # type: _coconut.typing.TypeAlias  #56 (line in Coconut source)
else:  #56 (line in Coconut source)
    LocalTimestamp = _coconut_type_alias('LocalTimestamp', 'Unbounded[LocalTime]', _coconut.globals())  #56 (line in Coconut source)

if TYPE_CHECKING:  #57 (line in Coconut source)
    UTCTimestamp = _coconut.TypeAliasType("UTCTimestamp", 'Unbounded[UTCTime]')  # type: _coconut.typing.TypeAlias  #57 (line in Coconut source)
else:  #57 (line in Coconut source)
    UTCTimestamp = _coconut_type_alias('UTCTimestamp', 'Unbounded[UTCTime]', _coconut.globals())  #57 (line in Coconut source)

if TYPE_CHECKING:  #58 (line in Coconut source)
    ZonedTimestamp = _coconut.TypeAliasType("ZonedTimestamp", 'Unbounded[ZonedTime]')  # type: _coconut.typing.TypeAlias  #58 (line in Coconut source)
else:  #58 (line in Coconut source)
    ZonedTimestamp = _coconut_type_alias('ZonedTimestamp', 'Unbounded[ZonedTime]', _coconut.globals())  #58 (line in Coconut source)

if TYPE_CHECKING:  #59 (line in Coconut source)
    Date = _coconut.TypeAliasType("Date", 'Unbounded[Day]')  # type: _coconut.typing.TypeAlias  #59 (line in Coconut source)
else:  #59 (line in Coconut source)
    Date = _coconut_type_alias('Date', 'Unbounded[Day]', _coconut.globals())  #59 (line in Coconut source)



# Reading:


if TYPE_CHECKING:  #65 (line in Coconut source)
    _Match = _coconut.TypeAliasType("_Match", 'T.Match[str]')  # type: _coconut.typing.TypeAlias  #65 (line in Coconut source)
else:  #65 (line in Coconut source)
    _Match = _coconut_type_alias('_Match', 'T.Match[str]', _coconut.globals())  #65 (line in Coconut source)


_DAY = r"(?P<y>\d{4,})-(?P<mo>\d\d)-(?P<d>\d\d)"  #67 (line in Coconut source)
_TIME = r"(?P<h>\d\d):(?P<mi>\d\d)(?::(?P<s>\d\d(?:\.\d+)?))?"  #68 (line in Coconut source)
_ZONE = r"(?P<zone>Z|[-+]\d\d(?::\d\d(?::\d\d)?)?)"  #69 (line in Coconut source)

_DAY_ONLY = _re.compile(_DAY)  #71 (line in Coconut source)
_TIME_ONLY = _re.compile(_TIME)  #72 (line in Coconut source)
_LOCAL = _re.compile(_DAY + "[ T]" + _TIME)  #73 (line in Coconut source)
_WITH_ZONE = _re.compile(_DAY + "[ T]" + _TIME + _ZONE)  #74 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #77 (line in Coconut source)

def _parsed(pattern: T.Pattern[str], make: _coconut.typing.Callable[[_Match], _coconut_typevar_A_1]) -> (_coconut.typing.Callable[[bytes], Either[str, _coconut_typevar_A_1]]):  #77 (line in Coconut source)
    """A parser of a whole text, given how to make something of what a pattern finds."""  #78 (line in Coconut source)

    @_coconut_tco  #80 (line in Coconut source)
    def parse(text: bytes) -> Either[str, _coconut_typevar_A_1]:  #80 (line in Coconut source)
        found = pattern.fullmatch(text.decode("ascii", "replace"))  #81 (line in Coconut source)
        if found is None:  #82 (line in Coconut source)
            return _coconut_tail_call_of(Left)(f"can't be read: {text!r}")  #83 (line in Coconut source)
        try:  #84 (line in Coconut source)
            return Right(make(found))  #85 (line in Coconut source)
        except ValueError as err:  #86 (line in Coconut source)
            return _coconut_tail_call_of(Left)(str(err))  #87 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(parse, None, lambda: {"bytes": lambda: bytes, "Either": lambda: Either, "str": lambda: str, "_coconut_typevar_A_1": lambda: _coconut_typevar_A_1})  #80 (line in Coconut source)


    return parse  #89 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parsed)  #77 (line in Coconut source)


@_coconut_tco  #92 (line in Coconut source)
def _day(found: _Match) -> Day:  #92 (line in Coconut source)
    day = fromGregorianValid(int(found["y"]), int(found["mo"]), int(found["d"]))  #93 (line in Coconut source)
    if (__coconut_none_coalesce_0__ := maybe(None, ident, day)) is None:  #94 (line in Coconut source)
        return _coconut_tail_call_of(_invalid)("invalid date")  #94 (line in Coconut source)
    return __coconut_none_coalesce_0__  #94 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_day)  #92 (line in Coconut source)


def _invalid(msg: str) -> T.Any:  #97 (line in Coconut source)
    raise ValueError(msg)  #98 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_invalid)  #97 (line in Coconut source)


@_coconut_tco  #101 (line in Coconut source)
def _time_of_day(found: _Match) -> TimeOfDay:  #101 (line in Coconut source)
    h, m, s = int(found["h"]), int(found["mi"]), _Fraction((0 if (__coconut_none_coalesce_1__ := found["s"]) is None else __coconut_none_coalesce_1__))  #102 (line in Coconut source)
    if h == 24 and m == s == 0 or h < 24 and m < 60 and s <= 61:  #103 (line in Coconut source)
        return _coconut_tail_call_of(TimeOfDay)(h, m, s)  #104 (line in Coconut source)
    raise ValueError("invalid time")  #105 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_time_of_day)  #101 (line in Coconut source)


@_coconut_tco  #108 (line in Coconut source)
def _local(found: _Match) -> LocalTime:  #108 (line in Coconut source)
    return _coconut_tail_call_of(LocalTime)(_day(found), _time_of_day(found))  #108 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_local)  #108 (line in Coconut source)


def _offset(found: _Match) -> int:  #111 (line in Coconut source)
    """A time zone's difference from UTC, in seconds."""  #112 (line in Coconut source)
    zone = found["zone"]  #113 (line in Coconut source)
    if zone == "Z":  #114 (line in Coconut source)
        return 0  #115 (line in Coconut source)
    h, m, s, *_ = [*map(int, zone[1:].split(":")), 0, 0]  #116 (line in Coconut source)
    if h > 23 or m >= 60 or s >= 60:  #117 (line in Coconut source)
        raise ValueError("invalid time zone offset")  #118 (line in Coconut source)
    return (h * 3600 + m * 60 + s) * (-1 if zone.startswith("-") else 1)  #119 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_offset)  #111 (line in Coconut source)


@_coconut_tco  #122 (line in Coconut source)
def _utc(found: _Match) -> UTCTime:  #122 (line in Coconut source)
    day, tod = _local(found)  #123 (line in Coconut source)
    days, tod2 = localToUTCTimeOfDayHMS(_offset(found), tod)  #124 (line in Coconut source)
    return _coconut_tail_call_of(UTCTime)(addDays(days, day), timeOfDayToTime(tod2))  #125 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_utc)  #122 (line in Coconut source)


def localToUTCTimeOfDayHMS(offset: int, tod: TimeOfDay) -> (_coconut.typing.Tuple[int, TimeOfDay]):  #128 (line in Coconut source)
    """
    localToUTCTimeOfDayHMS :: TimeZoneHMS -> TimeOfDay -> (Integer, TimeOfDay)
    -- the time that it is in UTC, given an offset in seconds, and the days
    --  that it's before or after
    """  #133 (line in Coconut source)
    _coconut_where_m_0, _coconut_where_s_0 = divmod(offset, 60)  #139 (line in Coconut source)
    _coconut_where_carried_0, _coconut_where_seconds_0 = divmod(tod.todSec - _coconut_where_s_0, 60)  #140 (line in Coconut source)
    _coconut_where_days_0, _coconut_where_minutes_0 = divmod(tod.todHour * 60 + tod.todMin - _coconut_where_m_0 + int(_coconut_where_carried_0), 24 * 60)  #141 (line in Coconut source)


    return (  #134 (line in Coconut source)
        (0, tod)  #135 (line in Coconut source)
        if offset == 0  #136 (line in Coconut source)
        else (_coconut_where_days_0, TimeOfDay(_coconut_where_minutes_0 // 60, _coconut_where_minutes_0 % 60, _coconut_where_seconds_0)))  #137 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(localToUTCTimeOfDayHMS)  #128 (line in Coconut source)


@_coconut_tco  #144 (line in Coconut source)
def _zoned(found: _Match) -> ZonedTime:  #144 (line in Coconut source)
    return _coconut_tail_call_of(ZonedTime)(  #144 (line in Coconut source)
        _local(found), minutesToTimeZone(_offset(found) // 60))  #145 (line in Coconut source)


#: parseDay :: ByteString -> Either String Day
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_zoned)  #144 (line in Coconut source)


parseDay: _coconut.typing.Callable[[bytes], Either[str, Day]] = _parsed(_DAY_ONLY, _day)  #150 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #150 (line in Coconut source)

#: parseTimeOfDay :: ByteString -> Either String TimeOfDay
parseTimeOfDay: _coconut.typing.Callable[[bytes], Either[str, TimeOfDay]] = _parsed(_TIME_ONLY, _time_of_day)  #153 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #153 (line in Coconut source)

#: parseLocalTime :: ByteString -> Either String LocalTime
parseLocalTime: _coconut.typing.Callable[[bytes], Either[str, LocalTime]] = _parsed(_LOCAL, _local)  #156 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #156 (line in Coconut source)

#: parseUTCTime :: ByteString -> Either String UTCTime
parseUTCTime: _coconut.typing.Callable[[bytes], Either[str, UTCTime]] = _parsed(_WITH_ZONE, _utc)  #159 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #159 (line in Coconut source)

#: parseZonedTime :: ByteString -> Either String ZonedTime
parseZonedTime: _coconut.typing.Callable[[bytes], Either[str, ZonedTime]] = _parsed(_WITH_ZONE, _zoned)  #162 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #162 (line in Coconut source)


if TYPE_CHECKING:  #165 (line in Coconut source)
    _coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #165 (line in Coconut source)
    @_coconut_tco  #165 (line in Coconut source)
    def parseUnbounded(parse: _coconut.typing.Callable[[bytes], Either[str, _coconut_typevar_A_2]], text: bytes) -> Either[str, Unbounded[_coconut_typevar_A_2]]:  #165 (line in Coconut source)
        """
    getUnbounded :: Parser a -> Parser (Unbounded a)
    """  #165 (line in Coconut source)

        if _coconut.bool():  #170 (line in Coconut source)
            return Right(NegInfinity())  #170 (line in Coconut source)
        if _coconut.bool():  #171 (line in Coconut source)
            return Right(PosInfinity())  #171 (line in Coconut source)
        return parse(text).__fmap__(Finite)  #172 (line in Coconut source)


#: parseDate :: ByteString -> Either String Date
else:  #165 (line in Coconut source)
    @_coconut_tco  #165 (line in Coconut source)
    @_coconut_match_params('0 parse, text', {"text": 'bytes'})  #165 (line in Coconut source)
    def parseUnbounded(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #165 (line in Coconut source)
        """
    getUnbounded :: Parser a -> Parser (Unbounded a)
    """  #165 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #165 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #165 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #165 (line in Coconut source)
        if not _coconut_match_check_2:  #170 (line in Coconut source)
            if _coconut_match_args_len == 2:  #170 (line in Coconut source)
                if _coconut_match_args[1] == b"-infinity":  #170 (line in Coconut source)
                    if not _coconut_match_kwargs:  #170 (line in Coconut source)
                        _coconut_match_check_2 = True  #170 (line in Coconut source)
            if _coconut_match_check_2:  #170 (line in Coconut source)

                return _coconut_tail_call_of(Right)(NegInfinity())  #170 (line in Coconut source)

        if not _coconut_match_check_2:  #171 (line in Coconut source)
            if _coconut_match_args_len == 2:  #171 (line in Coconut source)
                if _coconut_match_args[1] == b"infinity":  #171 (line in Coconut source)
                    if not _coconut_match_kwargs:  #171 (line in Coconut source)
                        _coconut_match_check_2 = True  #171 (line in Coconut source)
            if _coconut_match_check_2:  #171 (line in Coconut source)

                return _coconut_tail_call_of(Right)(PosInfinity())  #171 (line in Coconut source)

        if not _coconut_match_check_2:  #172 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("parse" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("text" in _coconut_match_kwargs)):  #172 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("parse")  #172 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("text")  #172 (line in Coconut source)
                _coconut_match_set_name_parse = _coconut_match_temp_14  #172 (line in Coconut source)
                _coconut_match_set_name_text = _coconut_match_temp_15  #172 (line in Coconut source)
                if not _coconut_match_kwargs:  #172 (line in Coconut source)
                    _coconut_match_check_2 = True  #172 (line in Coconut source)
            if _coconut_match_check_2:  #172 (line in Coconut source)
                parse = _coconut_match_set_name_parse  #172 (line in Coconut source)
                text = _coconut_match_set_name_text  #172 (line in Coconut source)

                return _coconut_tail_call_of(parse(text).__fmap__)(Finite)  #172 (line in Coconut source)




        if _coconut_match_check_2 is False:  #165 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def parseUnbounded[A]', _coconut_match_args, _coconut_match_kwargs)  #165 (line in Coconut source)




parseDate = _coconut_partial(parseUnbounded, parseDay)  #176 (line in Coconut source)

#: parseUTCTimestamp :: ByteString -> Either String UTCTimestamp
parseUTCTimestamp = _coconut_partial(parseUnbounded, parseUTCTime)  #179 (line in Coconut source)

#: parseZonedTimestamp :: ByteString -> Either String ZonedTimestamp
parseZonedTimestamp = _coconut_partial(parseUnbounded, parseZonedTime)  #182 (line in Coconut source)

#: parseLocalTimestamp :: ByteString -> Either String LocalTimestamp
parseLocalTimestamp = _coconut_partial(parseUnbounded, parseLocalTime)  #185 (line in Coconut source)


# (1 year 2 mons -3 days +04:05:06.7)
_PART = _re.compile(  #189 (line in Coconut source)
    r"([-+]?\d+) (year|mon|day)s?(?: |\Z)|([-+]?)(\d+):(\d\d):(\d\d(?:\.\d+)?)\Z")  #190 (line in Coconut source)


def _amount(part: _Match) -> (_coconut.typing.Tuple[int, _Fraction]):  #194 (line in Coconut source)
    """The months and seconds in a part of an interval."""  #195 (line in Coconut source)
    if part[2] is None:  #196 (line in Coconut source)
        seconds = int(part[4]) * 3600 + int(part[5]) * 60 + _Fraction(part[6])  #197 (line in Coconut source)
        return (0, -seconds if part[3] == "-" else seconds)  #198 (line in Coconut source)
    number = int(part[1])  #199 (line in Coconut source)
    return {  #200 (line in Coconut source)
        "year": (12 * number, _Fraction(0)),  #201 (line in Coconut source)
        "mon": (number, _Fraction(0)),  #202 (line in Coconut source)
        "day": (0, _Fraction(86400 * number))  #203 (line in Coconut source)
        }[part[2]]  #204 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_amount)  #194 (line in Coconut source)


@_coconut_tco  #207 (line in Coconut source)
def parseCalendarDiffTime(text: bytes) -> Either[str, CalendarDiffTime]:  #207 (line in Coconut source)
    """
    parseCalendarDiffTime :: ByteString -> Either String CalendarDiffTime
    -- an interval, in the database's usual style, or in iso_8601 (which is
    --  the only one that Haskell's can read)
    """  #212 (line in Coconut source)
    shown = text.decode("ascii", "replace")  #213 (line in Coconut source)
    if shown.startswith("P"):  #214 (line in Coconut source)
        return _coconut_tail_call_of((maybe))(  #215 (line in Coconut source)
            Left(f"not an interval: {text!r}"), Right,  #216 (line in Coconut source)
            iso8601ParseM(CalendarDiffTime, shown))  #215 (line in Coconut source)
    parts = [*_PART.finditer(shown),]  #218 (line in Coconut source)
    if not parts or sum((len(part[0]) for part in parts)) != len(shown):  #219 (line in Coconut source)
        return _coconut_tail_call_of(Left)(f"not an interval: {text!r}")  #220 (line in Coconut source)
    amounts = [*map(_amount, parts),]  #221 (line in Coconut source)
    return _coconut_tail_call_of(Right)(CalendarDiffTime(  #222 (line in Coconut source)
        sum((months for months, _ in amounts)),  #223 (line in Coconut source)
        NominalDiffTime(int(sum((seconds for _, seconds in amounts)) * 10**12))))  #224 (line in Coconut source)


# Writing:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseCalendarDiffTime)  #207 (line in Coconut source)


def dayToBuilder(day: Day) -> bytes:  #231 (line in Coconut source)
    """
    dayToBuilder :: Day -> Builder
    -- a ValueError if it's before the year 1
    """  #235 (line in Coconut source)
    y, m, d = toGregorian(day)  #236 (line in Coconut source)
    if y <= 0:  #237 (line in Coconut source)
        raise ValueError("years BCE not supported")  #238 (line in Coconut source)
    return b"%04d-%02d-%02d" % (y, m, d)  #239 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dayToBuilder)  #231 (line in Coconut source)


def _decimals(picoseconds: int) -> bytes:  #242 (line in Coconut source)
    """A fraction of a second, with only the digits that it needs."""  #243 (line in Coconut source)
    return b"" if picoseconds == 0 else b"." + (b"%012d" % picoseconds).rstrip(b"0")  #244 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_decimals)  #242 (line in Coconut source)


def timeOfDayToBuilder(tod: TimeOfDay) -> bytes:  #247 (line in Coconut source)
    """
    timeOfDayToBuilder :: TimeOfDay -> Builder
    """  #250 (line in Coconut source)
    _coconut_where_whole_0, _coconut_where_rest_0 = divmod(int(tod.todSec * 10**12), 10**12)  #252 (line in Coconut source)


    return b"%02d:%02d:%02d" % (tod.todHour, tod.todMin, _coconut_where_whole_0) + _decimals(_coconut_where_rest_0)  #251 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(timeOfDayToBuilder)  #247 (line in Coconut source)


def timeZoneToBuilder(tz: TimeZone) -> bytes:  #255 (line in Coconut source)
    """
    timeZoneToBuilder :: TimeZone -> Builder
    """  #258 (line in Coconut source)
    _coconut_where_sign_0 = b"+" if tz.timeZoneMinutes >= 0 else b"-"  #260 (line in Coconut source)
    _coconut_where_h_0, _coconut_where_m_1 = divmod(abs(tz.timeZoneMinutes), 60)  #261 (line in Coconut source)


    return _coconut_where_sign_0 + b"%02d" % _coconut_where_h_0 + (b":%02d" % _coconut_where_m_1 if _coconut_where_m_1 else b"")  #259 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(timeZoneToBuilder)  #255 (line in Coconut source)


def localTimeToBuilder(t: LocalTime) -> bytes:  #264 (line in Coconut source)
    """
    localTimeToBuilder :: LocalTime -> Builder
    """  #267 (line in Coconut source)
    return dayToBuilder(t.localDay) + b" " + timeOfDayToBuilder(t.localTimeOfDay)  #268 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(localTimeToBuilder)  #264 (line in Coconut source)


def utcTimeToBuilder(t: UTCTime) -> bytes:  #271 (line in Coconut source)
    """
    utcTimeToBuilder :: UTCTime -> Builder
    """  #274 (line in Coconut source)
    return (  #275 (line in Coconut source)
        dayToBuilder(t.utctDay)  #276 (line in Coconut source)
        + b" "  #277 (line in Coconut source)
        + timeOfDayToBuilder(timeToTimeOfDay(t.utctDayTime))  #278 (line in Coconut source)
        + b"Z")  #279 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(utcTimeToBuilder)  #271 (line in Coconut source)


def zonedTimeToBuilder(t: ZonedTime) -> bytes:  #283 (line in Coconut source)
    """
    zonedTimeToBuilder :: ZonedTime -> Builder
    """  #286 (line in Coconut source)
    return localTimeToBuilder(t.zonedTimeToLocalTime) + timeZoneToBuilder(t.zonedTimeZone)  #287 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zonedTimeToBuilder)  #283 (line in Coconut source)


if TYPE_CHECKING:  #290 (line in Coconut source)
    _coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #290 (line in Coconut source)
    @_coconut_tco  #290 (line in Coconut source)
    def unboundedToBuilder(finite: _coconut.typing.Callable[[_coconut_typevar_A_3], bytes], t: Unbounded[_coconut_typevar_A_3]) -> bytes:  #290 (line in Coconut source)
        """
    unboundedToBuilder :: (a -> Builder) -> (Unbounded a -> Builder)
    """  #290 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #290 (line in Coconut source)
            if _coconut.isinstance(t, NegInfinity) or _coconut.isinstance(t, PosInfinity) or _coconut.isinstance(t, Finite):  #290 (line in Coconut source)
                pass  #290 (line in Coconut source)
            else:  #290 (line in Coconut source)
                _coconut.match_must_be_total(t)  #290 (line in Coconut source)
        if _coconut.isinstance(t, NegInfinity):  #295 (line in Coconut source)
            return b"-infinity"  #295 (line in Coconut source)
        if _coconut.isinstance(t, PosInfinity):  #296 (line in Coconut source)
            return b"infinity"  #296 (line in Coconut source)
        if _coconut.isinstance(t, Finite):  #297 (line in Coconut source)
            time = t.time  #297 (line in Coconut source)
            return finite(time)  #297 (line in Coconut source)


        #: utcTimestampToBuilder :: UTCTimestamp -> Builder
        raise _coconut.NotImplementedError  #290 (line in Coconut source)
else:  #290 (line in Coconut source)
    @_coconut_tco  #290 (line in Coconut source)
    @_coconut_match_params('2 finite, t', {"return": 'bytes'})  #290 (line in Coconut source)
    def unboundedToBuilder(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #290 (line in Coconut source)
        """
    unboundedToBuilder :: (a -> Builder) -> (Unbounded a -> Builder)
    """  #290 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #290 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #290 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #290 (line in Coconut source)
        if not _coconut_match_check_3:  #295 (line in Coconut source)
            if _coconut_match_args_len == 2:  #295 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[1]  #295 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_16, NegInfinity):  #295 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_data_fields(_coconut_match_temp_16, NegInfinity, 'NegInfinity', 0)  #295 (line in Coconut source)
                    if _coconut_match_temp_17 is not None:  #295 (line in Coconut source)
                        if not _coconut_match_kwargs:  #295 (line in Coconut source)
                            _coconut_match_check_3 = True  #295 (line in Coconut source)
            if _coconut_match_check_3:  #295 (line in Coconut source)

                return b"-infinity"  #295 (line in Coconut source)

        if not _coconut_match_check_3:  #296 (line in Coconut source)
            if _coconut_match_args_len == 2:  #296 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[1]  #296 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_18, PosInfinity):  #296 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_data_fields(_coconut_match_temp_18, PosInfinity, 'PosInfinity', 0)  #296 (line in Coconut source)
                    if _coconut_match_temp_19 is not None:  #296 (line in Coconut source)
                        if not _coconut_match_kwargs:  #296 (line in Coconut source)
                            _coconut_match_check_3 = True  #296 (line in Coconut source)
            if _coconut_match_check_3:  #296 (line in Coconut source)

                return b"infinity"  #296 (line in Coconut source)

        if not _coconut_match_check_3:  #297 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("finite" not in _coconut_match_kwargs):  #297 (line in Coconut source)
                _coconut_match_set_name_finite = _coconut_match_args[0]  #297 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[1]  #297 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_20, Finite):  #297 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_data_fields(_coconut_match_temp_20, Finite, 'Finite', 1)  #297 (line in Coconut source)
                    if _coconut_match_temp_21 is not None:  #297 (line in Coconut source)
                        _coconut_match_set_name_time = _coconut_match_temp_21[0]  #297 (line in Coconut source)
                        if not _coconut_match_kwargs:  #297 (line in Coconut source)
                            _coconut_match_check_3 = True  #297 (line in Coconut source)
            if _coconut_match_check_3:  #297 (line in Coconut source)
                finite = _coconut_match_set_name_finite  #297 (line in Coconut source)
                time = _coconut_match_set_name_time  #297 (line in Coconut source)

                return _coconut_tail_call_of(finite)(time)  #297 (line in Coconut source)




        if _coconut_match_check_3 is False:  #290 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def unboundedToBuilder[A]', _coconut_match_args, _coconut_match_kwargs)  #290 (line in Coconut source)




utcTimestampToBuilder = _coconut_partial(unboundedToBuilder, utcTimeToBuilder)  #301 (line in Coconut source)

#: zonedTimestampToBuilder :: ZonedTimestamp -> Builder
zonedTimestampToBuilder = _coconut_partial(unboundedToBuilder, zonedTimeToBuilder)  #304 (line in Coconut source)

#: localTimestampToBuilder :: LocalTimestamp -> Builder
localTimestampToBuilder = _coconut_partial(unboundedToBuilder, localTimeToBuilder)  #307 (line in Coconut source)

#: dateToBuilder :: Date -> Builder
dateToBuilder = _coconut_partial(unboundedToBuilder, dayToBuilder)  #310 (line in Coconut source)


def nominalDiffTimeToBuilder(t: NominalDiffTime) -> bytes:  #313 (line in Coconut source)
    """
    nominalDiffTimeToBuilder :: NominalDiffTime -> Builder
    -- a number of seconds
    """  #317 (line in Coconut source)
    _coconut_where_whole_1, _coconut_where_rest_1 = divmod(abs(t.picoseconds), 10**12)  #319 (line in Coconut source)


    return (b"-" if t.picoseconds < 0 else b"") + b"%d" % _coconut_where_whole_1 + _decimals(_coconut_where_rest_1)  #318 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(nominalDiffTimeToBuilder)  #313 (line in Coconut source)


@_coconut_tco  #322 (line in Coconut source)
def calendarDiffTimeToBuilder(t: CalendarDiffTime) -> bytes:  #322 (line in Coconut source)
    """
    calendarDiffTimeToBuilder :: CalendarDiffTime -> Builder
    """  #325 (line in Coconut source)
    return _coconut_tail_call_of(iso8601Show(t).encode)()  #326 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(calendarDiffTimeToBuilder)  #322 (line in Coconut source)


__all__ = [  #329 (line in Coconut source)
    "Unbounded",  #330 (line in Coconut source)
    "NegInfinity",  #331 (line in Coconut source)
    "Finite",  #332 (line in Coconut source)
    "PosInfinity",  #333 (line in Coconut source)
    "LocalTimestamp",  #334 (line in Coconut source)
    "UTCTimestamp",  #335 (line in Coconut source)
    "ZonedTimestamp",  #336 (line in Coconut source)
    "Date",  #337 (line in Coconut source)
    "localToUTCTimeOfDayHMS",  #338 (line in Coconut source)
    "parseDay",  #339 (line in Coconut source)
    "parseTimeOfDay",  #340 (line in Coconut source)
    "parseLocalTime",  #341 (line in Coconut source)
    "parseUTCTime",  #342 (line in Coconut source)
    "parseZonedTime",  #343 (line in Coconut source)
    "parseUnbounded",  #344 (line in Coconut source)
    "parseDate",  #345 (line in Coconut source)
    "parseUTCTimestamp",  #346 (line in Coconut source)
    "parseZonedTimestamp",  #347 (line in Coconut source)
    "parseLocalTimestamp",  #348 (line in Coconut source)
    "parseCalendarDiffTime",  #349 (line in Coconut source)
    "dayToBuilder",  #350 (line in Coconut source)
    "timeOfDayToBuilder",  #351 (line in Coconut source)
    "timeZoneToBuilder",  #352 (line in Coconut source)
    "localTimeToBuilder",  #353 (line in Coconut source)
    "utcTimeToBuilder",  #354 (line in Coconut source)
    "zonedTimeToBuilder",  #355 (line in Coconut source)
    "unboundedToBuilder",  #356 (line in Coconut source)
    "utcTimestampToBuilder",  #357 (line in Coconut source)
    "zonedTimestampToBuilder",  #358 (line in Coconut source)
    "localTimestampToBuilder",  #359 (line in Coconut source)
    "dateToBuilder",  #360 (line in Coconut source)
    "nominalDiffTimeToBuilder",  #361 (line in Coconut source)
    "calendarDiffTimeToBuilder"]  #362 (line in Coconut source)
