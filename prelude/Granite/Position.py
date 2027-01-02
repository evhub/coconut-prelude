#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x3dbcf916

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../prelude-source/Granite/Position.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Granite.Position: what to do with marks that would be at the same place: stack
them, put them side by side, or shake them a little.
"""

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



from itertools import accumulate  #6 (line in Coconut source)
import math  #7 (line in Coconut source)
if TYPE_CHECKING:  #8 (line in Coconut source)
    import typing as T  #8 (line in Coconut source)
else:  #8 (line in Coconut source)
    try:  #8 (line in Coconut source)
        T = _coconut.typing  #8 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #8 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #8 (line in Coconut source)

from prelude.base.types import Just  #10 (line in Coconut source)
from prelude.base.types import Maybe  #10 (line in Coconut source)
from prelude.base.types import Nothing  #10 (line in Coconut source)
from prelude.base.types import maybe  #10 (line in Coconut source)
from prelude.Data.Maybe import catMaybes  #11 (line in Coconut source)
from prelude.Granite.Data.Frame import ColCat  #12 (line in Coconut source)
from prelude.Granite.Data.Frame import ColNum  #12 (line in Coconut source)
from prelude.Granite.Data.Frame import Column  #12 (line in Coconut source)
from prelude.Granite.Data.Frame import DataFrame  #12 (line in Coconut source)
from prelude.Granite.Data.Frame import addColumn  #12 (line in Coconut source)
from prelude.Granite.Data.Frame import columnAsNum  #12 (line in Coconut source)
from prelude.Granite.Data.Frame import fromColumns  #12 (line in Coconut source)
from prelude.Granite.Data.Frame import lookupColumn  #12 (line in Coconut source)
from prelude.Granite.Data.Frame import textOr  #12 (line in Coconut source)
from prelude.Granite.Spec import ColumnRef  #23 (line in Coconut source)
from prelude.Granite.Spec import Mapping  #23 (line in Coconut source)
from prelude.Granite.Spec import PosDodge  #23 (line in Coconut source)
from prelude.Granite.Spec import PosFill  #23 (line in Coconut source)
from prelude.Granite.Spec import PosIdentity  #23 (line in Coconut source)
from prelude.Granite.Spec import Position  #23 (line in Coconut source)
from prelude.Granite.Spec import PosJitter  #23 (line in Coconut source)
from prelude.Granite.Spec import PosStack  #23 (line in Coconut source)
from prelude.Granite.Stat import refName  #33 (line in Coconut source)


if TYPE_CHECKING:  #36 (line in Coconut source)
    @_coconut_tco  #36 (line in Coconut source)
    def applyPosition(pos: Position, m: Mapping, df: DataFrame) -> DataFrame:  #36 (line in Coconut source)
        """
    applyPosition :: Position -> Mapping -> DataFrame -> DataFrame
    """  #36 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #36 (line in Coconut source)
            if _coconut.isinstance(pos, _coconut.unhandled_data_type(PosIdentity, 0)[0] or PosIdentity) or _coconut.isinstance(pos, _coconut.unhandled_data_type(PosStack, 0)[0] or PosStack) or _coconut.isinstance(pos, _coconut.unhandled_data_type(PosFill, 0)[0] or PosFill) or _coconut.isinstance(pos, _coconut.unhandled_data_type(PosDodge, 1)[0] or PosDodge) or _coconut.isinstance(pos, _coconut.unhandled_data_type(PosJitter, 2)[0] or PosJitter):  #36 (line in Coconut source)
                pass  #36 (line in Coconut source)
            else:  #36 (line in Coconut source)
                _coconut.match_must_be_total(pos)  #36 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, PosIdentity, 'PosIdentity', 0)  # type: _coconut_matched_fields  #41 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, PosStack, 'PosStack', 0)  # type: _coconut_matched_fields  #42 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, PosFill, 'PosFill', 0)  # type: _coconut_matched_fields  #43 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, PosDodge, 'PosDodge', 1)  # type: _coconut_matched_fields  #44 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, PosJitter, 'PosJitter', 2)  # type: _coconut_matched_fields  #45 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(PosIdentity, _coconut.typing.cast(PosIdentity, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #41 (line in Coconut source)
        if _coconut.is_instance(pos, _coconut_case_instance_0):  #41 (line in Coconut source)
            return df  #41 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(PosStack, _coconut.typing.cast(PosStack, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #42 (line in Coconut source)
        if _coconut.is_instance(pos, _coconut_case_instance_1):  #42 (line in Coconut source)
            return _stacked(False, m, df)  #42 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(PosFill, _coconut.typing.cast(PosFill, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #43 (line in Coconut source)
        if _coconut.is_instance(pos, _coconut_case_instance_2):  #43 (line in Coconut source)
            return _stacked(True, m, df)  #43 (line in Coconut source)
        if _coconut.isinstance(pos, PosDodge):  #44 (line in Coconut source)
            gap = _coconut.data_fields_tuple(_coconut.fields_of(PosDodge)(pos))[0]  #44 (line in Coconut source)
            return _dodged(gap, m, df)  #44 (line in Coconut source)
        if _coconut.isinstance(pos, PosJitter):  #45 (line in Coconut source)
            dx = _coconut.data_fields_tuple(_coconut.fields_of(PosJitter)(pos))[0]  #45 (line in Coconut source)
            dy = _coconut.data_fields_tuple(_coconut.fields_of(PosJitter)(pos))[1]  #45 (line in Coconut source)
            return _jittered(dy, 0.789, m.aesY, df, _jittered(dx, 0.123, m.aesX, df, df))  #46 (line in Coconut source)


        raise _coconut.NotImplementedError  #36 (line in Coconut source)
else:  #36 (line in Coconut source)
    @_coconut_tco  #36 (line in Coconut source)
    @_coconut_match_params('1 pos, m, df', {"pos": 'Position', "m": 'Mapping', "df": 'DataFrame', "return": 'DataFrame'})  #36 (line in Coconut source)
    def applyPosition(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #36 (line in Coconut source)
        """
    applyPosition :: Position -> Mapping -> DataFrame -> DataFrame
    """  #36 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #36 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #36 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #36 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #36 (line in Coconut source)
        if not _coconut_match_check_0:  #41 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #41 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("df" in _coconut_match_kwargs)):  #41 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #41 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("df")  #41 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, PosIdentity if TYPE_CHECKING or _coconut_type(PosIdentity) is _coconut_type else _coconut_checkable(PosIdentity)):  #41 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_fields(_coconut_match_temp_0, PosIdentity, 'PosIdentity', 0)  # type: _coconut_matched_fields  #41 (line in Coconut source)
                    _coconut_match_set_name_df = _coconut_match_temp_1  #41 (line in Coconut source)
                    if _coconut_match_temp_2 is not None:  #41 (line in Coconut source)
                        if not _coconut_match_kwargs:  #41 (line in Coconut source)
                            _coconut_match_check_0 = True  #41 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_2 is None:  #41 (line in Coconut source)
                        _coconut_match_check_0 = None  #41 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, PosIdentity, 'PosIdentity', 0, ())  #41 (line in Coconut source)
            if _coconut_match_check_0:  #41 (line in Coconut source)
                df = _coconut_match_set_name_df  #41 (line in Coconut source)

                return df  #41 (line in Coconut source)

        if not _coconut_match_check_0:  #42 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #42 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("df" in _coconut_match_kwargs)):  #42 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0]  #42 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("m")  #42 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("df")  #42 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_3, PosStack if TYPE_CHECKING or _coconut_type(PosStack) is _coconut_type else _coconut_checkable(PosStack)):  #42 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_fields(_coconut_match_temp_3, PosStack, 'PosStack', 0)  # type: _coconut_matched_fields  #42 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_4  #42 (line in Coconut source)
                    _coconut_match_set_name_df = _coconut_match_temp_5  #42 (line in Coconut source)
                    if _coconut_match_temp_6 is not None:  #42 (line in Coconut source)
                        if not _coconut_match_kwargs:  #42 (line in Coconut source)
                            _coconut_match_check_0 = True  #42 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_6 is None:  #42 (line in Coconut source)
                        _coconut_match_check_0 = None  #42 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_3, PosStack, 'PosStack', 0, ())  #42 (line in Coconut source)
            if _coconut_match_check_0:  #42 (line in Coconut source)
                m = _coconut_match_set_name_m  #42 (line in Coconut source)
                df = _coconut_match_set_name_df  #42 (line in Coconut source)

                return _coconut_tail_call_of(_stacked)(False, m, df)  #42 (line in Coconut source)

        if not _coconut_match_check_0:  #43 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #43 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("df" in _coconut_match_kwargs)):  #43 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0]  #43 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("m")  #43 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("df")  #43 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_7, PosFill if TYPE_CHECKING or _coconut_type(PosFill) is _coconut_type else _coconut_checkable(PosFill)):  #43 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_fields(_coconut_match_temp_7, PosFill, 'PosFill', 0)  # type: _coconut_matched_fields  #43 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_8  #43 (line in Coconut source)
                    _coconut_match_set_name_df = _coconut_match_temp_9  #43 (line in Coconut source)
                    if _coconut_match_temp_10 is not None:  #43 (line in Coconut source)
                        if not _coconut_match_kwargs:  #43 (line in Coconut source)
                            _coconut_match_check_0 = True  #43 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_10 is None:  #43 (line in Coconut source)
                        _coconut_match_check_0 = None  #43 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_7, PosFill, 'PosFill', 0, ())  #43 (line in Coconut source)
            if _coconut_match_check_0:  #43 (line in Coconut source)
                m = _coconut_match_set_name_m  #43 (line in Coconut source)
                df = _coconut_match_set_name_df  #43 (line in Coconut source)

                return _coconut_tail_call_of(_stacked)(True, m, df)  #43 (line in Coconut source)

        if not _coconut_match_check_0:  #44 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #44 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("df" in _coconut_match_kwargs)):  #44 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0]  #44 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("m")  #44 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("df")  #44 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_11, PosDodge if TYPE_CHECKING or _coconut_type(PosDodge) is _coconut_type else _coconut_checkable(PosDodge)):  #44 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_fields(_coconut_match_temp_11, PosDodge, 'PosDodge', 1)  # type: _coconut_matched_fields  #44 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_12  #44 (line in Coconut source)
                    _coconut_match_set_name_df = _coconut_match_temp_13  #44 (line in Coconut source)
                    if _coconut_match_temp_14 is not None:  #44 (line in Coconut source)
                        _coconut_match_set_name_gap = _coconut_match_temp_14[0]  #44 (line in Coconut source)
                        if not _coconut_match_kwargs:  #44 (line in Coconut source)
                            _coconut_match_check_0 = True  #44 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_14 is None:  #44 (line in Coconut source)
                        _coconut_match_check_0 = None  #44 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_11, PosDodge, 'PosDodge', 1, ())  #44 (line in Coconut source)
            if _coconut_match_check_0:  #44 (line in Coconut source)
                gap = _coconut_match_set_name_gap  #44 (line in Coconut source)
                m = _coconut_match_set_name_m  #44 (line in Coconut source)
                df = _coconut_match_set_name_df  #44 (line in Coconut source)

                return _coconut_tail_call_of(_dodged)(gap, m, df)  #44 (line in Coconut source)

        if not _coconut_match_check_0:  #45 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #45 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("df" in _coconut_match_kwargs)):  #45 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0]  #45 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("m")  #45 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("df")  #45 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_15, PosJitter if TYPE_CHECKING or _coconut_type(PosJitter) is _coconut_type else _coconut_checkable(PosJitter)):  #45 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_fields(_coconut_match_temp_15, PosJitter, 'PosJitter', 2)  # type: _coconut_matched_fields  #45 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_16  #45 (line in Coconut source)
                    _coconut_match_set_name_df = _coconut_match_temp_17  #45 (line in Coconut source)
                    if _coconut_match_temp_18 is not None:  #45 (line in Coconut source)
                        _coconut_match_set_name_dx = _coconut_match_temp_18[0]  #45 (line in Coconut source)
                        _coconut_match_set_name_dy = _coconut_match_temp_18[1]  #45 (line in Coconut source)
                        if not _coconut_match_kwargs:  #45 (line in Coconut source)
                            _coconut_match_check_0 = True  #45 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_18 is None:  #45 (line in Coconut source)
                        _coconut_match_check_0 = None  #45 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_15, PosJitter, 'PosJitter', 2, ())  #45 (line in Coconut source)
            if _coconut_match_check_0:  #45 (line in Coconut source)
                dx = _coconut_match_set_name_dx  #45 (line in Coconut source)
                dy = _coconut_match_set_name_dy  #45 (line in Coconut source)
                m = _coconut_match_set_name_m  #45 (line in Coconut source)
                df = _coconut_match_set_name_df  #45 (line in Coconut source)

                return _coconut_tail_call_of(_jittered)(dy, 0.789, m.aesY, df, _jittered(dx, 0.123, m.aesX, df, df))  #46 (line in Coconut source)



        if not _coconut_match_check_0:  #36 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def applyPosition', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #36 (line in Coconut source)




class _Part(_coconut.NamedTuple("_Part", [("x", 'float'), ("y", 'float'), ("group", 'str'), ("base", 'float')])):  #49 (line in Coconut source)
    __slots__ = ()  #49 (line in Coconut source)
    _coconut_is_data = True  #49 (line in Coconut source)
    __match_args__ = ('x', 'y', 'group', 'base')  #49 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #49 (line in Coconut source)
    def __eq__(self, other):  #49 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #49 (line in Coconut source)
    def __hash__(self):  #49 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #49 (line in Coconut source)
    if not TYPE_CHECKING:  #49 (line in Coconut source)
        x: float  #49 (line in Coconut source)
        y: float  #49 (line in Coconut source)
        group: str  #49 (line in Coconut source)
        base: float  #49 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #49 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #49 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #49 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #49 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #49 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x, y, group, base,) = _coconut.data_field_getters(4)  #49 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #49 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x', 'y', 'group', 'base'))  #49 (line in Coconut source)


@_coconut_tco  #52 (line in Coconut source)
def _stacked(fill: bool, m: Mapping, df: DataFrame) -> DataFrame:  #52 (line in Coconut source)
    """Each on top of the one before (and all as high as 1, to fill it)."""  #53 (line in Coconut source)
    return _coconut_tail_call_of(maybe)(  #54 (line in Coconut source)
        df,  #55 (line in Coconut source)
        lambda xs: maybe(  #56 (line in Coconut source)
            df,  #57 (line in Coconut source)
            lambda ys: _stacks(fill, m, xs, ys, group_keys(m, df, len(xs))),  #58 (line in Coconut source)
            places(m.aesY, df)),  #59 (line in Coconut source)
        places(m.aesX, df))  #61 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_stacked)  #52 (line in Coconut source)


@_coconut_tco  #65 (line in Coconut source)
def _stacks(  #65 (line in Coconut source)
    fill: bool,  #66 (line in Coconut source)
    m: Mapping,  #67 (line in Coconut source)
    xs: _coconut.typing.Sequence[float],  #68 (line in Coconut source)
    ys: _coconut.typing.Sequence[float],  #69 (line in Coconut source)
    groups: _coconut.typing.Sequence[str]  #70 (line in Coconut source)
    ) -> DataFrame:  #71 (line in Coconut source)
    _coconut_where_order_0 = _ranks(groups)  #83 (line in Coconut source)
    _coconut_where_parts_0: _coconut.typing.Sequence[_Part] = [  #84 (line in Coconut source)
        part  #85 (line in Coconut source)
        for x, here in collectby(_coconut.operator.itemgetter((0)), zip(xs, ys, groups)).items()  #86 (line in Coconut source)
        for part in _stack(fill, x, sorted(here, key=lambda row: _coconut_where_order_0[row[2]]))]  #87 (line in Coconut source)


    return _coconut_tail_call_of(fromColumns)([  #72 (line in Coconut source)
            (refName(m.aesX, "x"), ColNum([p.x for p in _coconut_where_parts_0])),  #74 (line in Coconut source)
            (refName(m.aesY, "y"), ColNum([p.y for p in _coconut_where_parts_0])),  #75 (line in Coconut source)
            ("__ybase", ColNum([p.base for p in _coconut_where_parts_0])), *[  #76 (line in Coconut source)
                (ref.name, ColCat([p.group for p in _coconut_where_parts_0]))  #78 (line in Coconut source)
                for ref in catMaybes([group_ref(m),])]])  #79 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_stacks)  #65 (line in Coconut source)


def _stack(fill: bool, x: float, rows: _coconut.typing.Sequence[(_coconut.typing.Tuple[float, float, str])]) -> T.List[_Part]:  #91 (line in Coconut source)
    _coconut_where_heights_0 = list(accumulate([0.0, *(y for _, y, _ in rows)]))  #96 (line in Coconut source)
    _coconut_where_scale_0 = 1 / _coconut_where_heights_0[-1] if fill and _coconut_where_heights_0[-1] != 0 else 1  #97 (line in Coconut source)


    return [  #92 (line in Coconut source)
        _Part(x, top * _coconut_where_scale_0, group, base * _coconut_where_scale_0)  #93 (line in Coconut source)
        for (_, _, group), base, top in zip(rows, _coconut_where_heights_0, _coconut_where_heights_0[1:])]  #94 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_stack)  #91 (line in Coconut source)


@_coconut_tco  #100 (line in Coconut source)
def _dodged(gap: float, m: Mapping, df: DataFrame) -> DataFrame:  #100 (line in Coconut source)
    """A group's marks to the left or right of where they'd be."""  #101 (line in Coconut source)
    return _coconut_tail_call_of(maybe)(  #102 (line in Coconut source)
        df,  #103 (line in Coconut source)
        lambda xs: _shifted(gap, m, df, xs, group_keys(m, df, len(xs))),  #104 (line in Coconut source)
        places(m.aesX, df))  #105 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_dodged)  #100 (line in Coconut source)


@_coconut_tco  #109 (line in Coconut source)
def _shifted(  #109 (line in Coconut source)
    gap: float,  #110 (line in Coconut source)
    m: Mapping,  #111 (line in Coconut source)
    df: DataFrame,  #112 (line in Coconut source)
    xs: _coconut.typing.Sequence[float],  #113 (line in Coconut source)
    groups: _coconut.typing.Sequence[str]  #114 (line in Coconut source)
    ) -> DataFrame:  #115 (line in Coconut source)
    _coconut_where_order_1 = _ranks(groups)  #121 (line in Coconut source)
    _coconut_where_middle_0 = (max(1, len(_coconut_where_order_1)) - 1) / 2  #122 (line in Coconut source)


    return _coconut_tail_call_of(addColumn)(  #116 (line in Coconut source)
        refName(m.aesX, "x"),  #117 (line in Coconut source)
        ColNum([x + gap * (_coconut_where_order_1[g] - _coconut_where_middle_0) for x, g in zip(xs, groups)]),  #118 (line in Coconut source)
        df)  #119 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shifted)  #109 (line in Coconut source)


if TYPE_CHECKING:  #125 (line in Coconut source)
    @_coconut_tco  #125 (line in Coconut source)
    def _jittered(most: float, seed: float, ref: Maybe[ColumnRef], df: DataFrame, into: DataFrame) -> DataFrame:  #125 (line in Coconut source)
        """The numbers of a column of the first frame, each moved a little, in the second."""  #125 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #125 (line in Coconut source)
            if _coconut.isinstance(ref, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing) or _coconut.isinstance(ref, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #125 (line in Coconut source)
                pass  #125 (line in Coconut source)
            else:  #125 (line in Coconut source)
                _coconut.match_must_be_total(ref)  #125 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #134 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #135 (line in Coconut source)
        _coconut_case_instance_3 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #134 (line in Coconut source)
        if _coconut.is_instance(ref, _coconut_case_instance_3):  #134 (line in Coconut source)
            return into  #134 (line in Coconut source)
        if _coconut.isinstance(ref, Just):  #135 (line in Coconut source)
            _coconut_case_ref_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(ref))[0]  #135 (line in Coconut source)
            _coconut_where_found_0 = lookupColumn(_coconut_case_ref_0.name, df)  #143 (line in Coconut source)


            return addColumn(  #136 (line in Coconut source)
                _coconut_case_ref_0.name,  #137 (line in Coconut source)
                ColNum(  #138 (line in Coconut source)
                    [x + most * 2 * _wobble(seed, i) for i, x in enumerate(_coconut_where_found_0.x.nums)]),  #139 (line in Coconut source)
                into) if (isinstance)(_coconut_where_found_0, Just) and (isinstance)(_coconut_where_found_0.x, ColNum) else into  #141 (line in Coconut source)

        raise _coconut.NotImplementedError  #125 (line in Coconut source)
else:  #125 (line in Coconut source)
    @_coconut_tco  #125 (line in Coconut source)
    @_coconut_match_params('3 most, seed, ref, df, into', {"most": 'float', "seed": 'float', "ref": 'Maybe[ColumnRef]', "df": 'DataFrame', "into": 'DataFrame', "return": 'DataFrame'})  #125 (line in Coconut source)
    def _jittered(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #125 (line in Coconut source)
        """The numbers of a column of the first frame, each moved a little, in the second."""  #125 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #125 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #125 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #125 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #125 (line in Coconut source)
        if not _coconut_match_check_1:  #134 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #134 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (4 <= _coconut_match_args_len <= 5) and ((_coconut_match_args_len > 4) != ("into" in _coconut_match_kwargs)):  #134 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[2]  #134 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("into")  #134 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_19, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #134 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_fields(_coconut_match_temp_19, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #134 (line in Coconut source)
                    _coconut_match_set_name_into = _coconut_match_temp_20  #134 (line in Coconut source)
                    if _coconut_match_temp_21 is not None:  #134 (line in Coconut source)
                        if not _coconut_match_kwargs:  #134 (line in Coconut source)
                            _coconut_match_check_1 = True  #134 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_21 is None:  #134 (line in Coconut source)
                        _coconut_match_check_1 = None  #134 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_19, Nothing, 'Nothing', 0, ())  #134 (line in Coconut source)
            if _coconut_match_check_1:  #134 (line in Coconut source)
                into = _coconut_match_set_name_into  #134 (line in Coconut source)

                return into  #134 (line in Coconut source)

        if not _coconut_match_check_1:  #135 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #135 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 5) and ("most" not in _coconut_match_kwargs) and ("seed" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("df" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 4) != ("into" in _coconut_match_kwargs)):  #135 (line in Coconut source)
                _coconut_match_set_name_most = _coconut_match_args[0]  #135 (line in Coconut source)
                _coconut_match_set_name_seed = _coconut_match_args[1]  #135 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[2]  #135 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("df")  #135 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("into")  #135 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_22, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #135 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_fields(_coconut_match_temp_22, Just, 'Just', 1)  # type: _coconut_matched_fields  #135 (line in Coconut source)
                    _coconut_match_set_name_df = _coconut_match_temp_23  #135 (line in Coconut source)
                    _coconut_match_set_name_into = _coconut_match_temp_24  #135 (line in Coconut source)
                    if _coconut_match_temp_25 is not None:  #135 (line in Coconut source)
                        _coconut_match_set_name_ref = _coconut_match_temp_25[0]  #135 (line in Coconut source)
                        if not _coconut_match_kwargs:  #135 (line in Coconut source)
                            _coconut_match_check_1 = True  #135 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_25 is None:  #135 (line in Coconut source)
                        _coconut_match_check_1 = None  #135 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_22, Just, 'Just', 1, ())  #135 (line in Coconut source)
            if _coconut_match_check_1:  #135 (line in Coconut source)
                most = _coconut_match_set_name_most  #135 (line in Coconut source)
                seed = _coconut_match_set_name_seed  #135 (line in Coconut source)
                ref = _coconut_match_set_name_ref  #135 (line in Coconut source)
                df = _coconut_match_set_name_df  #135 (line in Coconut source)
                into = _coconut_match_set_name_into  #135 (line in Coconut source)

                _coconut_where_found_0 = lookupColumn(ref.name, df)  #143 (line in Coconut source)


                if (isinstance)(_coconut_where_found_0, Just) and (isinstance)(_coconut_where_found_0.x, ColNum):  #142 (line in Coconut source)
                    return _coconut_tail_call_of(addColumn)(  #136 (line in Coconut source)
                        ref.name,  #137 (line in Coconut source)
                        ColNum(  #138 (line in Coconut source)
                            [x + most * 2 * _wobble(seed, i) for i, x in enumerate(_coconut_where_found_0.x.nums)]),  #139 (line in Coconut source)
                        into)  #141 (line in Coconut source)
                return into  #142 (line in Coconut source)


        if not _coconut_match_check_1:  #125 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _jittered', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #125 (line in Coconut source)




def _wobble(seed: float, i: int) -> float:  #146 (line in Coconut source)
    """Between -1/2 and 1/2, and far from the one before (always the same)."""  #147 (line in Coconut source)
    _coconut_where_r_0 = (i + 1) * ((math.sqrt(5) - 1) / 2) + seed  #149 (line in Coconut source)


    # Where things are, and which belong together


    return _coconut_where_r_0 - math.floor(_coconut_where_r_0) - 0.5  #148 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_wobble)  #146 (line in Coconut source)


@_coconut_tco  #155 (line in Coconut source)
def places(ref: Maybe[ColumnRef], df: DataFrame) -> Maybe[_coconut.typing.Sequence[float]]:  #155 (line in Coconut source)
    """A column's numbers, or a number for each category."""  #156 (line in Coconut source)
    return _coconut_tail_call_of(ref.__bind__(lambda r: lookupColumn(r.name, df)).__bind__)(_places)  #157 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(places)  #155 (line in Coconut source)


if TYPE_CHECKING:  #160 (line in Coconut source)
    @_coconut_tco  #160 (line in Coconut source)
    def _places(col: Column) -> Maybe[_coconut.typing.Sequence[float]]:  #160 (line in Coconut source)

        _coconut_case_fields_7 = _coconut_match_fields(None, ColCat, 'ColCat', 1)  # type: _coconut_matched_fields  #162 (line in Coconut source)
        if _coconut.isinstance(col, ColCat):  #162 (line in Coconut source)
            xs = _coconut.data_fields_tuple(_coconut.fields_of(ColCat)(col))[0]  #162 (line in Coconut source)
            _coconut_where_order_2 = _ranks(xs)  #164 (line in Coconut source)
            return Just([float(_coconut_where_order_2[x]) for x in xs])  #163 (line in Coconut source)

        return columnAsNum(col)  #165 (line in Coconut source)


else:  #160 (line in Coconut source)
    @_coconut_tco  #160 (line in Coconut source)
    @_coconut_match_params('0 col', {"col": 'Column', "return": 'Maybe[_coconut.typing.Sequence[float]]'})  #160 (line in Coconut source)
    def _places(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #160 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #160 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #160 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #160 (line in Coconut source)
        if not _coconut_match_check_2:  #162 (line in Coconut source)
            if _coconut_match_args_len == 1:  #162 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[0]  #162 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_26, ColCat if TYPE_CHECKING or _coconut_type(ColCat) is _coconut_type else _coconut_checkable(ColCat)):  #162 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_fields(_coconut_match_temp_26, ColCat, 'ColCat', 1)  # type: _coconut_matched_fields  #162 (line in Coconut source)
                    if _coconut_match_temp_27 is not None:  #162 (line in Coconut source)
                        _coconut_match_set_name_xs = _coconut_match_temp_27[0]  #162 (line in Coconut source)
                        if not _coconut_match_kwargs:  #162 (line in Coconut source)
                            _coconut_match_check_2 = True  #162 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_27 is None:  #162 (line in Coconut source)
                        _coconut_match_check_2 = None  #162 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_26, ColCat, 'ColCat', 1, ())  #162 (line in Coconut source)
            if _coconut_match_check_2:  #162 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #162 (line in Coconut source)

                _coconut_where_order_2 = _ranks(xs)  #164 (line in Coconut source)
                return _coconut_tail_call_of(Just)([float(_coconut_where_order_2[x]) for x in xs])  #163 (line in Coconut source)


        if not _coconut_match_check_2:  #165 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("col" in _coconut_match_kwargs)):  #165 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("col")  #165 (line in Coconut source)
                _coconut_match_set_name_col = _coconut_match_temp_28  #165 (line in Coconut source)
                if not _coconut_match_kwargs:  #165 (line in Coconut source)
                    _coconut_match_check_2 = True  #165 (line in Coconut source)
            if _coconut_match_check_2:  #165 (line in Coconut source)
                col = _coconut_match_set_name_col  #165 (line in Coconut source)

                return _coconut_tail_call_of(columnAsNum)(col)  #165 (line in Coconut source)



        if not _coconut_match_check_2:  #160 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _places', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_2)  #160 (line in Coconut source)




def _ranks(xs: _coconut.typing.Sequence[str]) -> T.Dict[str, int]:  #168 (line in Coconut source)
    """A number for each, by when it comes up first."""  #169 (line in Coconut source)
    return {x: i for i, x in enumerate(dict.fromkeys(xs))}  #170 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_ranks)  #168 (line in Coconut source)


def group_ref(m: Mapping) -> Maybe[ColumnRef]:  #173 (line in Coconut source)
    """The column that says which marks belong together."""  #174 (line in Coconut source)
    return next((ref for ref in (m.aesGroup, m.aesColor) if (isinstance)(ref, Just)), m.aesFill)  #175 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(group_ref)  #173 (line in Coconut source)


@_coconut_tco  #178 (line in Coconut source)
def group_keys(m: Mapping, df: DataFrame, size: int) -> _coconut.typing.Sequence[str]:  #178 (line in Coconut source)
    return _coconut_tail_call_of(textOr)("all", group_ref(m), df, size)  #179 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(group_keys)  #178 (line in Coconut source)


__all__ = [  #182 (line in Coconut source)
    "applyPosition",  #183 (line in Coconut source)
    "group_keys",  #184 (line in Coconut source)
    "group_ref",  #185 (line in Coconut source)
    "places"]  #186 (line in Coconut source)
