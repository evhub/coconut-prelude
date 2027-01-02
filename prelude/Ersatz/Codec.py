#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x7f66ad29

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../prelude-source/Ersatz/Codec.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Ersatz.Codec: from a solution to values, and from values to constants.

decode reads anything that's made of Bits: a tuple, a list, a dict, a Maybe, or
another Traversable of them, or a data type, whose fields are each decoded. For
a type of yours that stands for something else, define __decode__, a method that
takes a Solution and returns Maybe the value, and a static __encode__ method for
the other direction.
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



if TYPE_CHECKING:  #11 (line in Coconut source)
    import typing as T  #11 (line in Coconut source)
else:  #11 (line in Coconut source)
    try:  #11 (line in Coconut source)
        T = _coconut.typing  #11 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #11 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #11 (line in Coconut source)

from prelude.base import inttree  #13 (line in Coconut source)
from prelude.base.classes import _is_plain_tuple  #14 (line in Coconut source)
from prelude.base.classes import asTypeOf  #14 (line in Coconut source)
from prelude.base.foldable import traverse  #15 (line in Coconut source)
from prelude.base.instances import defines  #16 (line in Coconut source)
from prelude.base.instances import method  #16 (line in Coconut source)
from prelude.base.instances import noInstance  #16 (line in Coconut source)
from prelude.base.types import Either  #17 (line in Coconut source)
from prelude.base.types import either  #17 (line in Coconut source)
from prelude.base.types import Just  #17 (line in Coconut source)
from prelude.base.types import Left  #17 (line in Coconut source)
from prelude.base.types import Maybe  #17 (line in Coconut source)
from prelude.base.types import Nothing  #17 (line in Coconut source)
from prelude.base.types import nothing  #17 (line in Coconut source)
from prelude.base.types import Right  #17 (line in Coconut source)
from prelude.Ersatz.Bit import And  #18 (line in Coconut source)
from prelude.Ersatz.Bit import asBit  #18 (line in Coconut source)
from prelude.Ersatz.Bit import Bit  #18 (line in Coconut source)
from prelude.Ersatz.Bit import Mux  #18 (line in Coconut source)
from prelude.Ersatz.Bit import Not  #18 (line in Coconut source)
from prelude.Ersatz.Bit import Run  #18 (line in Coconut source)
from prelude.Ersatz.Bit import Var  #18 (line in Coconut source)
from prelude.Ersatz.Bit import Xor  #18 (line in Coconut source)
from prelude.Ersatz.Internal.Literal import Literal  #19 (line in Coconut source)
from prelude.Ersatz.Internal.Literal import literalFalse  #19 (line in Coconut source)
from prelude.Ersatz.Internal.Literal import literalTrue  #19 (line in Coconut source)
from prelude.Ersatz.Solution import Solution  #20 (line in Coconut source)
from prelude.typevars import TypeForm  #21 (line in Coconut source)
from prelude.util import field_types  #22 (line in Coconut source)
from prelude.util import type_parts  #22 (line in Coconut source)


if TYPE_CHECKING:  #25 (line in Coconut source)
    @_coconut_tco  #25 (line in Coconut source)
    def decode(solution: Solution, x: T.Any) -> Maybe[T.Any]:  #25 (line in Coconut source)
        """
    decode :: Codec a => Solution -> a -> Maybe (Decoded a)
    -- the value that a solution gives something. What it doesn't say anything about is false
    """  #25 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #36 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #37 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Bit, _coconut.typing.cast(Bit, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #31 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_0):  #31 (line in Coconut source)
            _coconut_case_x_0 = x  #31 (line in Coconut source)
            return Just(_value(solution, _coconut_case_x_0))  #31 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(Literal, _coconut.typing.cast(Literal, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #32 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_1):  #32 (line in Coconut source)
            _coconut_case_x_1 = x  #32 (line in Coconut source)
            return Just(_literal_value(solution, _coconut_case_x_1))  #32 (line in Coconut source)
        _coconut_case_x_2 = x  #33 (line in Coconut source)
        if (defines)(_coconut_case_x_2, "__decode__"):  #33 (line in Coconut source)
            return method(_coconut_case_x_2, "__decode__")(solution)  #33 (line in Coconut source)
        _coconut_case_x_3 = _coconut_sentinel  #34 (line in Coconut source)
        if (_coconut.isinstance)(_coconut_case_x_3, (bool, int, float, str)):  #34 (line in Coconut source)
            return Just(_coconut_case_x_3)  #34 (line in Coconut source)
        _coconut_case_item_0 = x  #35 (line in Coconut source)
        if _coconut.bool():  #35 (line in Coconut source)
            _coconut_case_x_4 = _coconut_sentinel  #35 (line in Coconut source)
            return _decode_all(solution, _coconut_case_x_4).__fmap__(tuple)  #35 (line in Coconut source)
        if _coconut.isinstance(x, Left):  #36 (line in Coconut source)
            _coconut_case_x_5 = _coconut_sentinel  #36 (line in Coconut source)
            return decode(solution, _coconut_case_x_5).__fmap__(Left)  #36 (line in Coconut source)
        if _coconut.isinstance(x, Right):  #37 (line in Coconut source)
            _coconut_case_x_6 = _coconut_sentinel  #37 (line in Coconut source)
            return decode(solution, _coconut_case_x_6).__fmap__(Right)  #37 (line in Coconut source)
        _coconut_case_x_7 = _coconut_sentinel  #38 (line in Coconut source)
        if (defines)(_coconut_case_x_7, "__traverse__") or not (_coconut.isinstance)(_coconut_case_x_7, tuple):  #38 (line in Coconut source)
            return ((asTypeOf)(traverse(_coconut_partial(decode, solution), _coconut_case_x_7), nothing))  #39 (line in Coconut source)
        _coconut_case_x_8 = _coconut_sentinel  #41 (line in Coconut source)
        return (  #41 (line in Coconut source)
            _decode_all(solution, tuple(_coconut_case_x_8)).__fmap__(lambda fields: type(_coconut_case_x_8)(*fields)))  #42 (line in Coconut source)


else:  #25 (line in Coconut source)
    @_coconut_tco  #25 (line in Coconut source)
    @_coconut_match_params('0 solution, x', {"solution": 'Solution', "x": 'T.Any', "return": 'Maybe[T.Any]'})  #25 (line in Coconut source)
    def decode(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #25 (line in Coconut source)
        """
    decode :: Codec a => Solution -> a -> Maybe (Decoded a)
    -- the value that a solution gives something. What it doesn't say anything about is false
    """  #25 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #25 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #25 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #25 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #25 (line in Coconut source)
        if not _coconut_match_check_0:  #31 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #31 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("solution" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #31 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("solution")  #31 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #31 (line in Coconut source)
                _coconut_match_set_name_solution = _coconut_match_temp_0  #31 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_1, Bit):  #31 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_1  #31 (line in Coconut source)
                    if not _coconut_match_kwargs:  #31 (line in Coconut source)
                        _coconut_match_check_0 = True  #31 (line in Coconut source)
            if _coconut_match_check_0:  #31 (line in Coconut source)
                solution = _coconut_match_set_name_solution  #31 (line in Coconut source)
                x = _coconut_match_set_name_x  #31 (line in Coconut source)

                return _coconut_tail_call_of(Just)(_value(solution, x))  #31 (line in Coconut source)

        if not _coconut_match_check_0:  #32 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #32 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("solution" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #32 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("solution")  #32 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #32 (line in Coconut source)
                _coconut_match_set_name_solution = _coconut_match_temp_2  #32 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_3, Literal):  #32 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_3  #32 (line in Coconut source)
                    if not _coconut_match_kwargs:  #32 (line in Coconut source)
                        _coconut_match_check_0 = True  #32 (line in Coconut source)
            if _coconut_match_check_0:  #32 (line in Coconut source)
                solution = _coconut_match_set_name_solution  #32 (line in Coconut source)
                x = _coconut_match_set_name_x  #32 (line in Coconut source)

                return _coconut_tail_call_of(Just)(_literal_value(solution, x))  #32 (line in Coconut source)

        if not _coconut_match_check_0:  #33 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #33 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("solution" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #33 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("solution")  #33 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #33 (line in Coconut source)
                _coconut_match_set_name_solution = _coconut_match_temp_4  #33 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_5  #33 (line in Coconut source)
                if not _coconut_match_kwargs:  #33 (line in Coconut source)
                    _coconut_match_check_0 = True  #33 (line in Coconut source)
            if _coconut_match_check_0:  #33 (line in Coconut source)
                solution = _coconut_match_set_name_solution  #33 (line in Coconut source)
                x = _coconut_match_set_name_x  #33 (line in Coconut source)
                if (defines)(x, "__decode__"):  #33 (line in Coconut source)

                    return _coconut_tail_call_of(method(x, "__decode__"))(solution)  #33 (line in Coconut source)
                else:  #33 (line in Coconut source)
                    _coconut_match_check_0 = False  #33 (line in Coconut source)

        if not _coconut_match_check_0:  #34 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #34 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #34 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #34 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_6  #34 (line in Coconut source)
                if not _coconut_match_kwargs:  #34 (line in Coconut source)
                    _coconut_match_check_0 = True  #34 (line in Coconut source)
            if _coconut_match_check_0:  #34 (line in Coconut source)
                x = _coconut_match_set_name_x  #34 (line in Coconut source)
                if (_coconut.isinstance)(x, (bool, int, float, str)):  #34 (line in Coconut source)

                    return _coconut_tail_call_of(Just)(x)  #34 (line in Coconut source)
                else:  #34 (line in Coconut source)
                    _coconut_match_check_0 = False  #34 (line in Coconut source)

        if not _coconut_match_check_0:  #35 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #35 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("solution" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #35 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("solution")  #35 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #35 (line in Coconut source)
                _coconut_match_set_name_solution = _coconut_match_temp_7  #35 (line in Coconut source)
                if (_is_plain_tuple)(_coconut_match_temp_8):  #35 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_8  #35 (line in Coconut source)
                    if not _coconut_match_kwargs:  #35 (line in Coconut source)
                        _coconut_match_check_0 = True  #35 (line in Coconut source)
            if _coconut_match_check_0:  #35 (line in Coconut source)
                solution = _coconut_match_set_name_solution  #35 (line in Coconut source)
                x = _coconut_match_set_name_x  #35 (line in Coconut source)

                return _coconut_tail_call_of(_decode_all(solution, x).__fmap__)(tuple)  #35 (line in Coconut source)

        if not _coconut_match_check_0:  #36 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #36 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("solution" not in _coconut_match_kwargs):  #36 (line in Coconut source)
                _coconut_match_set_name_solution = _coconut_match_args[0]  #36 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[1]  #36 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_9, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #36 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_fields(_coconut_match_temp_9, Left, 'Left', 1)  # type: _coconut_matched_fields  #36 (line in Coconut source)
                    if _coconut_match_temp_10 is not None:  #36 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_10[0]  #36 (line in Coconut source)
                        if not _coconut_match_kwargs:  #36 (line in Coconut source)
                            _coconut_match_check_0 = True  #36 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_10 is None:  #36 (line in Coconut source)
                        _coconut_match_check_0 = None  #36 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_9, Left, 'Left', 1, ())  #36 (line in Coconut source)
            if _coconut_match_check_0:  #36 (line in Coconut source)
                solution = _coconut_match_set_name_solution  #36 (line in Coconut source)
                x = _coconut_match_set_name_x  #36 (line in Coconut source)

                return _coconut_tail_call_of(decode(solution, x).__fmap__)(Left)  #36 (line in Coconut source)

        if not _coconut_match_check_0:  #37 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #37 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("solution" not in _coconut_match_kwargs):  #37 (line in Coconut source)
                _coconut_match_set_name_solution = _coconut_match_args[0]  #37 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[1]  #37 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_11, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #37 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_fields(_coconut_match_temp_11, Right, 'Right', 1)  # type: _coconut_matched_fields  #37 (line in Coconut source)
                    if _coconut_match_temp_12 is not None:  #37 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_12[0]  #37 (line in Coconut source)
                        if not _coconut_match_kwargs:  #37 (line in Coconut source)
                            _coconut_match_check_0 = True  #37 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_12 is None:  #37 (line in Coconut source)
                        _coconut_match_check_0 = None  #37 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_11, Right, 'Right', 1, ())  #37 (line in Coconut source)
            if _coconut_match_check_0:  #37 (line in Coconut source)
                solution = _coconut_match_set_name_solution  #37 (line in Coconut source)
                x = _coconut_match_set_name_x  #37 (line in Coconut source)

                return _coconut_tail_call_of(decode(solution, x).__fmap__)(Right)  #37 (line in Coconut source)

        if not _coconut_match_check_0:  #38 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #38 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("solution" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #38 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("solution")  #38 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #38 (line in Coconut source)
                _coconut_match_set_name_solution = _coconut_match_temp_13  #38 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_14  #38 (line in Coconut source)
                if not _coconut_match_kwargs:  #38 (line in Coconut source)
                    _coconut_match_check_0 = True  #38 (line in Coconut source)
            if _coconut_match_check_0:  #38 (line in Coconut source)
                solution = _coconut_match_set_name_solution  #38 (line in Coconut source)
                x = _coconut_match_set_name_x  #38 (line in Coconut source)
                if (defines)(x, "__traverse__") or not (_coconut.isinstance)(x, tuple):  #38 (line in Coconut source)

                    return _coconut_tail_call_of((asTypeOf))(traverse(_coconut_partial(decode, solution), x), nothing)  #39 (line in Coconut source)
                else:  #38 (line in Coconut source)
                    _coconut_match_check_0 = False  #38 (line in Coconut source)

        if not _coconut_match_check_0:  #41 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #41 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("solution" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #41 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("solution")  #41 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #41 (line in Coconut source)
                _coconut_match_set_name_solution = _coconut_match_temp_15  #41 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_16  #41 (line in Coconut source)
                if not _coconut_match_kwargs:  #41 (line in Coconut source)
                    _coconut_match_check_0 = True  #41 (line in Coconut source)
            if _coconut_match_check_0:  #41 (line in Coconut source)
                solution = _coconut_match_set_name_solution  #41 (line in Coconut source)
                x = _coconut_match_set_name_x  #41 (line in Coconut source)

                return _coconut_tail_call_of(_decode_all(solution, tuple(x)).__fmap__)(lambda fields: type(x)(*fields))  #42 (line in Coconut source)



        if not _coconut_match_check_0:  #25 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def decode', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #25 (line in Coconut source)




@_coconut_tco  #46 (line in Coconut source)
def _decode_all(solution: Solution, xs: _coconut.typing.Sequence[T.Any]) -> Maybe[_coconut.typing.Sequence[T.Any]]:  #46 (line in Coconut source)
    return _coconut_tail_call_of((asTypeOf))(traverse(_coconut_partial(decode, solution), list(xs)), nothing)  #47 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_decode_all)  #46 (line in Coconut source)


def _literal_value(solution: Solution, literal: Literal) -> bool:  #50 (line in Coconut source)
    _coconut_case_match_to_0 = solution.solutionLiteral(literal)  #51 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #52 (line in Coconut source)
    if TYPE_CHECKING:  #52 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #52 (line in Coconut source)
        _coconut_match_set_name_value = _coconut.unmatched  #52 (line in Coconut source)
        value = _coconut.unmatched  #52 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #52 (line in Coconut source)
        _coconut_match_temp_17 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #52 (line in Coconut source)
        if _coconut_match_temp_17 is not None:  #52 (line in Coconut source)
            _coconut_match_set_name_value = _coconut_match_temp_17[0]  #52 (line in Coconut source)
            _coconut_case_match_check_0 = True  #52 (line in Coconut source)
    if _coconut_case_match_check_0:  #52 (line in Coconut source)
        value = _coconut_match_set_name_value  #52 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #52 (line in Coconut source)
        return value  #52 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #53 (line in Coconut source)
        if TYPE_CHECKING:  #53 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #53 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #53 (line in Coconut source)
            _coconut_match_temp_18 = _coconut_match_fields(_coconut_case_match_to_0, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #53 (line in Coconut source)
            if _coconut_match_temp_18 is not None:  #53 (line in Coconut source)
                _coconut_case_match_check_0 = True  #53 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #53 (line in Coconut source)
            return literal.literalId < 0  #53 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #51 (line in Coconut source)
        if TYPE_CHECKING:  #51 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #51 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #51 (line in Coconut source)
                _coconut.match_already_handled()  #51 (line in Coconut source)
            else:  #51 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #51 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #51 (line in Coconut source)

    raise _coconut_MatchError('match solution.solutionLiteral(literal):', _coconut_case_match_to_0)  #51 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_literal_value)  #50 (line in Coconut source)


@_coconut_tco  #56 (line in Coconut source)
def _value(solution: Solution, x: Bit) -> bool:  #56 (line in Coconut source)
    return _coconut_tail_call_of(inttree.lookup)(id(x), _evaluate(solution, (x, None), None))  #57 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_value)  #56 (line in Coconut source)


@_coconut_tco  #60 (line in Coconut source)
def _evaluate(solution: Solution, todo: T.Any, values: T.Any) -> T.Any:  #60 (line in Coconut source)
    """Work out the Bits in todo (a linked list), and the parts of them, by their ids."""  #61 (line in Coconut source)
    while True:  #60 (line in Coconut source)
        if todo is None:  #62 (line in Coconut source)
            return values  #63 (line in Coconut source)
        x, rest = todo  #64 (line in Coconut source)
        if inttree.lookup(id(x), values) is not None:  #65 (line in Coconut source)
            try:  #66 (line in Coconut source)
                _coconut_tre_check_0 = _evaluate is _coconut_recursive_func_0  #66 (line in Coconut source)
            except _coconut.NameError:  #66 (line in Coconut source)
                _coconut_tre_check_0 = False  #66 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #66 (line in Coconut source)
                (solution, todo, values,) = (solution, rest, values,)  #66 (line in Coconut source)
                continue  #66 (line in Coconut source)
            else:  #66 (line in Coconut source)
                return _coconut_tail_call_of(_evaluate)(solution, rest, values)  #66 (line in Coconut source)

        _coconut_match_to_0 = solution.solutionStableName(x)  #67 (line in Coconut source)
        _coconut_match_check_1 = False  #67 (line in Coconut source)
        if TYPE_CHECKING:  #67 (line in Coconut source)
            _coconut_match_set_name_known = _coconut.unmatched  #67 (line in Coconut source)
            known = _coconut.unmatched  #67 (line in Coconut source)
        if _coconut.isinstance(_coconut_match_to_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #67 (line in Coconut source)
            _coconut_match_temp_19 = _coconut_match_fields(_coconut_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #67 (line in Coconut source)
            if _coconut_match_temp_19 is not None:  #67 (line in Coconut source)
                _coconut_match_set_name_known = _coconut_match_temp_19[0]  #67 (line in Coconut source)
                _coconut_match_check_1 = True  #67 (line in Coconut source)
        if _coconut_match_check_1:  #67 (line in Coconut source)
            known = _coconut_match_set_name_known  #67 (line in Coconut source)
        if _coconut_match_check_1:  #67 (line in Coconut source)
            try:  #68 (line in Coconut source)
                _coconut_tre_check_0 = _evaluate is _coconut_recursive_func_0  #68 (line in Coconut source)
            except _coconut.NameError:  #68 (line in Coconut source)
                _coconut_tre_check_0 = False  #68 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #68 (line in Coconut source)
                (solution, todo, values,) = (solution, rest, inttree.insert(id(x), known, values),)  #68 (line in Coconut source)
                continue  #68 (line in Coconut source)
            else:  #68 (line in Coconut source)
                return _coconut_tail_call_of(_evaluate)(solution, rest, inttree.insert(id(x), known, values))  #68 (line in Coconut source)

        needed = _needed(x, lambda y: inttree.lookup(id(y), values))  #69 (line in Coconut source)
        if not (isinstance)(x, Var):  #74 (line in Coconut source)
            if (_coconut.isinstance)(needed, bool):  #72 (line in Coconut source)
                return _coconut_tail_call_of(_evaluate)(solution, rest, inttree.insert(id(x), needed, values))  #71 (line in Coconut source)
            return _coconut_tail_call_of(_evaluate)(solution, (needed, todo), values)  #73 (line in Coconut source)
        return _coconut_tail_call_of(_evaluate)(  #75 (line in Coconut source)
                solution,  #76 (line in Coconut source)
                rest,  #77 (line in Coconut source)
                inttree.insert(id(x), _literal_value(solution, x.literal), values))  #78 (line in Coconut source)
        return None  #60 (line in Coconut source)


_coconut_recursive_func_0 = _evaluate  #60 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_evaluate)  #60 (line in Coconut source)


if TYPE_CHECKING:  #83 (line in Coconut source)
    @_coconut_tco  #83 (line in Coconut source)
    def _needed(x: Bit, value: _coconut.typing.Callable[[Bit], _coconut.typing.Optional[bool]]) -> T.Any:  #83 (line in Coconut source)
        """A Bit's value, or else a part of it whose value is needed first."""  #83 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #83 (line in Coconut source)
            if _coconut.isinstance(x, _coconut.unhandled_data_type(And, 1)[0] or And) or _coconut.isinstance(x, _coconut.unhandled_data_type(Xor, 2)[0] or Xor) or _coconut.isinstance(x, _coconut.unhandled_data_type(Mux, 3)[0] or Mux) or _coconut.isinstance(x, _coconut.unhandled_data_type(Not, 1)[0] or Not) or _coconut.isinstance(x, _coconut.unhandled_data_type(Run, 1)[0] or Run) or _coconut.isinstance(x, _coconut.unhandled_data_type(Var, 1)[0] or Var):  #83 (line in Coconut source)
                pass  #83 (line in Coconut source)
            else:  #83 (line in Coconut source)
                _coconut.match_must_be_total(x)  #83 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, And, 'And', 1)  # type: _coconut_matched_fields  #86 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Xor, 'Xor', 2)  # type: _coconut_matched_fields  #91 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, Mux, 'Mux', 3)  # type: _coconut_matched_fields  #94 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, Not, 'Not', 1)  # type: _coconut_matched_fields  #98 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, Run, 'Run', 1)  # type: _coconut_matched_fields  #99 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, Var, 'Var', 1)  # type: _coconut_matched_fields  #100 (line in Coconut source)
        if _coconut.isinstance(x, And):  #86 (line in Coconut source)
            xs = _coconut.data_fields_tuple(_coconut.fields_of(And)(x))[0]  #86 (line in Coconut source)
            return (  #88 (line in Coconut source)
                False  #87 (line in Coconut source)
                if any((value(y) is False for y in xs))  #88 (line in Coconut source)
                else next((y for y in xs if value(y) is None), True))  #89 (line in Coconut source)
        if _coconut.isinstance(x, Xor):  #91 (line in Coconut source)
            _coconut_case_y_0 = _coconut.data_fields_tuple(_coconut.fields_of(Xor)(x))[0]  #91 (line in Coconut source)
            _coconut_case_z_0 = _coconut.data_fields_tuple(_coconut.fields_of(Xor)(x))[1]  #91 (line in Coconut source)
            return (_coconut_case_y_0 if value(_coconut_case_y_0) is None else _coconut_case_z_0 if value(_coconut_case_z_0) is None else value(_coconut_case_y_0) != value(_coconut_case_z_0))  #92 (line in Coconut source)
        if _coconut.isinstance(x, Mux):  #94 (line in Coconut source)
            _coconut_case_y_1 = _coconut.data_fields_tuple(_coconut.fields_of(Mux)(x))[0]  #94 (line in Coconut source)
            _coconut_case_z_1 = _coconut.data_fields_tuple(_coconut.fields_of(Mux)(x))[1]  #94 (line in Coconut source)
            s = _coconut.data_fields_tuple(_coconut.fields_of(Mux)(x))[2]  #94 (line in Coconut source)
            _coconut_where_chosen_0 = None if value(s) is None else _coconut_case_z_1 if value(s) else _coconut_case_y_1  #97 (line in Coconut source)
            return (s if _coconut_where_chosen_0 is None else _coconut_where_chosen_0 if value(_coconut_where_chosen_0) is None else value(_coconut_where_chosen_0))  #95 (line in Coconut source)

        if _coconut.isinstance(x, Not):  #98 (line in Coconut source)
            _coconut_case_y_2 = _coconut.data_fields_tuple(_coconut.fields_of(Not)(x))[0]  #98 (line in Coconut source)
            return _coconut_case_y_2 if value(_coconut_case_y_2) is None else not value(_coconut_case_y_2)  #98 (line in Coconut source)
        if _coconut.isinstance(x, Run):  #99 (line in Coconut source)
            return False  #99 (line in Coconut source)
        if _coconut.isinstance(x, Var):  #100 (line in Coconut source)
            return False  #100 (line in Coconut source)


        raise _coconut.NotImplementedError  #83 (line in Coconut source)
else:  #83 (line in Coconut source)
    @_coconut_tco  #83 (line in Coconut source)
    @_coconut_match_params('1 x, value', {"x": 'Bit', "value": '_coconut.typing.Callable[[Bit], _coconut.typing.Optional[bool]]', "return": 'T.Any'})  #83 (line in Coconut source)
    def _needed(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #83 (line in Coconut source)
        """A Bit's value, or else a part of it whose value is needed first."""  #83 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #83 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #83 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #83 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #83 (line in Coconut source)
        if not _coconut_match_check_2:  #86 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #86 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("value" in _coconut_match_kwargs)):  #86 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[0]  #86 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("value")  #86 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_20, And if TYPE_CHECKING or _coconut_type(And) is _coconut_type else _coconut_checkable(And)):  #86 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_fields(_coconut_match_temp_20, And, 'And', 1)  # type: _coconut_matched_fields  #86 (line in Coconut source)
                    _coconut_match_set_name_value = _coconut_match_temp_21  #86 (line in Coconut source)
                    if _coconut_match_temp_22 is not None:  #86 (line in Coconut source)
                        _coconut_match_set_name_xs = _coconut_match_temp_22[0]  #86 (line in Coconut source)
                        if not _coconut_match_kwargs:  #86 (line in Coconut source)
                            _coconut_match_check_2 = True  #86 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_22 is None:  #86 (line in Coconut source)
                        _coconut_match_check_2 = None  #86 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_20, And, 'And', 1, ())  #86 (line in Coconut source)
            if _coconut_match_check_2:  #86 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #86 (line in Coconut source)
                value = _coconut_match_set_name_value  #86 (line in Coconut source)

                return (  #88 (line in Coconut source)
                    False  #87 (line in Coconut source)
                    if any((value(y) is False for y in xs))  #88 (line in Coconut source)
                    else next((y for y in xs if value(y) is None), True))  #89 (line in Coconut source)

        if not _coconut_match_check_2:  #91 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #91 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("value" in _coconut_match_kwargs)):  #91 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[0]  #91 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("value")  #91 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_23, Xor if TYPE_CHECKING or _coconut_type(Xor) is _coconut_type else _coconut_checkable(Xor)):  #91 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_fields(_coconut_match_temp_23, Xor, 'Xor', 2)  # type: _coconut_matched_fields  #91 (line in Coconut source)
                    _coconut_match_set_name_value = _coconut_match_temp_24  #91 (line in Coconut source)
                    if _coconut_match_temp_25 is not None:  #91 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_25[0]  #91 (line in Coconut source)
                        _coconut_match_set_name_z = _coconut_match_temp_25[1]  #91 (line in Coconut source)
                        if not _coconut_match_kwargs:  #91 (line in Coconut source)
                            _coconut_match_check_2 = True  #91 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_25 is None:  #91 (line in Coconut source)
                        _coconut_match_check_2 = None  #91 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_23, Xor, 'Xor', 2, ())  #91 (line in Coconut source)
            if _coconut_match_check_2:  #91 (line in Coconut source)
                y = _coconut_match_set_name_y  #91 (line in Coconut source)
                z = _coconut_match_set_name_z  #91 (line in Coconut source)
                value = _coconut_match_set_name_value  #91 (line in Coconut source)

                return (y if value(y) is None else z if value(z) is None else value(y) != value(z))  #92 (line in Coconut source)

        if not _coconut_match_check_2:  #94 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #94 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("value" in _coconut_match_kwargs)):  #94 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[0]  #94 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("value")  #94 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_26, Mux if TYPE_CHECKING or _coconut_type(Mux) is _coconut_type else _coconut_checkable(Mux)):  #94 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_fields(_coconut_match_temp_26, Mux, 'Mux', 3)  # type: _coconut_matched_fields  #94 (line in Coconut source)
                    _coconut_match_set_name_value = _coconut_match_temp_27  #94 (line in Coconut source)
                    if _coconut_match_temp_28 is not None:  #94 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_28[0]  #94 (line in Coconut source)
                        _coconut_match_set_name_z = _coconut_match_temp_28[1]  #94 (line in Coconut source)
                        _coconut_match_set_name_s = _coconut_match_temp_28[2]  #94 (line in Coconut source)
                        if not _coconut_match_kwargs:  #94 (line in Coconut source)
                            _coconut_match_check_2 = True  #94 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_28 is None:  #94 (line in Coconut source)
                        _coconut_match_check_2 = None  #94 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_26, Mux, 'Mux', 3, ())  #94 (line in Coconut source)
            if _coconut_match_check_2:  #94 (line in Coconut source)
                y = _coconut_match_set_name_y  #94 (line in Coconut source)
                z = _coconut_match_set_name_z  #94 (line in Coconut source)
                s = _coconut_match_set_name_s  #94 (line in Coconut source)
                value = _coconut_match_set_name_value  #94 (line in Coconut source)

                _coconut_where_chosen_0 = None if value(s) is None else z if value(s) else y  #97 (line in Coconut source)
                if _coconut_where_chosen_0 is None:  #95 (line in Coconut source)
                    return s  #95 (line in Coconut source)
                if value(_coconut_where_chosen_0) is None:  #95 (line in Coconut source)
                    return _coconut_where_chosen_0  #95 (line in Coconut source)
                return _coconut_tail_call_of(value)(_coconut_where_chosen_0)  #95 (line in Coconut source)


        if not _coconut_match_check_2:  #98 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #98 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("value" in _coconut_match_kwargs)):  #98 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[0]  #98 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("value")  #98 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_29, Not if TYPE_CHECKING or _coconut_type(Not) is _coconut_type else _coconut_checkable(Not)):  #98 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_fields(_coconut_match_temp_29, Not, 'Not', 1)  # type: _coconut_matched_fields  #98 (line in Coconut source)
                    _coconut_match_set_name_value = _coconut_match_temp_30  #98 (line in Coconut source)
                    if _coconut_match_temp_31 is not None:  #98 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_31[0]  #98 (line in Coconut source)
                        if not _coconut_match_kwargs:  #98 (line in Coconut source)
                            _coconut_match_check_2 = True  #98 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_31 is None:  #98 (line in Coconut source)
                        _coconut_match_check_2 = None  #98 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_29, Not, 'Not', 1, ())  #98 (line in Coconut source)
            if _coconut_match_check_2:  #98 (line in Coconut source)
                y = _coconut_match_set_name_y  #98 (line in Coconut source)
                value = _coconut_match_set_name_value  #98 (line in Coconut source)

                return y if value(y) is None else not value(y)  #98 (line in Coconut source)

        if not _coconut_match_check_2:  #99 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #99 (line in Coconut source)
            if _coconut_match_args_len == 2:  #99 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[0]  #99 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_32, Run if TYPE_CHECKING or _coconut_type(Run) is _coconut_type else _coconut_checkable(Run)):  #99 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_match_fields(_coconut_match_temp_32, Run, 'Run', 1)  # type: _coconut_matched_fields  #99 (line in Coconut source)
                    if _coconut_match_temp_33 is not None:  #99 (line in Coconut source)
                        if not _coconut_match_kwargs:  #99 (line in Coconut source)
                            _coconut_match_check_2 = True  #99 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_33 is None:  #99 (line in Coconut source)
                        _coconut_match_check_2 = None  #99 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_32, Run, 'Run', 1, ())  #99 (line in Coconut source)
            if _coconut_match_check_2:  #99 (line in Coconut source)

                return False  #99 (line in Coconut source)

        if not _coconut_match_check_2:  #100 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #100 (line in Coconut source)
            if _coconut_match_args_len == 2:  #100 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[0]  #100 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_34, Var if TYPE_CHECKING or _coconut_type(Var) is _coconut_type else _coconut_checkable(Var)):  #100 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_fields(_coconut_match_temp_34, Var, 'Var', 1)  # type: _coconut_matched_fields  #100 (line in Coconut source)
                    if _coconut_match_temp_35 is not None:  #100 (line in Coconut source)
                        if not _coconut_match_kwargs:  #100 (line in Coconut source)
                            _coconut_match_check_2 = True  #100 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_35 is None:  #100 (line in Coconut source)
                        _coconut_match_check_2 = None  #100 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_34, Var, 'Var', 1, ())  #100 (line in Coconut source)
            if _coconut_match_check_2:  #100 (line in Coconut source)

                return False  #100 (line in Coconut source)



        if not _coconut_match_check_2:  #83 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _needed', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_1)  #83 (line in Coconut source)




_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #103 (line in Coconut source)

@_coconut_tco  #107 (line in Coconut source)
def encode(tp: TypeForm[_coconut_typevar_A_0], x: T.Any) -> _coconut_typevar_A_0:  #103 (line in Coconut source)
    """
    encode :: Codec a => Decoded a -> a
    -- a constant of type tp: encode(Bit, True), encode(Bits, 5), or encode(type Bit[], [True])
    """  #107 (line in Coconut source)
    _coconut_where_origin_0, _coconut_where_args_0 = type_parts(tp)  #109 (line in Coconut source)


    return _coconut_tail_call_of(_encode)(_coconut_where_origin_0, _coconut_where_args_0, x)  #108 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(encode)  #103 (line in Coconut source)


if TYPE_CHECKING:  #112 (line in Coconut source)
    @_coconut_tco  #112 (line in Coconut source)
    def _encode(origin: T.Any, args: T.Tuple[T.Any, ...], x: T.Any) -> T.Any:  #112 (line in Coconut source)

        _coconut_case_tp_0 = origin  #114 (line in Coconut source)
        _coconut_case_x_9 = x  #114 (line in Coconut source)
        if _coconut_case_tp_0 is Bit:  #114 (line in Coconut source)
            return asBit(_coconut_case_x_9)  #114 (line in Coconut source)
        _coconut_case_tp_1 = origin  #115 (line in Coconut source)
        _coconut_case_x_10 = x  #115 (line in Coconut source)
        if _coconut_case_tp_1 is Literal:  #115 (line in Coconut source)
            return literalTrue if _coconut_case_x_10 else literalFalse  #115 (line in Coconut source)
        _coconut_case_tp_2 = origin  #116 (line in Coconut source)
        _coconut_case_x_11 = x  #116 (line in Coconut source)
        if (defines)(_coconut_case_tp_2, "__encode__"):  #116 (line in Coconut source)
            return method(_coconut_case_tp_2, "__encode__")(_coconut_case_x_11)  #116 (line in Coconut source)
        _coconut_case_tp_3 = _coconut_sentinel  #117 (line in Coconut source)
        _coconut_case_x_12 = x  #117 (line in Coconut source)
        if _coconut_case_tp_3 in (bool, int, float, str):  #117 (line in Coconut source)
            return _coconut_case_x_12  #117 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((args,)))  #118 (line in Coconut source)
        _coconut_case_item_1 = args  #118 (line in Coconut source)
        if _coconut.bool():  #118 (line in Coconut source)
            _coconut_case_tp_4 = _coconut_sentinel  #118 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, _coconut.abc.Sequence)  #118 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_1) == 2  #118 (line in Coconut source)
            arg = _coconut_case_item_1[0]  # pyright: ignore[reportGeneralTypeIssues]  #118 (line in Coconut source)
            rest = _coconut_case_item_1[1]  # pyright: ignore[reportGeneralTypeIssues]  #118 (line in Coconut source)
            _coconut_case_x_13 = x  #118 (line in Coconut source)
            if _coconut_case_tp_4 is tuple and rest is ...:  #118 (line in Coconut source)
                return tuple(_coconut.map(_coconut_partial(encode, arg), _coconut_case_x_13))  #118 (line in Coconut source)
        _coconut_case_tp_5 = _coconut_case_args_0 = _coconut_sentinel  #119 (line in Coconut source)
        _coconut_case_x_14 = x  #119 (line in Coconut source)
        if _coconut_case_tp_5 is tuple:  #119 (line in Coconut source)
            return tuple(map(encode, _coconut_case_args_0, _coconut_case_x_14))  #119 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((args,)))  #120 (line in Coconut source)
        _coconut_case_item_2 = args  #120 (line in Coconut source)
        if _coconut.bool():  #120 (line in Coconut source)
            _coconut_case_tp_6 = right = _coconut_sentinel  #120 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, _coconut.abc.Sequence)  #120 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_2) == 2  #120 (line in Coconut source)
            left = _coconut_case_item_2[0]  # pyright: ignore[reportGeneralTypeIssues]  #120 (line in Coconut source)
            _coconut_case_x_15 = x  #120 (line in Coconut source)
            if _coconut_case_tp_6 is Either:  #120 (line in Coconut source)
                return (either(_coconut_base_compose(_coconut_partial(encode, left), (Left, 0, False)), _coconut_base_compose(_coconut_partial(encode, right), (Right, 0, False)), _coconut_case_x_15))  #121 (line in Coconut source)
        _coconut_case_tp_7 = _coconut_case_args_1 = _coconut_sentinel  #123 (line in Coconut source)
        _coconut_case_x_16 = x  #123 (line in Coconut source)
        if (hasattr)(_coconut_case_tp_7, "_fields"):  #123 (line in Coconut source)
            return _coconut_case_tp_7(*map(encode, field_types(_coconut_case_tp_7, _coconut_case_args_1).values(), tuple(_coconut_case_x_16)))  #124 (line in Coconut source)
        _coconut_case_args_2 = _coconut_sentinel  #126 (line in Coconut source)
        _coconut_case_x_17 = x  #126 (line in Coconut source)
        if _coconut_case_args_2:  #126 (line in Coconut source)
            return fmap(_coconut_partial(encode, _coconut_case_args_2[-1]), _coconut_case_x_17)  #126 (line in Coconut source)
        _coconut_case_tp_8 = _coconut_sentinel  #127 (line in Coconut source)
        return noInstance("Codec", _coconut_case_tp_8)  #127 (line in Coconut source)


else:  #112 (line in Coconut source)
    @_coconut_tco  #112 (line in Coconut source)
    @_coconut_match_params('1 origin, args, x', {"origin": 'T.Any', "args": 'T.Tuple[T.Any, ...]', "x": 'T.Any', "return": 'T.Any'})  #112 (line in Coconut source)
    def _encode(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #112 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #112 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #112 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #112 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #112 (line in Coconut source)
        if not _coconut_match_check_3:  #114 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #114 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("tp" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #114 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_args[0]  #114 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #114 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_36  #114 (line in Coconut source)
                if not _coconut_match_kwargs:  #114 (line in Coconut source)
                    _coconut_match_check_3 = True  #114 (line in Coconut source)
            if _coconut_match_check_3:  #114 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #114 (line in Coconut source)
                x = _coconut_match_set_name_x  #114 (line in Coconut source)
                if tp is Bit:  #114 (line in Coconut source)

                    return _coconut_tail_call_of(asBit)(x)  #114 (line in Coconut source)
                else:  #114 (line in Coconut source)
                    _coconut_match_check_3 = False  #114 (line in Coconut source)

        if not _coconut_match_check_3:  #115 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #115 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("tp" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #115 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_args[0]  #115 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #115 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_37  #115 (line in Coconut source)
                if not _coconut_match_kwargs:  #115 (line in Coconut source)
                    _coconut_match_check_3 = True  #115 (line in Coconut source)
            if _coconut_match_check_3:  #115 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #115 (line in Coconut source)
                x = _coconut_match_set_name_x  #115 (line in Coconut source)
                if tp is Literal:  #115 (line in Coconut source)

                    return literalTrue if x else literalFalse  #115 (line in Coconut source)
                else:  #115 (line in Coconut source)
                    _coconut_match_check_3 = False  #115 (line in Coconut source)

        if not _coconut_match_check_3:  #116 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #116 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("tp" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #116 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_args[0]  #116 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #116 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_38  #116 (line in Coconut source)
                if not _coconut_match_kwargs:  #116 (line in Coconut source)
                    _coconut_match_check_3 = True  #116 (line in Coconut source)
            if _coconut_match_check_3:  #116 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #116 (line in Coconut source)
                x = _coconut_match_set_name_x  #116 (line in Coconut source)
                if (defines)(tp, "__encode__"):  #116 (line in Coconut source)

                    return _coconut_tail_call_of(method(tp, "__encode__"))(x)  #116 (line in Coconut source)
                else:  #116 (line in Coconut source)
                    _coconut_match_check_3 = False  #116 (line in Coconut source)

        if not _coconut_match_check_3:  #117 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #117 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("tp" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #117 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_args[0]  #117 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #117 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_39  #117 (line in Coconut source)
                if not _coconut_match_kwargs:  #117 (line in Coconut source)
                    _coconut_match_check_3 = True  #117 (line in Coconut source)
            if _coconut_match_check_3:  #117 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #117 (line in Coconut source)
                x = _coconut_match_set_name_x  #117 (line in Coconut source)
                if tp in (bool, int, float, str):  #117 (line in Coconut source)

                    return x  #117 (line in Coconut source)
                else:  #117 (line in Coconut source)
                    _coconut_match_check_3 = False  #117 (line in Coconut source)

        if not _coconut_match_check_3:  #118 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #118 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("tp" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #118 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_args[0]  #118 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[1]  #118 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #118 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_40, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_40, _coconut.list) or _coconut.isinstance(_coconut_match_temp_40, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_40, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_40) == 2):  #118 (line in Coconut source)
                    _coconut_match_set_name_arg = _coconut_match_temp_40[0]  #118 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_40[1]  #118 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_41  #118 (line in Coconut source)
                    if not _coconut_match_kwargs:  #118 (line in Coconut source)
                        _coconut_match_check_3 = True  #118 (line in Coconut source)
            if _coconut_match_check_3:  #118 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #118 (line in Coconut source)
                arg = _coconut_match_set_name_arg  #118 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #118 (line in Coconut source)
                x = _coconut_match_set_name_x  #118 (line in Coconut source)
                if tp is tuple and rest is ...:  #118 (line in Coconut source)
                    if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_40, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_40, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_40, _coconut.str_like_types)):  #118 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(tp, (arg, rest), x if tp is tuple and rest is ...)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #118 (line in Coconut source)

                    return tuple(_coconut.map(_coconut_partial(encode, arg), x))  #118 (line in Coconut source)
                else:  #118 (line in Coconut source)
                    _coconut_match_check_3 = False  #118 (line in Coconut source)

        if not _coconut_match_check_3:  #119 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #119 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #119 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #119 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #119 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #119 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_42  #119 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_43  #119 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_44  #119 (line in Coconut source)
                if not _coconut_match_kwargs:  #119 (line in Coconut source)
                    _coconut_match_check_3 = True  #119 (line in Coconut source)
            if _coconut_match_check_3:  #119 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #119 (line in Coconut source)
                args = _coconut_match_set_name_args  #119 (line in Coconut source)
                x = _coconut_match_set_name_x  #119 (line in Coconut source)
                if tp is tuple:  #119 (line in Coconut source)

                    return tuple(map(encode, args, x))  #119 (line in Coconut source)
                else:  #119 (line in Coconut source)
                    _coconut_match_check_3 = False  #119 (line in Coconut source)

        if not _coconut_match_check_3:  #120 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #120 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("tp" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #120 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_args[0]  #120 (line in Coconut source)
                _coconut_match_temp_45 = _coconut_match_args[1]  #120 (line in Coconut source)
                _coconut_match_temp_46 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #120 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_45, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_45, _coconut.list) or _coconut.isinstance(_coconut_match_temp_45, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_45, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_45) == 2):  #120 (line in Coconut source)
                    _coconut_match_set_name_left = _coconut_match_temp_45[0]  #120 (line in Coconut source)
                    _coconut_match_set_name_right = _coconut_match_temp_45[1]  #120 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_46  #120 (line in Coconut source)
                    if not _coconut_match_kwargs:  #120 (line in Coconut source)
                        _coconut_match_check_3 = True  #120 (line in Coconut source)
            if _coconut_match_check_3:  #120 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #120 (line in Coconut source)
                left = _coconut_match_set_name_left  #120 (line in Coconut source)
                right = _coconut_match_set_name_right  #120 (line in Coconut source)
                x = _coconut_match_set_name_x  #120 (line in Coconut source)
                if tp is Either:  #120 (line in Coconut source)
                    if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_45, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_45, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_45, _coconut.str_like_types)):  #120 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(tp, (left, right), x if tp is Either)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #120 (line in Coconut source)

                    return _coconut_tail_call_of(either)(_coconut_base_compose(_coconut_partial(encode, left), (Left, 0, False)), _coconut_base_compose(_coconut_partial(encode, right), (Right, 0, False)), x)  #121 (line in Coconut source)
                else:  #120 (line in Coconut source)
                    _coconut_match_check_3 = False  #120 (line in Coconut source)

        if not _coconut_match_check_3:  #123 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #123 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #123 (line in Coconut source)
                _coconut_match_temp_47 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #123 (line in Coconut source)
                _coconut_match_temp_48 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #123 (line in Coconut source)
                _coconut_match_temp_49 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #123 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_47  #123 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_48  #123 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_49  #123 (line in Coconut source)
                if not _coconut_match_kwargs:  #123 (line in Coconut source)
                    _coconut_match_check_3 = True  #123 (line in Coconut source)
            if _coconut_match_check_3:  #123 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #123 (line in Coconut source)
                args = _coconut_match_set_name_args  #123 (line in Coconut source)
                x = _coconut_match_set_name_x  #123 (line in Coconut source)
                if (hasattr)(tp, "_fields"):  #123 (line in Coconut source)

                    return _coconut_tail_call_of(tp)(  #123 (line in Coconut source)
                        *map(encode, field_types(tp, args).values(), tuple(x)))  #124 (line in Coconut source)
                else:  #123 (line in Coconut source)
                    _coconut_match_check_3 = False  #123 (line in Coconut source)

        if not _coconut_match_check_3:  #126 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #126 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #126 (line in Coconut source)
                _coconut_match_temp_50 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #126 (line in Coconut source)
                _coconut_match_temp_51 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #126 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_50  #126 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_51  #126 (line in Coconut source)
                if not _coconut_match_kwargs:  #126 (line in Coconut source)
                    _coconut_match_check_3 = True  #126 (line in Coconut source)
            if _coconut_match_check_3:  #126 (line in Coconut source)
                args = _coconut_match_set_name_args  #126 (line in Coconut source)
                x = _coconut_match_set_name_x  #126 (line in Coconut source)
                if args:  #126 (line in Coconut source)

                    return fmap(_coconut_partial(encode, args[-1]), x)  #126 (line in Coconut source)
                else:  #126 (line in Coconut source)
                    _coconut_match_check_3 = False  #126 (line in Coconut source)

        if not _coconut_match_check_3:  #127 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #127 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("tp" not in _coconut_match_kwargs):  #127 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_args[0]  #127 (line in Coconut source)
                if not _coconut_match_kwargs:  #127 (line in Coconut source)
                    _coconut_match_check_3 = True  #127 (line in Coconut source)
            if _coconut_match_check_3:  #127 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #127 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("Codec", tp)  #127 (line in Coconut source)



        if _coconut_match_check_3 is False:  #112 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _encode', _coconut_match_args, _coconut_match_kwargs)  #112 (line in Coconut source)




__all__ = ["decode", "encode", "Solution"]  #130 (line in Coconut source)
