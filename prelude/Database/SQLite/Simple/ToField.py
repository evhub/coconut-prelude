#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xd82e9f3f

# Compiled with Coconut version 3.4.0-post_dev137
# This file was compiled from ../../../../prelude-source/Database/SQLite/Simple/ToField.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Database.SQLite.Simple.ToField: what a value is in the database.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev137', '39', True)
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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #5 (line in Coconut source)

from prelude.base.classes import noInstance  #7 (line in Coconut source)
from prelude.base.instances import defines  #8 (line in Coconut source)
from prelude.base.instances import method  #8 (line in Coconut source)
from prelude.base.newtype import Wrapper  #9 (line in Coconut source)
from prelude.base.types import Just  #10 (line in Coconut source)
from prelude.base.types import Nothing  #10 (line in Coconut source)
from prelude.Data.Time import Day  #11 (line in Coconut source)
from prelude.Data.Time import UTCTime  #11 (line in Coconut source)
from prelude.Database.SQLite.Simple.Time import showDay  #12 (line in Coconut source)
from prelude.Database.SQLite.Simple.Time import showUTCTime  #12 (line in Coconut source)
from prelude.Database.SQLite.Simple.Types import SQLBlob  #13 (line in Coconut source)
from prelude.Database.SQLite.Simple.Types import SQLData  #13 (line in Coconut source)
from prelude.Database.SQLite.Simple.Types import SQLFloat  #13 (line in Coconut source)
from prelude.Database.SQLite.Simple.Types import SQLInteger  #13 (line in Coconut source)
from prelude.Database.SQLite.Simple.Types import SQLNull  #13 (line in Coconut source)
from prelude.Database.SQLite.Simple.Types import SQLText  #13 (line in Coconut source)
from prelude.Database.SQLite.Simple.Types import Null  #13 (line in Coconut source)


if TYPE_CHECKING:  #24 (line in Coconut source)
    @_coconut_tco  #24 (line in Coconut source)
    def toField(x: T.Any) -> SQLData:  #24 (line in Coconut source)
        """
    toField :: ToField a => a -> SQLData
    -- overridden by the __toSQLData__ method; a Maybe or an Optional can be
    --  NULL, a newtype is what's in it, and a constructor without fields is
    --  its name
    """  #24 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #39 (line in Coconut source)
        _coconut_case_x_0 = x  #32 (line in Coconut source)
        if (defines)(_coconut_case_x_0, "__toSQLData__"):  #32 (line in Coconut source)
            return method(_coconut_case_x_0, "__toSQLData__")()  #32 (line in Coconut source)
        _coconut_case_item_0 = x  #33 (line in Coconut source)
        if _coconut.bool():  #33 (line in Coconut source)
            _coconut_case_x_1 = _coconut_sentinel  #33 (line in Coconut source)
            return _coconut_case_x_1  #33 (line in Coconut source)
        if _coconut.isinstance(x, int):  #34 (line in Coconut source)
            _coconut_case_x_2 = _coconut_sentinel  #34 (line in Coconut source)
            return SQLInteger(int(_coconut_case_x_2))  #34 (line in Coconut source)
        if _coconut.isinstance(x, float):  #35 (line in Coconut source)
            _coconut_case_x_3 = _coconut_sentinel  #35 (line in Coconut source)
            return SQLFloat(float(_coconut_case_x_3))  #35 (line in Coconut source)
        if _coconut.isinstance(x, str):  #36 (line in Coconut source)
            _coconut_case_x_4 = _coconut_sentinel  #36 (line in Coconut source)
            return SQLText(str(_coconut_case_x_4))  #36 (line in Coconut source)
        _coconut_case_item_1 = x  #37 (line in Coconut source)
        if _coconut.bool():  #37 (line in Coconut source)
            _coconut_case_x_5 = _coconut_sentinel  #37 (line in Coconut source)
            return SQLBlob(bytes(_coconut_case_x_5))  #37 (line in Coconut source)
        _coconut_case_x_6 = _coconut_sentinel  #38 (line in Coconut source)
        if _coconut_case_x_6 is None or (isinstance)(_coconut_case_x_6, (Nothing, Null)):  #38 (line in Coconut source)
            return SQLNull()  #38 (line in Coconut source)
        if _coconut.isinstance(x, Just):  #39 (line in Coconut source)
            _coconut_case_x_7 = _coconut_sentinel  #39 (line in Coconut source)
            return toField(_coconut_case_x_7)  #39 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(UTCTime, _coconut.typing.cast(UTCTime, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #40 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_0):  #40 (line in Coconut source)
            _coconut_case_x_8 = _coconut_sentinel  #40 (line in Coconut source)
            return SQLText(showUTCTime(_coconut_case_x_8))  #40 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(Day, _coconut.typing.cast(Day, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #41 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_1):  #41 (line in Coconut source)
            _coconut_case_x_9 = _coconut_sentinel  #41 (line in Coconut source)
            return SQLText(showDay(_coconut_case_x_9))  #41 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(Wrapper, _coconut.typing.cast(Wrapper, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #42 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_2):  #42 (line in Coconut source)
            _coconut_case_x_10 = _coconut_sentinel  #42 (line in Coconut source)
            return toField(_coconut_case_x_10.unwrap())  #42 (line in Coconut source)
        _coconut_case_x_11 = _coconut_sentinel  #43 (line in Coconut source)
        if getattr(_coconut_case_x_11, "_fields", None) == ():  #43 (line in Coconut source)
            return SQLText(type(_coconut_case_x_11).__name__)  #43 (line in Coconut source)
        _coconut_case_x_12 = _coconut_sentinel  #44 (line in Coconut source)
        return noInstance("ToField", _coconut_case_x_12)  #44 (line in Coconut source)


else:  #24 (line in Coconut source)
    @_coconut_tco  #24 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'SQLData'})  #24 (line in Coconut source)
    def toField(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #24 (line in Coconut source)
        """
    toField :: ToField a => a -> SQLData
    -- overridden by the __toSQLData__ method; a Maybe or an Optional can be
    --  NULL, a newtype is what's in it, and a constructor without fields is
    --  its name
    """  #24 (line in Coconut source)
        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #24 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #24 (line in Coconut source)
        while True:  #24 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #24 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #24 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #24 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #24 (line in Coconut source)
            if not _coconut_match_check_0:  #32 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #32 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #32 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #32 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_0  #32 (line in Coconut source)
                    if not _coconut_match_kwargs:  #32 (line in Coconut source)
                        _coconut_match_check_0 = True  #32 (line in Coconut source)
                if _coconut_match_check_0:  #32 (line in Coconut source)
                    x = _coconut_match_set_name_x  #32 (line in Coconut source)
                    if (defines)(x, "__toSQLData__"):  #32 (line in Coconut source)

                        return _coconut_tail_call_of(method(x, "__toSQLData__"))()  #32 (line in Coconut source)
                    else:  #32 (line in Coconut source)
                        _coconut_match_check_0 = False  #32 (line in Coconut source)

            if not _coconut_match_check_0:  #33 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #33 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #33 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #33 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_1, (SQLInteger, SQLFloat, SQLText, SQLBlob, SQLNull)):  #33 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_1  #33 (line in Coconut source)
                        if not _coconut_match_kwargs:  #33 (line in Coconut source)
                            _coconut_match_check_0 = True  #33 (line in Coconut source)
                if _coconut_match_check_0:  #33 (line in Coconut source)
                    x = _coconut_match_set_name_x  #33 (line in Coconut source)

                    return x  #33 (line in Coconut source)

            if not _coconut_match_check_0:  #34 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #34 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #34 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #34 (line in Coconut source)
                    if (_coconut.isinstance)(_coconut_match_temp_2, int):  #34 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_2  #34 (line in Coconut source)
                        if not _coconut_match_kwargs:  #34 (line in Coconut source)
                            _coconut_match_check_0 = True  #34 (line in Coconut source)
                if _coconut_match_check_0:  #34 (line in Coconut source)
                    x = _coconut_match_set_name_x  #34 (line in Coconut source)

                    return _coconut_tail_call_of(SQLInteger)(int(x))  #34 (line in Coconut source)

            if not _coconut_match_check_0:  #35 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #35 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #35 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #35 (line in Coconut source)
                    if (_coconut.isinstance)(_coconut_match_temp_3, float):  #35 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_3  #35 (line in Coconut source)
                        if not _coconut_match_kwargs:  #35 (line in Coconut source)
                            _coconut_match_check_0 = True  #35 (line in Coconut source)
                if _coconut_match_check_0:  #35 (line in Coconut source)
                    x = _coconut_match_set_name_x  #35 (line in Coconut source)

                    return _coconut_tail_call_of(SQLFloat)(float(x))  #35 (line in Coconut source)

            if not _coconut_match_check_0:  #36 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #36 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #36 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #36 (line in Coconut source)
                    if (_coconut.isinstance)(_coconut_match_temp_4, str):  #36 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_4  #36 (line in Coconut source)
                        if not _coconut_match_kwargs:  #36 (line in Coconut source)
                            _coconut_match_check_0 = True  #36 (line in Coconut source)
                if _coconut_match_check_0:  #36 (line in Coconut source)
                    x = _coconut_match_set_name_x  #36 (line in Coconut source)

                    return _coconut_tail_call_of(SQLText)(str(x))  #36 (line in Coconut source)

            if not _coconut_match_check_0:  #37 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #37 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #37 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #37 (line in Coconut source)
                    if (_coconut.isinstance)(_coconut_match_temp_5, (bytes, bytearray, memoryview)):  #37 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_5  #37 (line in Coconut source)
                        if not _coconut_match_kwargs:  #37 (line in Coconut source)
                            _coconut_match_check_0 = True  #37 (line in Coconut source)
                if _coconut_match_check_0:  #37 (line in Coconut source)
                    x = _coconut_match_set_name_x  #37 (line in Coconut source)

                    return _coconut_tail_call_of(SQLBlob)(bytes(x))  #37 (line in Coconut source)

            if not _coconut_match_check_0:  #38 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #38 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #38 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #38 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_6  #38 (line in Coconut source)
                    if not _coconut_match_kwargs:  #38 (line in Coconut source)
                        _coconut_match_check_0 = True  #38 (line in Coconut source)
                if _coconut_match_check_0:  #38 (line in Coconut source)
                    x = _coconut_match_set_name_x  #38 (line in Coconut source)
                    if x is None or (isinstance)(x, (Nothing, Null)):  #38 (line in Coconut source)

                        return _coconut_tail_call_of(SQLNull)()  #38 (line in Coconut source)
                    else:  #38 (line in Coconut source)
                        _coconut_match_check_0 = False  #38 (line in Coconut source)

            if not _coconut_match_check_0:  #39 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #39 (line in Coconut source)
                if _coconut_match_args_len == 1:  #39 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[0]  #39 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_7, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #39 (line in Coconut source)
                        _coconut_match_temp_8 = _coconut_match_fields(_coconut_match_temp_7, Just, 'Just', 1)  # type: _coconut_matched_fields  #39 (line in Coconut source)
                        if _coconut_match_temp_8 is not None:  #39 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_8[0]  #39 (line in Coconut source)
                            if not _coconut_match_kwargs:  #39 (line in Coconut source)
                                _coconut_match_check_0 = True  #39 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_8 is None:  #39 (line in Coconut source)
                            _coconut_match_check_0 = None  #39 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_7, Just, 'Just', 1, ())  #39 (line in Coconut source)
                if _coconut_match_check_0:  #39 (line in Coconut source)
                    x = _coconut_match_set_name_x  #39 (line in Coconut source)

                    try:  #39 (line in Coconut source)
                        _coconut_tre_check_0 = toField is _coconut_recursive_func_0  #39 (line in Coconut source)
                    except _coconut.NameError:  #39 (line in Coconut source)
                        _coconut_tre_check_0 = False  #39 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #39 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(x)  #39 (line in Coconut source)
                        continue  #39 (line in Coconut source)
                    else:  #39 (line in Coconut source)
                        return _coconut_tail_call_of(toField)(x)  #39 (line in Coconut source)


            if not _coconut_match_check_0:  #40 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #40 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #40 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #40 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_9, UTCTime):  #40 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_9  #40 (line in Coconut source)
                        if not _coconut_match_kwargs:  #40 (line in Coconut source)
                            _coconut_match_check_0 = True  #40 (line in Coconut source)
                if _coconut_match_check_0:  #40 (line in Coconut source)
                    x = _coconut_match_set_name_x  #40 (line in Coconut source)

                    return _coconut_tail_call_of(SQLText)(showUTCTime(x))  #40 (line in Coconut source)

            if not _coconut_match_check_0:  #41 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #41 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #41 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #41 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_10, Day):  #41 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_10  #41 (line in Coconut source)
                        if not _coconut_match_kwargs:  #41 (line in Coconut source)
                            _coconut_match_check_0 = True  #41 (line in Coconut source)
                if _coconut_match_check_0:  #41 (line in Coconut source)
                    x = _coconut_match_set_name_x  #41 (line in Coconut source)

                    return _coconut_tail_call_of(SQLText)(showDay(x))  #41 (line in Coconut source)

            if not _coconut_match_check_0:  #42 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #42 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #42 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #42 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_11, Wrapper):  #42 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_11  #42 (line in Coconut source)
                        if not _coconut_match_kwargs:  #42 (line in Coconut source)
                            _coconut_match_check_0 = True  #42 (line in Coconut source)
                if _coconut_match_check_0:  #42 (line in Coconut source)
                    x = _coconut_match_set_name_x  #42 (line in Coconut source)

                    try:  #42 (line in Coconut source)
                        _coconut_tre_check_0 = toField is _coconut_recursive_func_0  #42 (line in Coconut source)
                    except _coconut.NameError:  #42 (line in Coconut source)
                        _coconut_tre_check_0 = False  #42 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #42 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(x.unwrap())  #42 (line in Coconut source)
                        continue  #42 (line in Coconut source)
                    else:  #42 (line in Coconut source)
                        return _coconut_tail_call_of(toField)(x.unwrap())  #42 (line in Coconut source)


            if not _coconut_match_check_0:  #43 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #43 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #43 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #43 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_12  #43 (line in Coconut source)
                    if not _coconut_match_kwargs:  #43 (line in Coconut source)
                        _coconut_match_check_0 = True  #43 (line in Coconut source)
                if _coconut_match_check_0:  #43 (line in Coconut source)
                    x = _coconut_match_set_name_x  #43 (line in Coconut source)
                    if getattr(x, "_fields", None) == ():  #43 (line in Coconut source)

                        return _coconut_tail_call_of(SQLText)(type(x).__name__)  #43 (line in Coconut source)
                    else:  #43 (line in Coconut source)
                        _coconut_match_check_0 = False  #43 (line in Coconut source)

            if not _coconut_match_check_0:  #44 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #44 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #44 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #44 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_13  #44 (line in Coconut source)
                    if not _coconut_match_kwargs:  #44 (line in Coconut source)
                        _coconut_match_check_0 = True  #44 (line in Coconut source)
                if _coconut_match_check_0:  #44 (line in Coconut source)
                    x = _coconut_match_set_name_x  #44 (line in Coconut source)

                    return _coconut_tail_call_of(noInstance)("ToField", x)  #44 (line in Coconut source)



            if not _coconut_match_check_0:  #24 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def toField', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #24 (line in Coconut source)
            return None  #24 (line in Coconut source)

    _coconut_recursive_func_0 = toField  #24 (line in Coconut source)



__all__ = [  #47 (line in Coconut source)
    "toField",]  #48 (line in Coconut source)
