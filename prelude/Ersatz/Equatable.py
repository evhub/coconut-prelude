#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xb354fc95

# Compiled with Coconut version 3.4.0-post_dev140
# This file was compiled from ../../prelude-source/Ersatz/Equatable.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Ersatz.Equatable: whether things are equal, as a Bit.

=== works on Bits, tuples, lists, dicts, and data types whose fields it works on, and on
ordinary values, which are equal or aren't. For a type of yours that has another
kind of equality, define __equatable__, which takes another value and returns a Bit.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev140', '39', True)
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



if TYPE_CHECKING:  #9 (line in Coconut source)
    import typing as T  #9 (line in Coconut source)
else:  #9 (line in Coconut source)
    try:  #9 (line in Coconut source)
        T = _coconut.typing  #9 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #9 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #9 (line in Coconut source)

from prelude.base.classes import _is_plain_tuple  #11 (line in Coconut source)
from prelude.base.foldable import toList  #12 (line in Coconut source)
from prelude.base.instances import defines  #13 (line in Coconut source)
from prelude.base.instances import method  #13 (line in Coconut source)
from prelude.base.types import Either  #14 (line in Coconut source)
from prelude.Ersatz.Bit import and_  #15 (line in Coconut source)
from prelude.Ersatz.Bit import asBit  #15 (line in Coconut source)
from prelude.Ersatz.Bit import Bit  #15 (line in Coconut source)
from prelude.Ersatz.Bit import bool_  #15 (line in Coconut source)
from prelude.Ersatz.Bit import false  #15 (line in Coconut source)
from prelude.Ersatz.Bit import not_  #15 (line in Coconut source)
from prelude.Ersatz.Bit import xor  #15 (line in Coconut source)
from prelude.Data.Tree import Tree  #16 (line in Coconut source)




def fieldsOf(x: T.Any) -> T.Tuple[T.Any, ...]:  #23 (line in Coconut source)
    """What a tuple or a data type holds."""  #24 (line in Coconut source)
    return tuple(tuple.__iter__(x))  #25 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fieldsOf)  #23 (line in Coconut source)


def isRecord(x: T.Any) -> bool:  #28 (line in Coconut source)
    """Whether something is compared field by field, rather than as a list of elements."""  #29 (line in Coconut source)
    return (_coconut.isinstance)(x, tuple) and (  #30 (line in Coconut source)
        (_is_plain_tuple)(x) or  #31 (line in Coconut source)
        (isinstance)(x, (Either, Tree)) or  #32 (line in Coconut source)
        not (defines)(x, "__toList__"))  #33 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isRecord)  #28 (line in Coconut source)


@_coconut_tco  #37 (line in Coconut source)
def isList(x: T.Any) -> bool:  #37 (line in Coconut source)
    if TYPE_CHECKING:  #37 (line in Coconut source)
        return not (_coconut.isinstance)(x, (str, bytes)) and ((_coconut.isinstance)(  #37 (line in Coconut source)
            x, list) or (defines)(x, "__toList__"))  #38 (line in Coconut source)
    else:  #37 (line in Coconut source)
        if (_coconut.isinstance)(x, (str, bytes)):  #37 (line in Coconut source)
            return False  #37 (line in Coconut source)
        _coconut_tail_operand_0 = (_coconut.isinstance)(x, list)  #38 (line in Coconut source)
        if _coconut_tail_operand_0:  #38 (line in Coconut source)
            return _coconut_tail_operand_0  #38 (line in Coconut source)
        return _coconut_tail_call_of((defines))(x, "__toList__")  #38 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(isList)  #37 (line in Coconut source)


if TYPE_CHECKING:  #42 (line in Coconut source)
    @_coconut_tco  #42 (line in Coconut source)
    def equals(x: T.Any, y: T.Any) -> Bit:  #42 (line in Coconut source)
        """
    (===) :: Equatable t => t -> t -> Bit
    """  #42 (line in Coconut source)

        _coconut_case_x_0 = x  #47 (line in Coconut source)
        _coconut_case_y_0 = y  #47 (line in Coconut source)
        if (isinstance)(_coconut_case_x_0, Bit) or (isinstance)(_coconut_case_y_0, Bit):  #47 (line in Coconut source)
            return ~(asBit(_coconut_case_x_0) ^ asBit(_coconut_case_y_0))  #47 (line in Coconut source)
        _coconut_case_x_1 = x  #48 (line in Coconut source)
        _coconut_case_y_1 = y  #48 (line in Coconut source)
        if (defines)(_coconut_case_x_1, "__equatable__"):  #48 (line in Coconut source)
            return method(_coconut_case_x_1, "__equatable__")(_coconut_case_y_1)  #48 (line in Coconut source)
        _coconut_case_x_2 = _coconut_sentinel  #49 (line in Coconut source)
        _coconut_case_y_2 = y  #49 (line in Coconut source)
        if (defines)(_coconut_case_y_2, "__equatable__"):  #49 (line in Coconut source)
            return method(_coconut_case_y_2, "__equatable__")(_coconut_case_x_2)  #49 (line in Coconut source)
        _coconut_case_x_3 = _coconut_case_y_3 = _coconut_sentinel  #50 (line in Coconut source)
        if (isinstance)(_coconut_case_x_3, T.Mapping):  #50 (line in Coconut source)
            return (and_([(_coconut_op_U3d_U3d_U3d)(_coconut_case_x_3[key], _coconut_case_y_3[key]) for key in _coconut_case_x_3]) if _coconut_case_x_3.keys() == _coconut_case_y_3.keys() else false)  #51 (line in Coconut source)
        _coconut_case_x_4 = _coconut_case_y_4 = _coconut_sentinel  #53 (line in Coconut source)
        if (isRecord)(_coconut_case_x_4):  #53 (line in Coconut source)
            return (_all_equal(fieldsOf(_coconut_case_x_4), fieldsOf(_coconut_case_y_4)) if type(_coconut_case_x_4) is type(_coconut_case_y_4) else false)  #54 (line in Coconut source)
        _coconut_case_x_5 = _coconut_case_y_5 = _coconut_sentinel  #56 (line in Coconut source)
        if (isList)(_coconut_case_x_5):  #56 (line in Coconut source)
            return _all_equal(list(toList(_coconut_case_x_5)), list(toList(_coconut_case_y_5)))  #56 (line in Coconut source)
        _coconut_case_x_6 = _coconut_case_y_6 = _coconut_sentinel  #57 (line in Coconut source)
        return bool_(_coconut_case_x_6 == _coconut_case_y_6)  #57 (line in Coconut source)


else:  #42 (line in Coconut source)
    @_coconut_tco  #42 (line in Coconut source)
    @_coconut_match_params('0 x, y', {"x": 'T.Any', "y": 'T.Any', "return": 'Bit'})  #42 (line in Coconut source)
    def equals(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #42 (line in Coconut source)
        """
    (===) :: Equatable t => t -> t -> Bit
    """  #42 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #42 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #42 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #42 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #42 (line in Coconut source)
        if not _coconut_match_check_0:  #47 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #47 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #47 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #47 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #47 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_0  #47 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_1  #47 (line in Coconut source)
                if not _coconut_match_kwargs:  #47 (line in Coconut source)
                    _coconut_match_check_0 = True  #47 (line in Coconut source)
            if _coconut_match_check_0:  #47 (line in Coconut source)
                x = _coconut_match_set_name_x  #47 (line in Coconut source)
                y = _coconut_match_set_name_y  #47 (line in Coconut source)
                if (isinstance)(x, Bit) or (isinstance)(y, Bit):  #47 (line in Coconut source)

                    return ~(asBit(x) ^ asBit(y))  #47 (line in Coconut source)
                else:  #47 (line in Coconut source)
                    _coconut_match_check_0 = False  #47 (line in Coconut source)

        if not _coconut_match_check_0:  #48 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #48 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #48 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #48 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #48 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_2  #48 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_3  #48 (line in Coconut source)
                if not _coconut_match_kwargs:  #48 (line in Coconut source)
                    _coconut_match_check_0 = True  #48 (line in Coconut source)
            if _coconut_match_check_0:  #48 (line in Coconut source)
                x = _coconut_match_set_name_x  #48 (line in Coconut source)
                y = _coconut_match_set_name_y  #48 (line in Coconut source)
                if (defines)(x, "__equatable__"):  #48 (line in Coconut source)

                    return _coconut_tail_call_of(method(x, "__equatable__"))(y)  #48 (line in Coconut source)
                else:  #48 (line in Coconut source)
                    _coconut_match_check_0 = False  #48 (line in Coconut source)

        if not _coconut_match_check_0:  #49 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #49 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #49 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #49 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #49 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_4  #49 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_5  #49 (line in Coconut source)
                if not _coconut_match_kwargs:  #49 (line in Coconut source)
                    _coconut_match_check_0 = True  #49 (line in Coconut source)
            if _coconut_match_check_0:  #49 (line in Coconut source)
                x = _coconut_match_set_name_x  #49 (line in Coconut source)
                y = _coconut_match_set_name_y  #49 (line in Coconut source)
                if (defines)(y, "__equatable__"):  #49 (line in Coconut source)

                    return _coconut_tail_call_of(method(y, "__equatable__"))(x)  #49 (line in Coconut source)
                else:  #49 (line in Coconut source)
                    _coconut_match_check_0 = False  #49 (line in Coconut source)

        if not _coconut_match_check_0:  #50 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #50 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #50 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #50 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #50 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_6  #50 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_7  #50 (line in Coconut source)
                if not _coconut_match_kwargs:  #50 (line in Coconut source)
                    _coconut_match_check_0 = True  #50 (line in Coconut source)
            if _coconut_match_check_0:  #50 (line in Coconut source)
                x = _coconut_match_set_name_x  #50 (line in Coconut source)
                y = _coconut_match_set_name_y  #50 (line in Coconut source)
                if (isinstance)(x, T.Mapping):  #50 (line in Coconut source)

                    if x.keys() == y.keys():  #51 (line in Coconut source)
                        return _coconut_tail_call_of(and_)([(_coconut_op_U3d_U3d_U3d)(x[key], y[key]) for key in x])  #51 (line in Coconut source)
                    return false  #51 (line in Coconut source)
                else:  #50 (line in Coconut source)
                    _coconut_match_check_0 = False  #50 (line in Coconut source)

        if not _coconut_match_check_0:  #53 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #53 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #53 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #53 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #53 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_8  #53 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_9  #53 (line in Coconut source)
                if not _coconut_match_kwargs:  #53 (line in Coconut source)
                    _coconut_match_check_0 = True  #53 (line in Coconut source)
            if _coconut_match_check_0:  #53 (line in Coconut source)
                x = _coconut_match_set_name_x  #53 (line in Coconut source)
                y = _coconut_match_set_name_y  #53 (line in Coconut source)
                if (isRecord)(x):  #53 (line in Coconut source)

                    if type(x) is type(y):  #54 (line in Coconut source)
                        return _coconut_tail_call_of(_all_equal)(fieldsOf(x), fieldsOf(y))  #54 (line in Coconut source)
                    return false  #54 (line in Coconut source)
                else:  #53 (line in Coconut source)
                    _coconut_match_check_0 = False  #53 (line in Coconut source)

        if not _coconut_match_check_0:  #56 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #56 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #56 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #56 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #56 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_10  #56 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_11  #56 (line in Coconut source)
                if not _coconut_match_kwargs:  #56 (line in Coconut source)
                    _coconut_match_check_0 = True  #56 (line in Coconut source)
            if _coconut_match_check_0:  #56 (line in Coconut source)
                x = _coconut_match_set_name_x  #56 (line in Coconut source)
                y = _coconut_match_set_name_y  #56 (line in Coconut source)
                if (isList)(x):  #56 (line in Coconut source)

                    return _coconut_tail_call_of(_all_equal)(list(toList(x)), list(toList(y)))  #56 (line in Coconut source)
                else:  #56 (line in Coconut source)
                    _coconut_match_check_0 = False  #56 (line in Coconut source)

        if not _coconut_match_check_0:  #57 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #57 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #57 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #57 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #57 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_12  #57 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_13  #57 (line in Coconut source)
                if not _coconut_match_kwargs:  #57 (line in Coconut source)
                    _coconut_match_check_0 = True  #57 (line in Coconut source)
            if _coconut_match_check_0:  #57 (line in Coconut source)
                x = _coconut_match_set_name_x  #57 (line in Coconut source)
                y = _coconut_match_set_name_y  #57 (line in Coconut source)

                return _coconut_tail_call_of(bool_)(x == y)  #57 (line in Coconut source)



        if _coconut_match_check_0 is False:  #42 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def equals', _coconut_match_args, _coconut_match_kwargs)  #42 (line in Coconut source)




@_coconut_tco  #60 (line in Coconut source)
def _all_equal(xs: _coconut.typing.Sequence[T.Any], ys: _coconut.typing.Sequence[T.Any]) -> Bit:  #60 (line in Coconut source)
    if len(xs) == len(ys):  #61 (line in Coconut source)
        return _coconut_tail_call_of(and_)([(_coconut_op_U3d_U3d_U3d)(x, y) for x, y in zip(xs, ys)])  #61 (line in Coconut source)
    return false  #61 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_all_equal)  #60 (line in Coconut source)


if TYPE_CHECKING:  #64 (line in Coconut source)
    @_coconut_tco  #64 (line in Coconut source)
    def differs(x: T.Any, y: T.Any) -> Bit:  #64 (line in Coconut source)
        """
    (/==) :: Equatable t => t -> t -> Bit
    """  #64 (line in Coconut source)

        _coconut_case_x_7 = x  #69 (line in Coconut source)
        _coconut_case_y_7 = y  #69 (line in Coconut source)
        if (isinstance)(_coconut_case_x_7, Bit):  #69 (line in Coconut source)
            return xor(_coconut_case_x_7, asBit(_coconut_case_y_7))  #69 (line in Coconut source)
        return not_((_coconut_op_U3d_U3d_U3d)(x, y))  #70 (line in Coconut source)


else:  #64 (line in Coconut source)
    @_coconut_tco  #64 (line in Coconut source)
    @_coconut_match_params('0 x, y', {"x": 'T.Any', "y": 'T.Any', "return": 'Bit'})  #64 (line in Coconut source)
    def differs(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #64 (line in Coconut source)
        """
    (/==) :: Equatable t => t -> t -> Bit
    """  #64 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #64 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #64 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #64 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #64 (line in Coconut source)
        if not _coconut_match_check_1:  #69 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #69 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #69 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #69 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #69 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_14  #69 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_15  #69 (line in Coconut source)
                if not _coconut_match_kwargs:  #69 (line in Coconut source)
                    _coconut_match_check_1 = True  #69 (line in Coconut source)
            if _coconut_match_check_1:  #69 (line in Coconut source)
                x = _coconut_match_set_name_x  #69 (line in Coconut source)
                y = _coconut_match_set_name_y  #69 (line in Coconut source)
                if (isinstance)(x, Bit):  #69 (line in Coconut source)

                    return _coconut_tail_call_of(xor)(x, asBit(y))  #69 (line in Coconut source)
                else:  #69 (line in Coconut source)
                    _coconut_match_check_1 = False  #69 (line in Coconut source)

        if not _coconut_match_check_1:  #70 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #70 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #70 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #70 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #70 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_16  #70 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_17  #70 (line in Coconut source)
                if not _coconut_match_kwargs:  #70 (line in Coconut source)
                    _coconut_match_check_1 = True  #70 (line in Coconut source)
            if _coconut_match_check_1:  #70 (line in Coconut source)
                x = _coconut_match_set_name_x  #70 (line in Coconut source)
                y = _coconut_match_set_name_y  #70 (line in Coconut source)

                return _coconut_tail_call_of(not_)((_coconut_op_U3d_U3d_U3d)(x, y))  #70 (line in Coconut source)



        if _coconut_match_check_1 is False:  #64 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def differs', _coconut_match_args, _coconut_match_kwargs)  #64 (line in Coconut source)




_coconut_op_U3d_U3d_U3d = equals  #73 (line in Coconut source)
_coconut_op_U2f_U3d_U3d = differs  #74 (line in Coconut source)


__all__ = ["_coconut_op_U3d_U3d_U3d", "_coconut_op_U2f_U3d_U3d", "equals", "differs"]  #77 (line in Coconut source)
