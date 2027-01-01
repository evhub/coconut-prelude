#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x39a5532d

# Compiled with Coconut version 3.4.0-post_dev140
# This file was compiled from ../../../prelude-source/Data/Monoid/Action.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Monoid.Action (the monoid-extras package): monoids whose values do
something to those of another type.

    act(Endo((+)$(1)), 2) == 3
    act([Endo((.*2)), Endo((.+1))], 5) == 12
    act(3, Sum(4)) == Sum(7)

A type of actions defines __act__, which takes what's acted on. It should
respect the monoid: act(m <> n, x) is act(m, act(n, x)), and act(mempty, x)
is x. If there's a way to act for any value of some type instead, that type
defines __actedOnBy__.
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



if TYPE_CHECKING:  #15 (line in Coconut source)
    import typing as T  #15 (line in Coconut source)
else:  #15 (line in Coconut source)
    try:  #15 (line in Coconut source)
        T = _coconut.typing  #15 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #15 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #15 (line in Coconut source)

from numbers import Number  #17 (line in Coconut source)

from prelude.base.classes import Mempty  #19 (line in Coconut source)
from prelude.base.classes import mappend  #19 (line in Coconut source)
from prelude.base.instances import defines  #20 (line in Coconut source)
from prelude.base.instances import method  #20 (line in Coconut source)
from prelude.base.instances import noInstance  #20 (line in Coconut source)
from prelude.base.newtype import Wrapper  #21 (line in Coconut source)
from prelude.base.types import Just  #22 (line in Coconut source)
from prelude.base.types import Nothing  #22 (line in Coconut source)
from prelude.Data.Maybe import fromMaybe  #23 (line in Coconut source)
from prelude.Data.Functor.Identity import Identity  #24 (line in Coconut source)
from prelude.Data.Groupoid import inv  #25 (line in Coconut source)
from prelude.Data.Monoid import Endo  #26 (line in Coconut source)
from prelude.Data.Monoid import First  #26 (line in Coconut source)
from prelude.Data.Monoid import Product  #26 (line in Coconut source)
from prelude.Data.Monoid import Sum  #26 (line in Coconut source)
import prelude.Data.Semigroup as _Semigroup  #27 (line in Coconut source)


if TYPE_CHECKING:  #30 (line in Coconut source)
    _coconut_typevar_S_0 = _coconut.typing.TypeVar("_coconut_typevar_S_0", infer_variance=True)  #30 (line in Coconut source)
    @_coconut_tco  #30 (line in Coconut source)
    def act(m: T.Any, s: _coconut_typevar_S_0) -> _coconut_typevar_S_0:  #30 (line in Coconut source)
        """
    act :: Action m s => m -> s -> s
    """  #30 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Mempty, 'Mempty', 0)  # type: _coconut_matched_fields  #37 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #37 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #38 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Identity, 'Identity', 1)  # type: _coconut_matched_fields  #38 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, Endo, 'Endo', 1)  # type: _coconut_matched_fields  #39 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, First, 'First', 1)  # type: _coconut_matched_fields  #40 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, _Semigroup.First, '_Semigroup.First', 1)  # type: _coconut_matched_fields  #41 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, Sum, 'Sum', 1)  # type: _coconut_matched_fields  # type: ignore  #43 (line in Coconut source)
        _coconut_case_fields_8 = _coconut_match_fields(None, Product, 'Product', 1)  # type: _coconut_matched_fields  # type: ignore  #44 (line in Coconut source)
        _coconut_case_item_0 = m  #35 (line in Coconut source)
        if _coconut.bool():  #35 (line in Coconut source)
            _coconut_case_m_0 = _coconut_sentinel  #35 (line in Coconut source)
            return method(_coconut_case_m_0, "__act__")(s)  #35 (line in Coconut source)
        _coconut_case_m_1 = _coconut_sentinel  #36 (line in Coconut source)
        if (defines)(s, "__actedOnBy__"):  #36 (line in Coconut source)
            return method(s, "__actedOnBy__")(_coconut_case_m_1)  #36 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((m,)))  #37 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Mempty, _coconut.typing.cast(Mempty, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #37 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #37 (line in Coconut source)
        if (_coconut.is_instance(m, _coconut_case_instance_0) or _coconut.is_instance(m, _coconut_case_instance_1) or _coconut.isinstance(m, _coconut.abc.Sequence) and not _coconut.isinstance(m, (_coconut.str, _coconut.bytes)) and _coconut.len(m) == 0 or m is None):  #37 (line in Coconut source)
            _coconut_case_s_0 = _coconut_sentinel  #37 (line in Coconut source)
            return _coconut_case_s_0  #37 (line in Coconut source)
        if (_coconut.isinstance(m, Just) or _coconut.isinstance(m, Identity)):  #38 (line in Coconut source)
            _coconut_case_m_2 = _coconut_case_s_1 = _coconut_sentinel  #38 (line in Coconut source)
            return act(_coconut_case_m_2, _coconut_case_s_1)  #38 (line in Coconut source)
        if _coconut.isinstance(m, Endo):  #39 (line in Coconut source)
            func = _coconut_case_s_2 = _coconut_sentinel  #39 (line in Coconut source)
            return func(_coconut_case_s_2)  #39 (line in Coconut source)
        if _coconut.isinstance(m, First):  #40 (line in Coconut source)
            _coconut_case_m_3 = _coconut_case_s_3 = _coconut_sentinel  #40 (line in Coconut source)
            return fromMaybe(_coconut_case_s_3, _coconut_case_m_3)  #40 (line in Coconut source)
        if _coconut.isinstance(m, _Semigroup.First):  #41 (line in Coconut source)
            _coconut_case_x_0 = _coconut_sentinel  #41 (line in Coconut source)
            return _coconut_case_x_0  #41 (line in Coconut source)
        _coconut_case_item_1 = m  #42 (line in Coconut source)
        if _coconut.bool():  #42 (line in Coconut source)
            ms = _coconut_case_s_4 = _coconut_sentinel  #42 (line in Coconut source)
            return reduce(lambda s, m: act(m, s), reversed(ms), _coconut_case_s_4)  #42 (line in Coconut source)
        _coconut_case_item_2 = m  # type: ignore  #43 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(Number, _coconut.typing.cast(Number, None))  # type: ignore  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #43 (line in Coconut source)
        if _coconut.isinstance(s, Sum) and _coconut.bool():  # type: ignore  #43 (line in Coconut source)
            _coconut_case_x_1 = _coconut_sentinel  # type: ignore  #43 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_2, _coconut_case_instance_2)  # type: ignore  #43 (line in Coconut source)
            _coconut_case_n_0 = _coconut_case_item_2  # type: ignore  #43 (line in Coconut source)
            return Sum(_coconut_case_n_0 + _coconut_case_x_1)  # type: ignore  #43 (line in Coconut source)
        _coconut_case_item_3 = m  # type: ignore  #44 (line in Coconut source)
        _coconut_case_instance_3 = _coconut.instance_of(Number, _coconut.typing.cast(Number, None))  # type: ignore  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #44 (line in Coconut source)
        if _coconut.isinstance(s, Product) and _coconut.bool():  # type: ignore  #44 (line in Coconut source)
            _coconut_case_x_2 = _coconut_sentinel  # type: ignore  #44 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_3, _coconut_case_instance_3)  # type: ignore  #44 (line in Coconut source)
            _coconut_case_n_1 = _coconut_case_item_3  # type: ignore  #44 (line in Coconut source)
            return Product(_coconut_case_n_1 * _coconut_case_x_2)  # type: ignore  #44 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((s,)))  #45 (line in Coconut source)
        if _coconut.isinstance(s, _coconut.abc.Sequence) and not _coconut.isinstance(s, (_coconut.str, _coconut.bytes)) and _coconut.len(s) == 0:  #45 (line in Coconut source)
            return T.cast(T.Any, ())  #45 (line in Coconut source)
        _coconut_case_m_4 = _coconut_sentinel  #46 (line in Coconut source)
        return noInstance("Action", _coconut_case_m_4)  #46 (line in Coconut source)


else:  #30 (line in Coconut source)
    @_coconut_tco  #30 (line in Coconut source)
    @_coconut_match_params('0 m, s', {"m": 'T.Any'})  #30 (line in Coconut source)
    def act(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #30 (line in Coconut source)
        """
    act :: Action m s => m -> s -> s
    """  #30 (line in Coconut source)
        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #30 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #30 (line in Coconut source)
        while True:  #30 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #30 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #30 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #30 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #30 (line in Coconut source)
            if not _coconut_match_check_0:  #35 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #35 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("s" in _coconut_match_kwargs)):  #35 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #35 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("s")  #35 (line in Coconut source)
                    if (defines)(_coconut_match_temp_0, "__act__"):  #35 (line in Coconut source)
                        _coconut_match_set_name_m = _coconut_match_temp_0  #35 (line in Coconut source)
                        _coconut_match_set_name_s = _coconut_match_temp_1  #35 (line in Coconut source)
                        if not _coconut_match_kwargs:  #35 (line in Coconut source)
                            _coconut_match_check_0 = True  #35 (line in Coconut source)
                if _coconut_match_check_0:  #35 (line in Coconut source)
                    m = _coconut_match_set_name_m  #35 (line in Coconut source)
                    s = _coconut_match_set_name_s  #35 (line in Coconut source)

                    return _coconut_tail_call_of(method(m, "__act__"))(s)  #35 (line in Coconut source)

            if not _coconut_match_check_0:  #36 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #36 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("s" in _coconut_match_kwargs)):  #36 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #36 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("s")  #36 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_2  #36 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_3  #36 (line in Coconut source)
                    if not _coconut_match_kwargs:  #36 (line in Coconut source)
                        _coconut_match_check_0 = True  #36 (line in Coconut source)
                if _coconut_match_check_0:  #36 (line in Coconut source)
                    m = _coconut_match_set_name_m  #36 (line in Coconut source)
                    s = _coconut_match_set_name_s  #36 (line in Coconut source)
                    if (defines)(s, "__actedOnBy__"):  #36 (line in Coconut source)

                        return _coconut_tail_call_of(method(s, "__actedOnBy__"))(m)  #36 (line in Coconut source)
                    else:  #36 (line in Coconut source)
                        _coconut_match_check_0 = False  #36 (line in Coconut source)

            if not _coconut_match_check_0:  #37 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #37 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("s" in _coconut_match_kwargs)):  #37 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0]  #37 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("s")  #37 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_5  #37 (line in Coconut source)
                    if not _coconut_match_kwargs:  #37 (line in Coconut source)
                        _coconut_match_check_0 = True  #37 (line in Coconut source)
                _coconut_match_temp_6 = False  #37 (line in Coconut source)
                if _coconut_match_check_0:  #37 (line in Coconut source)
                    _coconut_match_check_0 = False  #37 (line in Coconut source)
                    if not _coconut_match_check_0:  #37 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_4, Mempty if TYPE_CHECKING or _coconut_type(Mempty) is _coconut_type else _coconut_checkable(Mempty)):  #37 (line in Coconut source)
                            _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_4, Mempty, 'Mempty', 0)  # type: _coconut_matched_fields  #37 (line in Coconut source)
                            if _coconut_match_temp_7 is not None:  #37 (line in Coconut source)
                                _coconut_match_check_0 = True  #37 (line in Coconut source)

                    if not _coconut_match_check_0:  #37 (line in Coconut source)
                        _coconut_match_temp_8 = _coconut_match_temp_4  #37 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_8, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #37 (line in Coconut source)
                            _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #37 (line in Coconut source)
                            if _coconut_match_temp_9 is not None:  #37 (line in Coconut source)
                                _coconut_match_check_0 = True  #37 (line in Coconut source)

                    if not _coconut_match_check_0:  #37 (line in Coconut source)
                        _coconut_match_temp_10 = _coconut_match_temp_4  #37 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list) or _coconut.isinstance(_coconut_match_temp_10, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_10, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_10) == 0):  #37 (line in Coconut source)
                            _coconut_match_check_0 = True  #37 (line in Coconut source)
                        if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_10, _coconut.str_like_types)):  #37 (line in Coconut source)
                            _coconut_match_temp_6 = True  #37 (line in Coconut source)

                    if not _coconut_match_check_0:  #37 (line in Coconut source)
                        if _coconut_match_temp_4 is None:  #37 (line in Coconut source)
                            _coconut_match_check_0 = True  #37 (line in Coconut source)

                if _coconut_match_check_0:  #37 (line in Coconut source)
                    s = _coconut_match_set_name_s  #37 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (_coconut_match_temp_6):  #37 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(Mempty() | Nothing() | () | None, s)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #37 (line in Coconut source)

                    return s  #37 (line in Coconut source)

            if not _coconut_match_check_0:  #38 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #38 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("s" in _coconut_match_kwargs)):  #38 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_args[0]  #38 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("s")  #38 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_12  #38 (line in Coconut source)
                    if not _coconut_match_kwargs:  #38 (line in Coconut source)
                        _coconut_match_check_0 = True  #38 (line in Coconut source)
                if _coconut_match_check_0:  #38 (line in Coconut source)
                    _coconut_match_check_0 = False  #38 (line in Coconut source)
                    if not _coconut_match_check_0:  #38 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_11, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #38 (line in Coconut source)
                            _coconut_match_temp_13 = _coconut_match_fields(_coconut_match_temp_11, Just, 'Just', 1)  # type: _coconut_matched_fields  #38 (line in Coconut source)
                            if _coconut_match_temp_13 is not None:  #38 (line in Coconut source)
                                _coconut_match_set_name_m = _coconut_match_temp_13[0]  #38 (line in Coconut source)
                                _coconut_match_check_0 = True  #38 (line in Coconut source)
                        if _coconut_match_check_0:  #38 (line in Coconut source)
                            m = _coconut_match_set_name_m  #38 (line in Coconut source)

                    if not _coconut_match_check_0:  #38 (line in Coconut source)
                        _coconut_match_temp_14 = _coconut_match_temp_11  #38 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_14, Identity if TYPE_CHECKING or _coconut_type(Identity) is _coconut_type else _coconut_checkable(Identity)):  #38 (line in Coconut source)
                            _coconut_match_temp_15 = _coconut_match_fields(_coconut_match_temp_14, Identity, 'Identity', 1)  # type: _coconut_matched_fields  #38 (line in Coconut source)
                            if _coconut_match_temp_15 is not None:  #38 (line in Coconut source)
                                _coconut_match_set_name_m = _coconut_match_temp_15[0]  #38 (line in Coconut source)
                                _coconut_match_check_0 = True  #38 (line in Coconut source)
                        if _coconut_match_check_0:  #38 (line in Coconut source)
                            m = _coconut_match_set_name_m  #38 (line in Coconut source)

                if _coconut_match_check_0:  #38 (line in Coconut source)
                    s = _coconut_match_set_name_s  #38 (line in Coconut source)

                    try:  #38 (line in Coconut source)
                        _coconut_tre_check_0 = act is _coconut_recursive_func_0  #38 (line in Coconut source)
                    except _coconut.NameError:  #38 (line in Coconut source)
                        _coconut_tre_check_0 = False  #38 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #38 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(m, s)  #38 (line in Coconut source)
                        continue  #38 (line in Coconut source)
                    else:  #38 (line in Coconut source)
                        return _coconut_tail_call_of(act)(m, s)  #38 (line in Coconut source)


            if not _coconut_match_check_0:  #39 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #39 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("s" in _coconut_match_kwargs)):  #39 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_args[0]  #39 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("s")  #39 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_16, Endo if TYPE_CHECKING or _coconut_type(Endo) is _coconut_type else _coconut_checkable(Endo)):  #39 (line in Coconut source)
                        _coconut_match_temp_18 = _coconut_match_fields(_coconut_match_temp_16, Endo, 'Endo', 1)  # type: _coconut_matched_fields  #39 (line in Coconut source)
                        _coconut_match_set_name_s = _coconut_match_temp_17  #39 (line in Coconut source)
                        if _coconut_match_temp_18 is not None:  #39 (line in Coconut source)
                            _coconut_match_set_name_func = _coconut_match_temp_18[0]  #39 (line in Coconut source)
                            if not _coconut_match_kwargs:  #39 (line in Coconut source)
                                _coconut_match_check_0 = True  #39 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_18 is None:  #39 (line in Coconut source)
                            _coconut_match_check_0 = None  #39 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_16, Endo, 'Endo', 1, ())  #39 (line in Coconut source)
                if _coconut_match_check_0:  #39 (line in Coconut source)
                    func = _coconut_match_set_name_func  #39 (line in Coconut source)
                    s = _coconut_match_set_name_s  #39 (line in Coconut source)

                    return _coconut_tail_call_of(func)(s)  #39 (line in Coconut source)

            if not _coconut_match_check_0:  #40 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #40 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("s" in _coconut_match_kwargs)):  #40 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_args[0]  #40 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("s")  #40 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_19, First if TYPE_CHECKING or _coconut_type(First) is _coconut_type else _coconut_checkable(First)):  #40 (line in Coconut source)
                        _coconut_match_temp_21 = _coconut_match_fields(_coconut_match_temp_19, First, 'First', 1)  # type: _coconut_matched_fields  #40 (line in Coconut source)
                        _coconut_match_set_name_s = _coconut_match_temp_20  #40 (line in Coconut source)
                        if _coconut_match_temp_21 is not None:  #40 (line in Coconut source)
                            _coconut_match_set_name_m = _coconut_match_temp_21[0]  #40 (line in Coconut source)
                            if not _coconut_match_kwargs:  #40 (line in Coconut source)
                                _coconut_match_check_0 = True  #40 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_21 is None:  #40 (line in Coconut source)
                            _coconut_match_check_0 = None  #40 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_19, First, 'First', 1, ())  #40 (line in Coconut source)
                if _coconut_match_check_0:  #40 (line in Coconut source)
                    m = _coconut_match_set_name_m  #40 (line in Coconut source)
                    s = _coconut_match_set_name_s  #40 (line in Coconut source)

                    return _coconut_tail_call_of(fromMaybe)(s, m)  #40 (line in Coconut source)

            if not _coconut_match_check_0:  #41 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #41 (line in Coconut source)
                if _coconut_match_args_len == 2:  #41 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_args[0]  #41 (line in Coconut source)
                    if _coconut_isinstance(_coconut_match_temp_22, _Semigroup.First):  #41 (line in Coconut source)
                        _coconut_match_temp_23 = _coconut_match_fields(_coconut_match_temp_22, _Semigroup.First, '_Semigroup.First', 1)  # type: _coconut_matched_fields  #41 (line in Coconut source)
                        if _coconut_match_temp_23 is not None:  #41 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_23[0]  #41 (line in Coconut source)
                            if not _coconut_match_kwargs:  #41 (line in Coconut source)
                                _coconut_match_check_0 = True  #41 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_23 is None:  #41 (line in Coconut source)
                            _coconut_match_check_0 = None  #41 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_22, _Semigroup.First, '_Semigroup.First', 1, ())  #41 (line in Coconut source)
                if _coconut_match_check_0:  #41 (line in Coconut source)
                    x = _coconut_match_set_name_x  #41 (line in Coconut source)

                    return x  #41 (line in Coconut source)

            if not _coconut_match_check_0:  #42 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #42 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("ms" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("s" in _coconut_match_kwargs)):  #42 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("ms")  #42 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("s")  #42 (line in Coconut source)
                    if (_coconut.isinstance)(_coconut_match_temp_24, (list, tuple)):  #42 (line in Coconut source)
                        _coconut_match_set_name_ms = _coconut_match_temp_24  #42 (line in Coconut source)
                        _coconut_match_set_name_s = _coconut_match_temp_25  #42 (line in Coconut source)
                        if not _coconut_match_kwargs:  #42 (line in Coconut source)
                            _coconut_match_check_0 = True  #42 (line in Coconut source)
                if _coconut_match_check_0:  #42 (line in Coconut source)
                    ms = _coconut_match_set_name_ms  #42 (line in Coconut source)
                    s = _coconut_match_set_name_s  #42 (line in Coconut source)

                    return reduce(lambda s, m: act(m, s), reversed(ms), s)  #42 (line in Coconut source)

            if not _coconut_match_check_0:  # type: ignore  #43 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  # type: ignore  #43 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("n" not in _coconut_match_kwargs):  # type: ignore  #43 (line in Coconut source)
                    if (isinstance)(_coconut_match_args[0], Number):  # type: ignore  #43 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_args[0]  # type: ignore  #43 (line in Coconut source)
                        _coconut_match_temp_26 = _coconut_match_args[1]  # type: ignore  #43 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_26, Sum if TYPE_CHECKING or _coconut_type(Sum) is _coconut_type else _coconut_checkable(Sum)):  # type: ignore  #43 (line in Coconut source)
                            _coconut_match_temp_27 = _coconut_match_fields(_coconut_match_temp_26, Sum, 'Sum', 1)  # type: _coconut_matched_fields  # type: ignore  #43 (line in Coconut source)
                            if _coconut_match_temp_27 is not None:  # type: ignore  #43 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_27[0]  # type: ignore  #43 (line in Coconut source)
                                if not _coconut_match_kwargs:  # type: ignore  #43 (line in Coconut source)
                                    _coconut_match_check_0 = True  # type: ignore  #43 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_27 is None:  # type: ignore  #43 (line in Coconut source)
                                _coconut_match_check_0 = None  # type: ignore  #43 (line in Coconut source)
                                _coconut_match_left_out_0 = (_coconut_match_temp_26, Sum, 'Sum', 1, ())  # type: ignore  #43 (line in Coconut source)
                if _coconut_match_check_0:  # type: ignore  #43 (line in Coconut source)
                    n = _coconut_match_set_name_n  # type: ignore  #43 (line in Coconut source)
                    x = _coconut_match_set_name_x  # type: ignore  #43 (line in Coconut source)

                    return _coconut_tail_call_of(Sum)(n + x)  # type: ignore  #43 (line in Coconut source)

            if not _coconut_match_check_0:  # type: ignore  #44 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  # type: ignore  #44 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("n" not in _coconut_match_kwargs):  # type: ignore  #44 (line in Coconut source)
                    if (isinstance)(_coconut_match_args[0], Number):  # type: ignore  #44 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_args[0]  # type: ignore  #44 (line in Coconut source)
                        _coconut_match_temp_28 = _coconut_match_args[1]  # type: ignore  #44 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_28, Product if TYPE_CHECKING or _coconut_type(Product) is _coconut_type else _coconut_checkable(Product)):  # type: ignore  #44 (line in Coconut source)
                            _coconut_match_temp_29 = _coconut_match_fields(_coconut_match_temp_28, Product, 'Product', 1)  # type: _coconut_matched_fields  # type: ignore  #44 (line in Coconut source)
                            if _coconut_match_temp_29 is not None:  # type: ignore  #44 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_29[0]  # type: ignore  #44 (line in Coconut source)
                                if not _coconut_match_kwargs:  # type: ignore  #44 (line in Coconut source)
                                    _coconut_match_check_0 = True  # type: ignore  #44 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_29 is None:  # type: ignore  #44 (line in Coconut source)
                                _coconut_match_check_0 = None  # type: ignore  #44 (line in Coconut source)
                                _coconut_match_left_out_0 = (_coconut_match_temp_28, Product, 'Product', 1, ())  # type: ignore  #44 (line in Coconut source)
                if _coconut_match_check_0:  # type: ignore  #44 (line in Coconut source)
                    n = _coconut_match_set_name_n  # type: ignore  #44 (line in Coconut source)
                    x = _coconut_match_set_name_x  # type: ignore  #44 (line in Coconut source)

                    return _coconut_tail_call_of(Product)(n * x)  # type: ignore  #44 (line in Coconut source)

            if not _coconut_match_check_0:  #45 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #45 (line in Coconut source)
                if _coconut_match_args_len == 2:  #45 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_args[1]  #45 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_30, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_30, _coconut.list) or _coconut.isinstance(_coconut_match_temp_30, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_30, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_30) == 0):  #45 (line in Coconut source)
                        if not _coconut_match_kwargs:  #45 (line in Coconut source)
                            _coconut_match_check_0 = True  #45 (line in Coconut source)
                if _coconut_match_check_0:  #45 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_30, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_30, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_30, _coconut.str_like_types)):  #45 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_, ())\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #45 (line in Coconut source)

                    return T.cast(T.Any, ())  #45 (line in Coconut source)

            if not _coconut_match_check_0:  #46 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #46 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("m" not in _coconut_match_kwargs):  #46 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_args[0]  #46 (line in Coconut source)
                    if not _coconut_match_kwargs:  #46 (line in Coconut source)
                        _coconut_match_check_0 = True  #46 (line in Coconut source)
                if _coconut_match_check_0:  #46 (line in Coconut source)
                    m = _coconut_match_set_name_m  #46 (line in Coconut source)

                    return _coconut_tail_call_of(noInstance)("Action", m)  #46 (line in Coconut source)



            if not _coconut_match_check_0:  #30 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def act[S]', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #30 (line in Coconut source)
            return None  #30 (line in Coconut source)

    _coconut_recursive_func_0 = act  #30 (line in Coconut source)



_coconut_typevar_M_0 = _coconut.typing.TypeVar("_coconut_typevar_M_0", infer_variance=True)  #49 (line in Coconut source)
if TYPE_CHECKING:  #49 (line in Coconut source)
    class _coconut_data_fields_Regular(_coconut.typing.Tuple['_coconut_typevar_M_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_M_0]):  #49 (line in Coconut source)
        __match_args__ = ('getRegular',)  #49 (line in Coconut source)
        def __new__(cls, getRegular: '_coconut_typevar_M_0'):  #49 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #49 (line in Coconut source)
        @_coconut.property  #49 (line in Coconut source)
        def getRegular(self) -> '_coconut_typevar_M_0':  #49 (line in Coconut source)
            raise _coconut.NotImplementedError()  #49 (line in Coconut source)
else:  #49 (line in Coconut source)
    class _coconut_data_fields_Regular(_coconut.NamedTuple("Regular", [("getRegular", '_coconut_typevar_M_0')]), _coconut.typing.Generic[_coconut_typevar_M_0]):  #49 (line in Coconut source)
        __slots__ = ()  #49 (line in Coconut source)
class Regular(_coconut_data_fields_Regular[_coconut_typevar_M_0], Wrapper, _coconut.typing.Generic[_coconut_typevar_M_0]):  #49 (line in Coconut source)
    """
    newtype Regular m = Regular {getRegular :: m}
    -- what's acted on by joining to the left of it
    """  #53 (line in Coconut source)

    __slots__ = ()  #49 (line in Coconut source)
    _coconut_is_data = True  #49 (line in Coconut source)
    __match_args__ = ('getRegular',)  #49 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #49 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #49 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #49 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #49 (line in Coconut source)
    def __eq__(self, other):  #49 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #49 (line in Coconut source)
    def __hash__(self):  #49 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #49 (line in Coconut source)
    if not TYPE_CHECKING:  #49 (line in Coconut source)
        getRegular: _coconut_typevar_M_0  #49 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #49 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #49 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #49 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #49 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #49 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getRegular,) = _coconut.data_field_getters(1)  #49 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #49 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #49 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #49 (line in Coconut source)
        __iter_getitem__ = None  #49 (line in Coconut source)

    def __actedOnBy__(self, m: _coconut_typevar_M_0) -> Regular[_coconut_typevar_M_0]:  #55 (line in Coconut source)
        return Regular(mappend(m, self.getRegular))  #55 (line in Coconut source)


    @_coconut_tco  #57 (line in Coconut source)
    def __difference__(self, other: Regular[_coconut_typevar_M_0]) -> _coconut_typevar_M_0:  #57 (line in Coconut source)
        return _coconut_tail_call_of(mappend)(  #57 (line in Coconut source)
            self.getRegular, T.cast(T.Any, inv(other.getRegular)))  #58 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getRegular',))  #57 (line in Coconut source)

_coconut_typevar_M_1 = _coconut.typing.TypeVar("_coconut_typevar_M_1", infer_variance=True)  #62 (line in Coconut source)
if TYPE_CHECKING:  #62 (line in Coconut source)
    class _coconut_data_fields_Conjugate(_coconut.typing.Tuple['_coconut_typevar_M_1'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_M_1]):  #62 (line in Coconut source)
        __match_args__ = ('getConjugate',)  #62 (line in Coconut source)
        def __new__(cls, getConjugate: '_coconut_typevar_M_1'):  #62 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #62 (line in Coconut source)
        @_coconut.property  #62 (line in Coconut source)
        def getConjugate(self) -> '_coconut_typevar_M_1':  #62 (line in Coconut source)
            raise _coconut.NotImplementedError()  #62 (line in Coconut source)
else:  #62 (line in Coconut source)
    class _coconut_data_fields_Conjugate(_coconut.NamedTuple("Conjugate", [("getConjugate", '_coconut_typevar_M_1')]), _coconut.typing.Generic[_coconut_typevar_M_1]):  #62 (line in Coconut source)
        __slots__ = ()  #62 (line in Coconut source)
class Conjugate(_coconut_data_fields_Conjugate[_coconut_typevar_M_1], Wrapper, _coconut.typing.Generic[_coconut_typevar_M_1]):  #62 (line in Coconut source)
    """
    newtype Conjugate m = Conjugate {getConjugate :: m}
    -- what's acted on by joining to both sides, with the inverse on the right
    """  #66 (line in Coconut source)

    __slots__ = ()  #62 (line in Coconut source)
    _coconut_is_data = True  #62 (line in Coconut source)
    __match_args__ = ('getConjugate',)  #62 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #62 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #62 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #62 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #62 (line in Coconut source)
    def __eq__(self, other):  #62 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #62 (line in Coconut source)
    def __hash__(self):  #62 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #62 (line in Coconut source)
    if not TYPE_CHECKING:  #62 (line in Coconut source)
        getConjugate: _coconut_typevar_M_1  #62 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #62 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #62 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #62 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #62 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #62 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getConjugate,) = _coconut.data_field_getters(1)  #62 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #62 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #62 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #62 (line in Coconut source)
        __iter_getitem__ = None  #62 (line in Coconut source)

    def __actedOnBy__(self, m: _coconut_typevar_M_1) -> Conjugate[_coconut_typevar_M_1]:  #68 (line in Coconut source)
        return Conjugate(mappend(mappend(m, self.getConjugate), T.cast(T.Any, inv(m))))  #69 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getConjugate',))  #69 (line in Coconut source)

@_coconut_tco  #72 (line in Coconut source)
def difference(x: T.Any, y: T.Any) -> T.Any:  #72 (line in Coconut source)
    """
    difference :: Torsor m s => s -> s -> m
    -- what takes y to x: act(difference(x, y), y) == x
    """  #76 (line in Coconut source)
    return _coconut_tail_call_of(method(x, "__difference__"))(y)  #77 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(difference)  #72 (line in Coconut source)


__all__ = ["act", "Regular", "Conjugate", "difference"]  #80 (line in Coconut source)
