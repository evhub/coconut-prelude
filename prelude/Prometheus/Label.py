#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xf4f19cf6

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../prelude-source/Prometheus/Label.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Prometheus.Label (from the prometheus-client package): what tells the metrics
of a vector apart.

A label is a str, or a tuple of strs. The names of a vector's labels and their
values have the same type, so that if ("method", "status") are the names, a
label is something like ("GET", "200").
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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



if TYPE_CHECKING:  #10 (line in Coconut source)
    import typing as T  #10 (line in Coconut source)
else:  #10 (line in Coconut source)
    try:  #10 (line in Coconut source)
        T = _coconut.typing  #10 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #10 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #10 (line in Coconut source)

from prelude.base.types import Unit  #12 (line in Coconut source)
from prelude.base.types import error  #12 (line in Coconut source)


if TYPE_CHECKING:  #15 (line in Coconut source)
    LabelPairs = _coconut.TypeAliasType("LabelPairs", '_coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]')  # type: _coconut.typing.TypeAlias  #15 (line in Coconut source)
else:  #15 (line in Coconut source)
    LabelPairs = _coconut_type_alias('LabelPairs', '_coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]', _coconut.globals())  #15 (line in Coconut source)


if TYPE_CHECKING:  #17 (line in Coconut source)
    Label0 = _coconut.TypeAliasType("Label0", 'Unit')  # type: _coconut.typing.TypeAlias  #17 (line in Coconut source)
else:  #17 (line in Coconut source)
    Label0 = _coconut_type_alias('Label0', 'Unit', _coconut.globals())  #17 (line in Coconut source)

if TYPE_CHECKING:  #18 (line in Coconut source)
    Label1 = _coconut.TypeAliasType("Label1", 'str')  # type: _coconut.typing.TypeAlias  #18 (line in Coconut source)
else:  #18 (line in Coconut source)
    Label1 = _coconut_type_alias('Label1', 'str', _coconut.globals())  #18 (line in Coconut source)

if TYPE_CHECKING:  #19 (line in Coconut source)
    Label2 = _coconut.TypeAliasType("Label2", '(_coconut.typing.Tuple[str, str])')  # type: _coconut.typing.TypeAlias  #19 (line in Coconut source)
else:  #19 (line in Coconut source)
    Label2 = _coconut_type_alias('Label2', '(_coconut.typing.Tuple[str, str])', _coconut.globals())  #19 (line in Coconut source)

if TYPE_CHECKING:  #20 (line in Coconut source)
    Label3 = _coconut.TypeAliasType("Label3", '(_coconut.typing.Tuple[str, str, str])')  # type: _coconut.typing.TypeAlias  #20 (line in Coconut source)
else:  #20 (line in Coconut source)
    Label3 = _coconut_type_alias('Label3', '(_coconut.typing.Tuple[str, str, str])', _coconut.globals())  #20 (line in Coconut source)

if TYPE_CHECKING:  #21 (line in Coconut source)
    Label4 = _coconut.TypeAliasType("Label4", '(_coconut.typing.Tuple[str, str, str, str])')  # type: _coconut.typing.TypeAlias  #21 (line in Coconut source)
else:  #21 (line in Coconut source)
    Label4 = _coconut_type_alias('Label4', '(_coconut.typing.Tuple[str, str, str, str])', _coconut.globals())  #21 (line in Coconut source)

if TYPE_CHECKING:  #22 (line in Coconut source)
    Label5 = _coconut.TypeAliasType("Label5", '(_coconut.typing.Tuple[str, str, str, str, str])')  # type: _coconut.typing.TypeAlias  #22 (line in Coconut source)
else:  #22 (line in Coconut source)
    Label5 = _coconut_type_alias('Label5', '(_coconut.typing.Tuple[str, str, str, str, str])', _coconut.globals())  #22 (line in Coconut source)

if TYPE_CHECKING:  #23 (line in Coconut source)
    Label6 = _coconut.TypeAliasType("Label6", '(_coconut.typing.Tuple[str, str, str, str, str, str])')  # type: _coconut.typing.TypeAlias  #23 (line in Coconut source)
else:  #23 (line in Coconut source)
    Label6 = _coconut_type_alias('Label6', '(_coconut.typing.Tuple[str, str, str, str, str, str])', _coconut.globals())  #23 (line in Coconut source)

if TYPE_CHECKING:  #24 (line in Coconut source)
    Label7 = _coconut.TypeAliasType("Label7", '(_coconut.typing.Tuple[str, str, str, str, str, str, str])')  # type: _coconut.typing.TypeAlias  #24 (line in Coconut source)
else:  #24 (line in Coconut source)
    Label7 = _coconut_type_alias('Label7', '(_coconut.typing.Tuple[str, str, str, str, str, str, str])', _coconut.globals())  #24 (line in Coconut source)

if TYPE_CHECKING:  #25 (line in Coconut source)
    Label8 = _coconut.TypeAliasType("Label8", '(_coconut.typing.Tuple[str, str, str, str, str, str, str, str])')  # type: _coconut.typing.TypeAlias  #25 (line in Coconut source)
else:  #25 (line in Coconut source)
    Label8 = _coconut_type_alias('Label8', '(_coconut.typing.Tuple[str, str, str, str, str, str, str, str])', _coconut.globals())  #25 (line in Coconut source)

if TYPE_CHECKING:  #26 (line in Coconut source)
    Label9 = _coconut.TypeAliasType("Label9", '(_coconut.typing.Tuple[str, str, str, str, str, str, str, str, str])')  # type: _coconut.typing.TypeAlias  #26 (line in Coconut source)
else:  #26 (line in Coconut source)
    Label9 = _coconut_type_alias('Label9', '(_coconut.typing.Tuple[str, str, str, str, str, str, str, str, str])', _coconut.globals())  #26 (line in Coconut source)


#: class Ord l => Label l
if TYPE_CHECKING:  #29 (line in Coconut source)
    Label = _coconut.TypeAliasType("Label", '_coconut.typing.Union[str, T.Tuple[str, ...]]')  # type: _coconut.typing.TypeAlias  #29 (line in Coconut source)
else:  #29 (line in Coconut source)
    Label = _coconut_type_alias('Label', '_coconut.typing.Union[str, T.Tuple[str, ...]]', _coconut.globals())  #29 (line in Coconut source)



if TYPE_CHECKING:  #32 (line in Coconut source)
    @_coconut_tco  #32 (line in Coconut source)
    def labelPairs(keys: Label, values: Label) -> LabelPairs:  #32 (line in Coconut source)
        """
    labelPairs :: Label l => l -> l -> LabelPairs
    -- each label's name with its value
    """  #32 (line in Coconut source)

        if _coconut.isinstance(keys, str) and _coconut.isinstance(values, str):  #38 (line in Coconut source)
            key = keys  #38 (line in Coconut source)
            value = values  #38 (line in Coconut source)
            return [(key, value),]  #38 (line in Coconut source)
        if _coconut.isinstance(keys, tuple) and _coconut.isinstance(values, tuple):  #39 (line in Coconut source)
            _coconut_case_keys_0 = keys  #39 (line in Coconut source)
            _coconut_case_values_0 = values  #39 (line in Coconut source)
            if len(_coconut_case_keys_0) == len(_coconut_case_values_0):  #39 (line in Coconut source)
                return [*zip(_coconut_case_keys_0, _coconut_case_values_0),]  #40 (line in Coconut source)
        return error(f"The labels {values!r} aren't values for {keys!r}.")  #43 (line in Coconut source)


else:  #32 (line in Coconut source)
    @_coconut_tco  #32 (line in Coconut source)
    @_coconut_match_params('0 keys, values', {"keys": 'Label', "values": 'Label', "return": 'LabelPairs'})  #32 (line in Coconut source)
    def labelPairs(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #32 (line in Coconut source)
        """
    labelPairs :: Label l => l -> l -> LabelPairs
    -- each label's name with its value
    """  #32 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #32 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #32 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #32 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #32 (line in Coconut source)
        if not _coconut_match_check_0:  #38 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #38 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("key" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("value" in _coconut_match_kwargs)):  #38 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("key")  #38 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("value")  #38 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_0, str)) and ((str is _coconut.str or _coconut_match_fields(_coconut_match_temp_0, str, 'str', 0) is not None)) and (_coconut.isinstance(_coconut_match_temp_1, str)) and ((str is _coconut.str or _coconut_match_fields(_coconut_match_temp_1, str, 'str', 0) is not None)):  #38 (line in Coconut source)
                    _coconut_match_set_name_key = _coconut_match_temp_0  #38 (line in Coconut source)
                    _coconut_match_set_name_value = _coconut_match_temp_1  #38 (line in Coconut source)
                    if not _coconut_match_kwargs:  #38 (line in Coconut source)
                        _coconut_match_check_0 = True  #38 (line in Coconut source)
            if _coconut_match_check_0:  #38 (line in Coconut source)
                key = _coconut_match_set_name_key  #38 (line in Coconut source)
                value = _coconut_match_set_name_value  #38 (line in Coconut source)

                return [(key, value),]  #38 (line in Coconut source)

        if not _coconut_match_check_0:  #39 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #39 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("keys" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("values" in _coconut_match_kwargs)):  #39 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("keys")  #39 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("values")  #39 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_2, tuple)) and ((tuple is _coconut.tuple or _coconut_match_fields(_coconut_match_temp_2, tuple, 'tuple', 0) is not None)) and (_coconut.isinstance(_coconut_match_temp_3, tuple)) and ((tuple is _coconut.tuple or _coconut_match_fields(_coconut_match_temp_3, tuple, 'tuple', 0) is not None)):  #39 (line in Coconut source)
                    _coconut_match_set_name_keys = _coconut_match_temp_2  #39 (line in Coconut source)
                    _coconut_match_set_name_values = _coconut_match_temp_3  #39 (line in Coconut source)
                    if not _coconut_match_kwargs:  #39 (line in Coconut source)
                        _coconut_match_check_0 = True  #39 (line in Coconut source)
            if _coconut_match_check_0:  #39 (line in Coconut source)
                keys = _coconut_match_set_name_keys  #39 (line in Coconut source)
                values = _coconut_match_set_name_values  #39 (line in Coconut source)
                if len(keys) == len(values):  #39 (line in Coconut source)

                    return [*zip(keys, values),]  #40 (line in Coconut source)
                else:  #39 (line in Coconut source)
                    _coconut_match_check_0 = False  #39 (line in Coconut source)

        if not _coconut_match_check_0:  #42 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #42 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("keys" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("values" in _coconut_match_kwargs)):  #42 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("keys")  #42 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("values")  #42 (line in Coconut source)
                _coconut_match_set_name_keys = _coconut_match_temp_4  #42 (line in Coconut source)
                _coconut_match_set_name_values = _coconut_match_temp_5  #42 (line in Coconut source)
                if not _coconut_match_kwargs:  #42 (line in Coconut source)
                    _coconut_match_check_0 = True  #42 (line in Coconut source)
            if _coconut_match_check_0:  #42 (line in Coconut source)
                keys = _coconut_match_set_name_keys  #42 (line in Coconut source)
                values = _coconut_match_set_name_values  #42 (line in Coconut source)

                return _coconut_tail_call_of(error)(f"The labels {values!r} aren't values for {keys!r}.")  #43 (line in Coconut source)



        if _coconut_match_check_0 is False:  #32 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def labelPairs', _coconut_match_args, _coconut_match_kwargs)  #32 (line in Coconut source)




__all__ = [  #46 (line in Coconut source)
    "LabelPairs",  #47 (line in Coconut source)
    "Label0",  #48 (line in Coconut source)
    "Label1",  #49 (line in Coconut source)
    "Label2",  #50 (line in Coconut source)
    "Label3",  #51 (line in Coconut source)
    "Label4",  #52 (line in Coconut source)
    "Label5",  #53 (line in Coconut source)
    "Label6",  #54 (line in Coconut source)
    "Label7",  #55 (line in Coconut source)
    "Label8",  #56 (line in Coconut source)
    "Label9",  #57 (line in Coconut source)
    "Label",  #58 (line in Coconut source)
    "labelPairs"]  #59 (line in Coconut source)
