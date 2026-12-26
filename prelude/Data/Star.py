#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x2b44e329

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/Data/Star.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Star: semirings with a Kleene star, which is the sum of all of the
powers of a value: one + a + a*a + .... The star of a relation is what it
can reach in any number of steps.

Instances: bools, (), tuples, functions into one, and Mod2 and
Data.Semiring.Tropical. Other types implement __star__ or __aplus__.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType]
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_StdlibProtocol, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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

from prelude.base.instances import defines  #12 (line in Coconut source)
from prelude.base.instances import method  #12 (line in Coconut source)
from prelude.base.instances import noInstance  #12 (line in Coconut source)
from prelude.base.classes import Polymorphic  #13 (line in Coconut source)
from prelude.base.classes import Deferred  #13 (line in Coconut source)
from prelude.base.classes import asTypeOf  #13 (line in Coconut source)
from prelude.base.classes import _is_function  #13 (line in Coconut source)
from prelude.base.classes import _is_plain_tuple  #13 (line in Coconut source)
from prelude.Data.Semiring import Mod2  #20 (line in Coconut source)
from prelude.Data.Semiring import plus  #20 (line in Coconut source)
from prelude.Data.Semiring import times  #20 (line in Coconut source)
from prelude.Data.Semiring import one  #20 (line in Coconut source)


if TYPE_CHECKING:  #23 (line in Coconut source)
    @_coconut_tco  #23 (line in Coconut source)
    def star(a: T.Any) -> T.Any:  #23 (line in Coconut source)
        """
    star :: Star a => a -> a
    star a = one `plus` aplus a
    """  #23 (line in Coconut source)

        _coconut_case_instance_0 = _coconut.instance_of(Polymorphic, _coconut.typing.cast(Polymorphic, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #29 (line in Coconut source)
        if _coconut.is_instance(a, _coconut_case_instance_0):  #29 (line in Coconut source)
            _coconut_case_a_0 = a  #29 (line in Coconut source)
            return Deferred(_coconut_case_a_0, star)  #29 (line in Coconut source)
        _coconut_case_a_1 = a  #30 (line in Coconut source)
        if (defines)(_coconut_case_a_1, "__star__"):  #30 (line in Coconut source)
            return method(_coconut_case_a_1, "__star__")()  #30 (line in Coconut source)
        _coconut_case_a_2 = _coconut_sentinel  #31 (line in Coconut source)
        if (defines)(_coconut_case_a_2, "__aplus__"):  #31 (line in Coconut source)
            return (plus)(one, method(_coconut_case_a_2, "__aplus__")())  #31 (line in Coconut source)
        _coconut_case_item_0 = a  #32 (line in Coconut source)
        if _coconut.bool():  #32 (line in Coconut source)
            _coconut_case_a_3 = _coconut_sentinel  #32 (line in Coconut source)
            return (asTypeOf)(one, _coconut_case_a_3)  #32 (line in Coconut source)
        _coconut_case_item_1 = a  #33 (line in Coconut source)
        if _coconut.bool():  #33 (line in Coconut source)
            xs = _coconut_sentinel  #33 (line in Coconut source)
            return tuple(map(star, xs))  #33 (line in Coconut source)
        f = _coconut_sentinel  #34 (line in Coconut source)
        if (_is_function)(f):  #34 (line in Coconut source)
            return _coconut_base_compose(f, (star, 0, False))  #34 (line in Coconut source)
        _coconut_case_a_4 = _coconut_sentinel  #35 (line in Coconut source)
        return noInstance("Star", _coconut_case_a_4)  #35 (line in Coconut source)


else:  #23 (line in Coconut source)
    @_coconut_tco  #23 (line in Coconut source)
    @_coconut_match_params('0 a', {"a": 'T.Any', "return": 'T.Any'})  #23 (line in Coconut source)
    def star(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #23 (line in Coconut source)
        """
    star :: Star a => a -> a
    star a = one `plus` aplus a
    """  #23 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #23 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #23 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #23 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #23 (line in Coconut source)
        if not _coconut_match_check_0:  #29 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #29 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("a" in _coconut_match_kwargs)):  #29 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("a")  #29 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_0, Polymorphic):  #29 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_match_temp_0  #29 (line in Coconut source)
                    if not _coconut_match_kwargs:  #29 (line in Coconut source)
                        _coconut_match_check_0 = True  #29 (line in Coconut source)
            if _coconut_match_check_0:  #29 (line in Coconut source)
                a = _coconut_match_set_name_a  #29 (line in Coconut source)

                return _coconut_tail_call_of(Deferred)(a, star)  #29 (line in Coconut source)

        if not _coconut_match_check_0:  #30 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #30 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("a" in _coconut_match_kwargs)):  #30 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("a")  #30 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_match_temp_1  #30 (line in Coconut source)
                if not _coconut_match_kwargs:  #30 (line in Coconut source)
                    _coconut_match_check_0 = True  #30 (line in Coconut source)
            if _coconut_match_check_0:  #30 (line in Coconut source)
                a = _coconut_match_set_name_a  #30 (line in Coconut source)
                if (defines)(a, "__star__"):  #30 (line in Coconut source)

                    return _coconut_tail_call_of(method(a, "__star__"))()  #30 (line in Coconut source)
                else:  #30 (line in Coconut source)
                    _coconut_match_check_0 = False  #30 (line in Coconut source)

        if not _coconut_match_check_0:  #31 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #31 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("a" in _coconut_match_kwargs)):  #31 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("a")  #31 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_match_temp_2  #31 (line in Coconut source)
                if not _coconut_match_kwargs:  #31 (line in Coconut source)
                    _coconut_match_check_0 = True  #31 (line in Coconut source)
            if _coconut_match_check_0:  #31 (line in Coconut source)
                a = _coconut_match_set_name_a  #31 (line in Coconut source)
                if (defines)(a, "__aplus__"):  #31 (line in Coconut source)

                    return _coconut_tail_call_of((plus))(one, method(a, "__aplus__")())  #31 (line in Coconut source)
                else:  #31 (line in Coconut source)
                    _coconut_match_check_0 = False  #31 (line in Coconut source)

        if not _coconut_match_check_0:  #32 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #32 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("a" in _coconut_match_kwargs)):  #32 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("a")  #32 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_3, (bool, Mod2)):  #32 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_match_temp_3  #32 (line in Coconut source)
                    if not _coconut_match_kwargs:  #32 (line in Coconut source)
                        _coconut_match_check_0 = True  #32 (line in Coconut source)
            if _coconut_match_check_0:  #32 (line in Coconut source)
                a = _coconut_match_set_name_a  #32 (line in Coconut source)

                return _coconut_tail_call_of((asTypeOf))(one, a)  #32 (line in Coconut source)

        if not _coconut_match_check_0:  #33 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #33 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("xs" in _coconut_match_kwargs)):  #33 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("xs")  #33 (line in Coconut source)
                if (_is_plain_tuple)(_coconut_match_temp_4):  #33 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_4  #33 (line in Coconut source)
                    if not _coconut_match_kwargs:  #33 (line in Coconut source)
                        _coconut_match_check_0 = True  #33 (line in Coconut source)
            if _coconut_match_check_0:  #33 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #33 (line in Coconut source)

                return tuple(map(star, xs))  #33 (line in Coconut source)

        if not _coconut_match_check_0:  #34 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #34 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("f" in _coconut_match_kwargs)):  #34 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("f")  #34 (line in Coconut source)
                _coconut_match_set_name_f = _coconut_match_temp_5  #34 (line in Coconut source)
                if not _coconut_match_kwargs:  #34 (line in Coconut source)
                    _coconut_match_check_0 = True  #34 (line in Coconut source)
            if _coconut_match_check_0:  #34 (line in Coconut source)
                f = _coconut_match_set_name_f  #34 (line in Coconut source)
                if (_is_function)(f):  #34 (line in Coconut source)

                    return _coconut_base_compose(f, (star, 0, False))  #34 (line in Coconut source)
                else:  #34 (line in Coconut source)
                    _coconut_match_check_0 = False  #34 (line in Coconut source)

        if not _coconut_match_check_0:  #35 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #35 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("a" in _coconut_match_kwargs)):  #35 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("a")  #35 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_match_temp_6  #35 (line in Coconut source)
                if not _coconut_match_kwargs:  #35 (line in Coconut source)
                    _coconut_match_check_0 = True  #35 (line in Coconut source)
            if _coconut_match_check_0:  #35 (line in Coconut source)
                a = _coconut_match_set_name_a  #35 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("Star", a)  #35 (line in Coconut source)



        if _coconut_match_check_0 is False:  #23 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def star', _coconut_match_args, _coconut_match_kwargs)  #23 (line in Coconut source)




if TYPE_CHECKING:  #38 (line in Coconut source)
    @_coconut_tco  #38 (line in Coconut source)
    def aplus(a: T.Any) -> T.Any:  #38 (line in Coconut source)
        """
    aplus :: Star a => a -> a
    aplus a = a `times` star a
    -- the sum of every power but the zeroth
    """  #38 (line in Coconut source)

        _coconut_case_instance_1 = _coconut.instance_of(Polymorphic, _coconut.typing.cast(Polymorphic, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #45 (line in Coconut source)
        if _coconut.is_instance(a, _coconut_case_instance_1):  #45 (line in Coconut source)
            _coconut_case_a_5 = a  #45 (line in Coconut source)
            return Deferred(_coconut_case_a_5, aplus)  #45 (line in Coconut source)
        _coconut_case_a_6 = a  #46 (line in Coconut source)
        if (defines)(_coconut_case_a_6, "__aplus__"):  #46 (line in Coconut source)
            return method(_coconut_case_a_6, "__aplus__")()  #46 (line in Coconut source)
        f = _coconut_sentinel  #47 (line in Coconut source)
        if (_is_function)(f):  #47 (line in Coconut source)
            return _coconut_base_compose(f, (aplus, 0, False))  #47 (line in Coconut source)
        _coconut_case_a_7 = _coconut_sentinel  #48 (line in Coconut source)
        return (times)(_coconut_case_a_7, star(_coconut_case_a_7))  #48 (line in Coconut source)


else:  #38 (line in Coconut source)
    @_coconut_tco  #38 (line in Coconut source)
    @_coconut_match_params('0 a', {"a": 'T.Any', "return": 'T.Any'})  #38 (line in Coconut source)
    def aplus(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #38 (line in Coconut source)
        """
    aplus :: Star a => a -> a
    aplus a = a `times` star a
    -- the sum of every power but the zeroth
    """  #38 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #38 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #38 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #38 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #38 (line in Coconut source)
        if not _coconut_match_check_1:  #45 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #45 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("a" in _coconut_match_kwargs)):  #45 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("a")  #45 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_7, Polymorphic):  #45 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_match_temp_7  #45 (line in Coconut source)
                    if not _coconut_match_kwargs:  #45 (line in Coconut source)
                        _coconut_match_check_1 = True  #45 (line in Coconut source)
            if _coconut_match_check_1:  #45 (line in Coconut source)
                a = _coconut_match_set_name_a  #45 (line in Coconut source)

                return _coconut_tail_call_of(Deferred)(a, aplus)  #45 (line in Coconut source)

        if not _coconut_match_check_1:  #46 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #46 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("a" in _coconut_match_kwargs)):  #46 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("a")  #46 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_match_temp_8  #46 (line in Coconut source)
                if not _coconut_match_kwargs:  #46 (line in Coconut source)
                    _coconut_match_check_1 = True  #46 (line in Coconut source)
            if _coconut_match_check_1:  #46 (line in Coconut source)
                a = _coconut_match_set_name_a  #46 (line in Coconut source)
                if (defines)(a, "__aplus__"):  #46 (line in Coconut source)

                    return _coconut_tail_call_of(method(a, "__aplus__"))()  #46 (line in Coconut source)
                else:  #46 (line in Coconut source)
                    _coconut_match_check_1 = False  #46 (line in Coconut source)

        if not _coconut_match_check_1:  #47 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #47 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("f" in _coconut_match_kwargs)):  #47 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("f")  #47 (line in Coconut source)
                _coconut_match_set_name_f = _coconut_match_temp_9  #47 (line in Coconut source)
                if not _coconut_match_kwargs:  #47 (line in Coconut source)
                    _coconut_match_check_1 = True  #47 (line in Coconut source)
            if _coconut_match_check_1:  #47 (line in Coconut source)
                f = _coconut_match_set_name_f  #47 (line in Coconut source)
                if (_is_function)(f):  #47 (line in Coconut source)

                    return _coconut_base_compose(f, (aplus, 0, False))  #47 (line in Coconut source)
                else:  #47 (line in Coconut source)
                    _coconut_match_check_1 = False  #47 (line in Coconut source)

        if not _coconut_match_check_1:  #48 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #48 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("a" in _coconut_match_kwargs)):  #48 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("a")  #48 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_match_temp_10  #48 (line in Coconut source)
                if not _coconut_match_kwargs:  #48 (line in Coconut source)
                    _coconut_match_check_1 = True  #48 (line in Coconut source)
            if _coconut_match_check_1:  #48 (line in Coconut source)
                a = _coconut_match_set_name_a  #48 (line in Coconut source)

                return _coconut_tail_call_of((times))(a, star(a))  #48 (line in Coconut source)



        if _coconut_match_check_1 is False:  #38 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def aplus', _coconut_match_args, _coconut_match_kwargs)  #38 (line in Coconut source)




__all__ = ["star", "aplus"]  #51 (line in Coconut source)
