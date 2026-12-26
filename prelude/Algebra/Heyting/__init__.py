#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x49ce082d

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../prelude-source/Algebra/Heyting/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Algebra.Heyting (from the lattices package): bounded lattices with an
implication, which are what constructive logic is about: implies(x, y) is
the greatest z such that x & z is less than y.

    implies(True, False) is False
    neg(Half()) == Zero()  # so neg(neg(Half())) isn't Half()

    a = liftFree("a")
    isProvable(implies(a, neg(neg(a)))) and not isProvable(implies(neg(neg(a)), a))

Instances: bools, functions, sets (whose elements' type is bounded), All,
Any, Endo, Identity, Tagged, Const, Ordered, ZeroHalfOne, and the free
Heyting algebra, Algebra.Heyting.Free. A type of your own needs an
__implies__ method besides what makes it a bounded lattice.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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



if TYPE_CHECKING:  #18 (line in Coconut source)
    import typing as T  #18 (line in Coconut source)
else:  #18 (line in Coconut source)
    try:  #18 (line in Coconut source)
        T = _coconut.typing  #18 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #18 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #18 (line in Coconut source)
from collections.abc import Set as _Set  #19 (line in Coconut source)

from prelude.Algebra.Lattice import _is_transparent  #21 (line in Coconut source)
from prelude.Algebra.Lattice import _top_at  #21 (line in Coconut source)
from prelude.Algebra.Lattice import bottom  #21 (line in Coconut source)
from prelude.Algebra.Lattice import join  #21 (line in Coconut source)
from prelude.Algebra.Lattice import meet  #21 (line in Coconut source)
from prelude.Algebra.Lattice import top  #21 (line in Coconut source)
from prelude.base.classes import ByType  #22 (line in Coconut source)
from prelude.base.classes import Polymorphic  #22 (line in Coconut source)
from prelude.base.classes import _is_function  #22 (line in Coconut source)
from prelude.base.classes import asTypeOf  #22 (line in Coconut source)
from prelude.base.instances import defines  #23 (line in Coconut source)
from prelude.base.instances import method  #23 (line in Coconut source)
from prelude.base.instances import noInstance  #23 (line in Coconut source)


if TYPE_CHECKING:  #26 (line in Coconut source)
    @_coconut_tco  #26 (line in Coconut source)
    def implies(x: T.Any, y: T.Any) -> T.Any:  #26 (line in Coconut source)
        """
    (==>) :: Heyting a => a -> a -> a
    """  #26 (line in Coconut source)

        _coconut_case_item_0 = x  #31 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Polymorphic, _coconut.typing.cast(Polymorphic, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #31 (line in Coconut source)
        _coconut_case_item_1 = y  #31 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(Polymorphic, _coconut.typing.cast(Polymorphic, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #31 (line in Coconut source)
        if _coconut.bool():  #31 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_0, _coconut_case_instance_0)  #31 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_1, _coconut_case_instance_1)  #31 (line in Coconut source)
            _coconut_case_x_0 = _coconut_case_item_0  #31 (line in Coconut source)
            _coconut_case_y_0 = _coconut_case_item_1  #31 (line in Coconut source)
            return ByType(  #31 (line in Coconut source)
                "implies", lambda example: implies((asTypeOf)(_coconut_case_x_0, example), (asTypeOf)(_coconut_case_y_0, example)))  #32 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(Polymorphic, _coconut.typing.cast(Polymorphic, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #34 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_2):  #34 (line in Coconut source)
            _coconut_case_y_1 = _coconut_sentinel  #34 (line in Coconut source)
            _coconut_case_x_1 = x  #34 (line in Coconut source)
            return implies((asTypeOf)(_coconut_case_x_1, _coconut_case_y_1), _coconut_case_y_1)  #34 (line in Coconut source)
        _coconut_case_instance_3 = _coconut.instance_of(Polymorphic, _coconut.typing.cast(Polymorphic, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #35 (line in Coconut source)
        if _coconut.is_instance(y, _coconut_case_instance_3):  #35 (line in Coconut source)
            _coconut_case_y_2 = y  #35 (line in Coconut source)
            return implies(x, (asTypeOf)(_coconut_case_y_2, x))  #35 (line in Coconut source)
        _coconut_case_x_2 = x  #36 (line in Coconut source)
        _coconut_case_y_3 = y  #36 (line in Coconut source)
        if (defines)(_coconut_case_x_2, "__implies__"):  #36 (line in Coconut source)
            return method(_coconut_case_x_2, "__implies__")(_coconut_case_y_3)  #36 (line in Coconut source)
        if _coconut.isinstance(x, bool):  #37 (line in Coconut source)
            _coconut_case_x_3 = _coconut_sentinel  #37 (line in Coconut source)
            return y if _coconut_case_x_3 else True  #37 (line in Coconut source)
        _coconut_case_instance_4 = _coconut.instance_of(_Set, _coconut.typing.cast(_Set, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #38 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_4):  #38 (line in Coconut source)
            _coconut_case_x_4 = _coconut_sentinel  #38 (line in Coconut source)
            return join(neg(_coconut_case_x_4), y)  #38 (line in Coconut source)
        _coconut_case_item_2 = x  #39 (line in Coconut source)
        if _coconut.bool():  #39 (line in Coconut source)
            _coconut_case_x_5 = _coconut_sentinel  #39 (line in Coconut source)
            return type(_coconut_case_x_5)(implies(_coconut_case_x_5.unwrap(), y.unwrap()))  #39 (line in Coconut source)
        _coconut_case_item_3 = x  #40 (line in Coconut source)
        if _coconut.bool():  #40 (line in Coconut source)
            _coconut_case_x_6 = _coconut_sentinel  #40 (line in Coconut source)
            return lambda z: implies(_coconut_case_x_6(z), y(z))  #40 (line in Coconut source)
        _coconut_case_x_7 = _coconut_sentinel  #41 (line in Coconut source)
        return noInstance("Heyting", _coconut_case_x_7)  #41 (line in Coconut source)


else:  #26 (line in Coconut source)
    @_coconut_tco  #26 (line in Coconut source)
    @_coconut_match_params('0 x, y', {"x": 'T.Any', "y": 'T.Any', "return": 'T.Any'})  #26 (line in Coconut source)
    def implies(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #26 (line in Coconut source)
        """
    (==>) :: Heyting a => a -> a -> a
    """  #26 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #26 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #26 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #26 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #26 (line in Coconut source)
        if not _coconut_match_check_0:  #31 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #31 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #31 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #31 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #31 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_0, Polymorphic):  #31 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_0  #31 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_1, Polymorphic):  #31 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_1  #31 (line in Coconut source)
                        if not _coconut_match_kwargs:  #31 (line in Coconut source)
                            _coconut_match_check_0 = True  #31 (line in Coconut source)
            if _coconut_match_check_0:  #31 (line in Coconut source)
                x = _coconut_match_set_name_x  #31 (line in Coconut source)
                y = _coconut_match_set_name_y  #31 (line in Coconut source)

                return _coconut_tail_call_of(ByType)(  #31 (line in Coconut source)
                    "implies", lambda example: implies((asTypeOf)(x, example), (asTypeOf)(y, example)))  #32 (line in Coconut source)

        if not _coconut_match_check_0:  #34 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #34 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #34 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #34 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #34 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_2, Polymorphic):  #34 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_2  #34 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_3  #34 (line in Coconut source)
                    if not _coconut_match_kwargs:  #34 (line in Coconut source)
                        _coconut_match_check_0 = True  #34 (line in Coconut source)
            if _coconut_match_check_0:  #34 (line in Coconut source)
                x = _coconut_match_set_name_x  #34 (line in Coconut source)
                y = _coconut_match_set_name_y  #34 (line in Coconut source)

                return _coconut_tail_call_of(implies)((asTypeOf)(x, y), y)  #34 (line in Coconut source)

        if not _coconut_match_check_0:  #35 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #35 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #35 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #35 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #35 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_4  #35 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_5, Polymorphic):  #35 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_5  #35 (line in Coconut source)
                    if not _coconut_match_kwargs:  #35 (line in Coconut source)
                        _coconut_match_check_0 = True  #35 (line in Coconut source)
            if _coconut_match_check_0:  #35 (line in Coconut source)
                x = _coconut_match_set_name_x  #35 (line in Coconut source)
                y = _coconut_match_set_name_y  #35 (line in Coconut source)

                return _coconut_tail_call_of(implies)(x, (asTypeOf)(y, x))  #35 (line in Coconut source)

        if not _coconut_match_check_0:  #36 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #36 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #36 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #36 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #36 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_6  #36 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_7  #36 (line in Coconut source)
                if not _coconut_match_kwargs:  #36 (line in Coconut source)
                    _coconut_match_check_0 = True  #36 (line in Coconut source)
            if _coconut_match_check_0:  #36 (line in Coconut source)
                x = _coconut_match_set_name_x  #36 (line in Coconut source)
                y = _coconut_match_set_name_y  #36 (line in Coconut source)
                if (defines)(x, "__implies__"):  #36 (line in Coconut source)

                    return _coconut_tail_call_of(method(x, "__implies__"))(y)  #36 (line in Coconut source)
                else:  #36 (line in Coconut source)
                    _coconut_match_check_0 = False  #36 (line in Coconut source)

        if not _coconut_match_check_0:  #37 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #37 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #37 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #37 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #37 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_8, bool):  #37 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_8  #37 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_9  #37 (line in Coconut source)
                    if not _coconut_match_kwargs:  #37 (line in Coconut source)
                        _coconut_match_check_0 = True  #37 (line in Coconut source)
            if _coconut_match_check_0:  #37 (line in Coconut source)
                x = _coconut_match_set_name_x  #37 (line in Coconut source)
                y = _coconut_match_set_name_y  #37 (line in Coconut source)

                return y if x else True  #37 (line in Coconut source)

        if not _coconut_match_check_0:  #38 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #38 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #38 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #38 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #38 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_10, _Set):  #38 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_10  #38 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_11  #38 (line in Coconut source)
                    if not _coconut_match_kwargs:  #38 (line in Coconut source)
                        _coconut_match_check_0 = True  #38 (line in Coconut source)
            if _coconut_match_check_0:  #38 (line in Coconut source)
                x = _coconut_match_set_name_x  #38 (line in Coconut source)
                y = _coconut_match_set_name_y  #38 (line in Coconut source)

                return _coconut_tail_call_of(join)(neg(x), y)  #38 (line in Coconut source)

        if not _coconut_match_check_0:  #39 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #39 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #39 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #39 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #39 (line in Coconut source)
                if (_is_transparent)(_coconut_match_temp_12):  #39 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_12  #39 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_13  #39 (line in Coconut source)
                    if not _coconut_match_kwargs:  #39 (line in Coconut source)
                        _coconut_match_check_0 = True  #39 (line in Coconut source)
            if _coconut_match_check_0:  #39 (line in Coconut source)
                x = _coconut_match_set_name_x  #39 (line in Coconut source)
                y = _coconut_match_set_name_y  #39 (line in Coconut source)

                return _coconut_tail_call_of(type(x))(implies(x.unwrap(), y.unwrap()))  #39 (line in Coconut source)

        if not _coconut_match_check_0:  #40 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #40 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #40 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #40 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #40 (line in Coconut source)
                if (_is_function)(_coconut_match_temp_14):  #40 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_14  #40 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_15  #40 (line in Coconut source)
                    if not _coconut_match_kwargs:  #40 (line in Coconut source)
                        _coconut_match_check_0 = True  #40 (line in Coconut source)
            if _coconut_match_check_0:  #40 (line in Coconut source)
                x = _coconut_match_set_name_x  #40 (line in Coconut source)
                y = _coconut_match_set_name_y  #40 (line in Coconut source)

                return lambda z: implies(x(z), y(z))  #40 (line in Coconut source)

        if not _coconut_match_check_0:  #41 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #41 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  #41 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_args[0]  #41 (line in Coconut source)
                if not _coconut_match_kwargs:  #41 (line in Coconut source)
                    _coconut_match_check_0 = True  #41 (line in Coconut source)
            if _coconut_match_check_0:  #41 (line in Coconut source)
                x = _coconut_match_set_name_x  #41 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("Heyting", x)  #41 (line in Coconut source)



        if _coconut_match_check_0 is False:  #26 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def implies', _coconut_match_args, _coconut_match_kwargs)  #26 (line in Coconut source)




if TYPE_CHECKING:  #44 (line in Coconut source)
    @_coconut_tco  #44 (line in Coconut source)
    def neg(x: T.Any) -> T.Any:  #44 (line in Coconut source)
        """
    neg :: Heyting a => a -> a
    -- implies(x, bottom)
    """  #44 (line in Coconut source)

        _coconut_case_instance_5 = _coconut.instance_of(_Set, _coconut.typing.cast(_Set, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #50 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_5):  #50 (line in Coconut source)
            xs = x  #50 (line in Coconut source)
            return _top_at(xs) - xs if xs else top  #50 (line in Coconut source)
        return implies(x, bottom)  #51 (line in Coconut source)


else:  #44 (line in Coconut source)
    @_coconut_tco  #44 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'T.Any'})  #44 (line in Coconut source)
    def neg(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #44 (line in Coconut source)
        """
    neg :: Heyting a => a -> a
    -- implies(x, bottom)
    """  #44 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #44 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #44 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #44 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #44 (line in Coconut source)
        if not _coconut_match_check_1:  #50 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #50 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("xs" in _coconut_match_kwargs)):  #50 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("xs")  #50 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_16, _Set):  #50 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_16  #50 (line in Coconut source)
                    if not _coconut_match_kwargs:  #50 (line in Coconut source)
                        _coconut_match_check_1 = True  #50 (line in Coconut source)
            if _coconut_match_check_1:  #50 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #50 (line in Coconut source)

                return _top_at(xs) - xs if xs else top  #50 (line in Coconut source)

        if not _coconut_match_check_1:  #51 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #51 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #51 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #51 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_17  #51 (line in Coconut source)
                if not _coconut_match_kwargs:  #51 (line in Coconut source)
                    _coconut_match_check_1 = True  #51 (line in Coconut source)
            if _coconut_match_check_1:  #51 (line in Coconut source)
                x = _coconut_match_set_name_x  #51 (line in Coconut source)

                return _coconut_tail_call_of(implies)(x, bottom)  #51 (line in Coconut source)



        if _coconut_match_check_1 is False:  #44 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def neg', _coconut_match_args, _coconut_match_kwargs)  #44 (line in Coconut source)




@_coconut_tco  #54 (line in Coconut source)
def iff(x: T.Any, y: T.Any) -> T.Any:  #54 (line in Coconut source)
    """
    (<=>) :: Heyting a => a -> a -> a
    """  #57 (line in Coconut source)
    return _coconut_tail_call_of(meet)(implies(x, y), implies(y, x))  #58 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(iff)  #54 (line in Coconut source)


__all__ = [  #61 (line in Coconut source)
    "implies",  #62 (line in Coconut source)
    "neg",  #63 (line in Coconut source)
    "iff"]  #64 (line in Coconut source)
