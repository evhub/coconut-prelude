#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xc68b6b42

# Compiled with Coconut version 3.4.0-post_dev140
# This file was compiled from ../../../prelude-source/Data/Avro/JSON.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Avro.JSON (the avro package): values in Avro's JSON, in which something in a
union has the name of its type with it: {"string": "a"}.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev140', '39', True)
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

from prelude.base.types import Either  #8 (line in Coconut source)
from prelude.Data.Aeson import Value  #9 (line in Coconut source)
from prelude.Data.Avro.Schema.Schema import DNull  #10 (line in Coconut source)
from prelude.Data.Avro.Schema.Schema import DUnion  #10 (line in Coconut source)
from prelude.Data.Avro.Schema.Schema import DefaultValue  #10 (line in Coconut source)
from prelude.Data.Avro.Schema.Schema import Null  #10 (line in Coconut source)
from prelude.Data.Avro.Schema.Schema import Resolve  #10 (line in Coconut source)
from prelude.Data.Avro.Schema.Schema import Schema  #10 (line in Coconut source)
from prelude.Data.Avro.Schema.Schema import SchemaError  #10 (line in Coconut source)
from prelude.Data.Avro.Schema.Schema import attempt  #10 (line in Coconut source)
from prelude.Data.Avro.Schema.Schema import extractBindings  #10 (line in Coconut source)
from prelude.Data.Avro.Schema.Schema import in_namespace_of  #10 (line in Coconut source)
from prelude.Data.Avro.Schema.Schema import option_name  #10 (line in Coconut source)
from prelude.Data.Avro.Schema.Schema import parse_value  #10 (line in Coconut source)
from prelude.Data.Avro.Schema.Schema import plain_json  #10 (line in Coconut source)
from prelude.Data.Avro.Schema.Schema import renderFullname  #10 (line in Coconut source)
from prelude.Data.Avro.Schema.Schema import resolved  #10 (line in Coconut source)


@_coconut_tco  #29 (line in Coconut source)
def decodeAvroJSON(schema: Schema, json: Value) -> Either[str, DefaultValue]:  #29 (line in Coconut source)
    """
    decodeAvroJSON :: Schema -> Value -> Result DefaultValue
    -- (toJSON gives the same JSON back)
    """  #33 (line in Coconut source)
    return _coconut_tail_call_of(attempt)(lambda: parse_value(  #34 (line in Coconut source)
        _in_union, _coconut_partial(resolved, extractBindings(schema)), schema, plain_json(json)))  #35 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeAvroJSON)  #29 (line in Coconut source)


if TYPE_CHECKING:  #39 (line in Coconut source)
    @_coconut_tco  #39 (line in Coconut source)
    def _in_union(env: Resolve, options: T.Tuple[Schema, ...], v: T.Any) -> DefaultValue:  #39 (line in Coconut source)

        _coconut_case_item_0 = v  #41 (line in Coconut source)
        if _coconut.bool():  #41 (line in Coconut source)
            assert _coconut_case_item_0 is None  #41 (line in Coconut source)
            if Null() in options:  #41 (line in Coconut source)
                return DUnion(options, Null(), DNull())  #41 (line in Coconut source)
        _coconut_case_item_1 = v  #42 (line in Coconut source)
        if _coconut.bool():  #42 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, dict)  #42 (line in Coconut source)
            _coconut_case_v_0 = _coconut_case_item_1  #42 (line in Coconut source)
            if len(_coconut_case_v_0) == 1:  #42 (line in Coconut source)
                name, inner = next(iter(_coconut_case_v_0.items()))  #43 (line in Coconut source)
                found = [  #44 (line in Coconut source)
                    option for option in options  #45 (line in Coconut source)
                    if option_name(option) in (name, renderFullname(in_namespace_of(None, name)))]  #46 (line in Coconut source)
                if not found:  #48 (line in Coconut source)
                    raise SchemaError(f"{name!r} isn't in the union of {_names(options)}")  #49 (line in Coconut source)
                return DUnion(options, found[0], parse_value(_in_union, env, found[0], inner))  #50 (line in Coconut source)
        raise SchemaError(  #52 (line in Coconut source)
            f"expected an object with one key for the union of {_names(options)}, but got {v!r}")  #53 (line in Coconut source)


else:  #39 (line in Coconut source)
    @_coconut_tco  #39 (line in Coconut source)
    @_coconut_match_params('0 env, options, v', {"env": 'Resolve', "options": 'T.Tuple[Schema, ...]', "v": 'T.Any', "return": 'DefaultValue'})  #39 (line in Coconut source)
    def _in_union(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #39 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #39 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #39 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #39 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #39 (line in Coconut source)
        if not _coconut_match_check_0:  #41 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("options" not in _coconut_match_kwargs):  #41 (line in Coconut source)
                if _coconut_match_args[2] is None:  #41 (line in Coconut source)
                    _coconut_match_set_name_options = _coconut_match_args[1]  #41 (line in Coconut source)
                    if not _coconut_match_kwargs:  #41 (line in Coconut source)
                        _coconut_match_check_0 = True  #41 (line in Coconut source)
            if _coconut_match_check_0:  #41 (line in Coconut source)
                options = _coconut_match_set_name_options  #41 (line in Coconut source)
                if Null() in options:  #41 (line in Coconut source)

                    return _coconut_tail_call_of(DUnion)(options, Null(), DNull())  #41 (line in Coconut source)
                else:  #41 (line in Coconut source)
                    _coconut_match_check_0 = False  #41 (line in Coconut source)

        if not _coconut_match_check_0:  #42 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #42 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("env" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("options" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("v" in _coconut_match_kwargs)):  #42 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("env")  #42 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("options")  #42 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("v")  #42 (line in Coconut source)
                _coconut_match_set_name_env = _coconut_match_temp_0  #42 (line in Coconut source)
                _coconut_match_set_name_options = _coconut_match_temp_1  #42 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_2, dict):  #42 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_temp_2  #42 (line in Coconut source)
                    if not _coconut_match_kwargs:  #42 (line in Coconut source)
                        _coconut_match_check_0 = True  #42 (line in Coconut source)
            if _coconut_match_check_0:  #42 (line in Coconut source)
                env = _coconut_match_set_name_env  #42 (line in Coconut source)
                options = _coconut_match_set_name_options  #42 (line in Coconut source)
                v = _coconut_match_set_name_v  #42 (line in Coconut source)
                if len(v) == 1:  #42 (line in Coconut source)

                    name, inner = next(iter(v.items()))  #43 (line in Coconut source)
                    found = [  #44 (line in Coconut source)
                        option for option in options  #45 (line in Coconut source)
                        if option_name(option) in (name, renderFullname(in_namespace_of(None, name)))]  #46 (line in Coconut source)
                    if not found:  #48 (line in Coconut source)
                        raise SchemaError(f"{name!r} isn't in the union of {_names(options)}")  #49 (line in Coconut source)
                    return _coconut_tail_call_of(DUnion)(options, found[0], parse_value(_in_union, env, found[0], inner))  #50 (line in Coconut source)
                else:  #42 (line in Coconut source)
                    _coconut_match_check_0 = False  #42 (line in Coconut source)

        if not _coconut_match_check_0:  #51 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #51 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("options" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("v" in _coconut_match_kwargs)):  #51 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("options")  #51 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("v")  #51 (line in Coconut source)
                _coconut_match_set_name_options = _coconut_match_temp_3  #51 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_match_temp_4  #51 (line in Coconut source)
                if not _coconut_match_kwargs:  #51 (line in Coconut source)
                    _coconut_match_check_0 = True  #51 (line in Coconut source)
            if _coconut_match_check_0:  #51 (line in Coconut source)
                options = _coconut_match_set_name_options  #51 (line in Coconut source)
                v = _coconut_match_set_name_v  #51 (line in Coconut source)

                raise SchemaError(  #52 (line in Coconut source)
                    f"expected an object with one key for the union of {_names(options)}, but got {v!r}")  #53 (line in Coconut source)



        if _coconut_match_check_0 is False:  #39 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _in_union', _coconut_match_args, _coconut_match_kwargs)  #39 (line in Coconut source)




def _names(options: _coconut.typing.Iterable[Schema]) -> str:  #57 (line in Coconut source)
    return ", ".join(map(option_name, options))  #57 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_names)  #57 (line in Coconut source)


__all__ = [  #60 (line in Coconut source)
    "decodeAvroJSON",]  #61 (line in Coconut source)
