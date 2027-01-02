#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x1889b4de

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Data/Semigroupoid/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Semigroupoid (the semigroupoids package): composition, for the things that
don't have to have an identity.

A pair (x, y) is one, which goes from x to y, as well as everything that
Control.Category composes.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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



if TYPE_CHECKING:  #9 (line in Coconut source)
    import typing as T  #9 (line in Coconut source)
else:  #9 (line in Coconut source)
    try:  #9 (line in Coconut source)
        T = _coconut.typing  #9 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #9 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #9 (line in Coconut source)

from prelude.base.classes import mappend  #11 (line in Coconut source)
from prelude.base.classes import mempty  #11 (line in Coconut source)
from prelude.base.newtype import Wrapper  #12 (line in Coconut source)
from prelude.Control.Category import dot  #13 (line in Coconut source)
from prelude.Control.Category import id  #13 (line in Coconut source)
from prelude.Data.Functor.Const import Const  #14 (line in Coconut source)
from prelude.Data.Functor.Contravariant import Op  #15 (line in Coconut source)
from prelude.Data.Tagged import Tagged  #16 (line in Coconut source)
from prelude.Data.Typeable import Refl  #17 (line in Coconut source)


if TYPE_CHECKING:  #20 (line in Coconut source)
    @_coconut_tco  #20 (line in Coconut source)
    def o(f: T.Any, g: T.Any) -> T.Any:  #20 (line in Coconut source)
        """
    o :: Semigroupoid c => c j k -> c i j -> c i k
    -- f after g
    """  #20 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Const, 'Const', 1)  # type: _coconut_matched_fields  #27 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Tagged, 'Tagged', 1)  # type: _coconut_matched_fields  #28 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Op, 'Op', 1)  # type: _coconut_matched_fields  #29 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((f,)))  #26 (line in Coconut source)
        _coconut_case_item_0 = f  #26 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((g,)))  #26 (line in Coconut source)
        _coconut_case_item_1 = g  #26 (line in Coconut source)
        if _coconut.bool():  #26 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_0, (_coconut.str, _coconut.bytes))  #26 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_0) == 2  #26 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_1, (_coconut.str, _coconut.bytes))  #26 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_1) == 2  #26 (line in Coconut source)
            z = _coconut_case_item_0[1]  # pyright: ignore[reportGeneralTypeIssues]  #26 (line in Coconut source)
            _coconut_case_x_0 = _coconut_case_item_1[0]  # pyright: ignore[reportGeneralTypeIssues]  #26 (line in Coconut source)
            return (_coconut_case_x_0, z)  #26 (line in Coconut source)
        if _coconut.isinstance(g, Const):  #27 (line in Coconut source)
            _coconut_case_x_1 = _coconut.data_fields_tuple(_coconut.fields_of(Const)(g))[0]  #27 (line in Coconut source)
            return Const(_coconut_case_x_1)  #27 (line in Coconut source)
        if _coconut.isinstance(f, Tagged):  #28 (line in Coconut source)
            _coconut_case_x_2 = _coconut.data_fields_tuple(_coconut.fields_of(Tagged)(f))[0]  #28 (line in Coconut source)
            return Tagged(_coconut_case_x_2)  #28 (line in Coconut source)
        _coconut_case_item_2 = f  #29 (line in Coconut source)
        _coconut_case_item_3 = g  #29 (line in Coconut source)
        if _coconut.bool():  #29 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, Op)  #29 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3, Op)  #29 (line in Coconut source)
            _coconut_case_f_0 = _coconut.data_fields_tuple(_coconut.fields_of(Op)(_coconut_case_item_2))[0]  #29 (line in Coconut source)
            _coconut_case_g_0 = _coconut.data_fields_tuple(_coconut.fields_of(Op)(_coconut_case_item_3))[0]  #29 (line in Coconut source)
            return Op(_coconut_base_compose(_coconut_case_f_0, (_coconut_case_g_0, 0, False)))  #29 (line in Coconut source)
        _coconut_case_item_4 = f  #30 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Refl, _coconut.typing.cast(Refl, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #30 (line in Coconut source)
        _coconut_case_item_5 = g  #30 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(Refl, _coconut.typing.cast(Refl, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #30 (line in Coconut source)
        if _coconut.bool():  #30 (line in Coconut source)
            _coconut_case_g_1 = _coconut_sentinel  #30 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_4, _coconut_case_instance_0)  #30 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_5, _coconut_case_instance_1)  #30 (line in Coconut source)
            return _coconut_case_g_1  #30 (line in Coconut source)
        _coconut_case_f_1 = _coconut_case_g_2 = _coconut_sentinel  #31 (line in Coconut source)
        return dot(_coconut_case_f_1, _coconut_case_g_2)  #31 (line in Coconut source)


else:  #20 (line in Coconut source)
    @_coconut_tco  #20 (line in Coconut source)
    @_coconut_match_params('0 f, g', {"f": 'T.Any', "g": 'T.Any', "return": 'T.Any'})  #20 (line in Coconut source)
    def o(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #20 (line in Coconut source)
        """
    o :: Semigroupoid c => c j k -> c i j -> c i k
    -- f after g
    """  #20 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #20 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #20 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #20 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #20 (line in Coconut source)
        if not _coconut_match_check_0:  #26 (line in Coconut source)
            if _coconut_match_args_len == 2:  #26 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #26 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1]  #26 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 2) and ((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_1) == 2):  #26 (line in Coconut source)
                    _coconut_match_set_name_z = _coconut_match_temp_0[1]  #26 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_1[0]  #26 (line in Coconut source)
                    if not _coconut_match_kwargs:  #26 (line in Coconut source)
                        _coconut_match_check_0 = True  #26 (line in Coconut source)
            if _coconut_match_check_0:  #26 (line in Coconut source)
                z = _coconut_match_set_name_z  #26 (line in Coconut source)
                x = _coconut_match_set_name_x  #26 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #26 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((_, z), (x, _))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #26 (line in Coconut source)

                return (x, z)  #26 (line in Coconut source)

        if not _coconut_match_check_0:  #27 (line in Coconut source)
            if _coconut_match_args_len == 2:  #27 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[1]  #27 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, Const if TYPE_CHECKING or _coconut_type(Const) is _coconut_type else _coconut_checkable(Const)):  #27 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, Const, 'Const', 1)  # type: _coconut_matched_fields  #27 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #27 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_3[0]  #27 (line in Coconut source)
                        if not _coconut_match_kwargs:  #27 (line in Coconut source)
                            _coconut_match_check_0 = True  #27 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #27 (line in Coconut source)
                        _coconut_match_check_0 = None  #27 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_2, Const, 'Const', 1, ())  #27 (line in Coconut source)
            if _coconut_match_check_0:  #27 (line in Coconut source)
                x = _coconut_match_set_name_x  #27 (line in Coconut source)

                return _coconut_tail_call_of(Const)(x)  #27 (line in Coconut source)

        if not _coconut_match_check_0:  #28 (line in Coconut source)
            if _coconut_match_args_len == 2:  #28 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #28 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, Tagged if TYPE_CHECKING or _coconut_type(Tagged) is _coconut_type else _coconut_checkable(Tagged)):  #28 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, Tagged, 'Tagged', 1)  # type: _coconut_matched_fields  #28 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #28 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_5[0]  #28 (line in Coconut source)
                        if not _coconut_match_kwargs:  #28 (line in Coconut source)
                            _coconut_match_check_0 = True  #28 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_5 is None:  #28 (line in Coconut source)
                        _coconut_match_check_0 = None  #28 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_4, Tagged, 'Tagged', 1, ())  #28 (line in Coconut source)
            if _coconut_match_check_0:  #28 (line in Coconut source)
                x = _coconut_match_set_name_x  #28 (line in Coconut source)

                return _coconut_tail_call_of(Tagged)(x)  #28 (line in Coconut source)

        if not _coconut_match_check_0:  #29 (line in Coconut source)
            if _coconut_match_args_len == 2:  #29 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #29 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1]  #29 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_6, Op if TYPE_CHECKING or _coconut_type(Op) is _coconut_type else _coconut_checkable(Op))) and (_coconut.isinstance(_coconut_match_temp_7, Op if TYPE_CHECKING or _coconut_type(Op) is _coconut_type else _coconut_checkable(Op))):  #29 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_fields(_coconut_match_temp_6, Op, 'Op', 1)  # type: _coconut_matched_fields  #29 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_7, Op, 'Op', 1)  # type: _coconut_matched_fields  #29 (line in Coconut source)
                    if (_coconut_match_temp_8 is not None) and (_coconut_match_temp_9 is not None):  #29 (line in Coconut source)
                        _coconut_match_set_name_f = _coconut_match_temp_8[0]  #29 (line in Coconut source)
                        _coconut_match_set_name_g = _coconut_match_temp_9[0]  #29 (line in Coconut source)
                        if not _coconut_match_kwargs:  #29 (line in Coconut source)
                            _coconut_match_check_0 = True  #29 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_8 is None:  #29 (line in Coconut source)
                        _coconut_match_check_0 = None  #29 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_6, Op, 'Op', 1, ())  #29 (line in Coconut source)
            if _coconut_match_check_0:  #29 (line in Coconut source)
                f = _coconut_match_set_name_f  #29 (line in Coconut source)
                g = _coconut_match_set_name_g  #29 (line in Coconut source)

                return _coconut_tail_call_of(Op)(_coconut_base_compose(f, (g, 0, False)))  #29 (line in Coconut source)

        if not _coconut_match_check_0:  #30 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #30 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("g" in _coconut_match_kwargs)):  #30 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], Refl):  #30 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("g")  #30 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_10, Refl):  #30 (line in Coconut source)
                        _coconut_match_set_name_g = _coconut_match_temp_10  #30 (line in Coconut source)
                        if not _coconut_match_kwargs:  #30 (line in Coconut source)
                            _coconut_match_check_0 = True  #30 (line in Coconut source)
            if _coconut_match_check_0:  #30 (line in Coconut source)
                g = _coconut_match_set_name_g  #30 (line in Coconut source)

                return g  #30 (line in Coconut source)

        if not _coconut_match_check_0:  #31 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #31 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("f" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("g" in _coconut_match_kwargs)):  #31 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("f")  #31 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("g")  #31 (line in Coconut source)
                _coconut_match_set_name_f = _coconut_match_temp_11  #31 (line in Coconut source)
                _coconut_match_set_name_g = _coconut_match_temp_12  #31 (line in Coconut source)
                if not _coconut_match_kwargs:  #31 (line in Coconut source)
                    _coconut_match_check_0 = True  #31 (line in Coconut source)
            if _coconut_match_check_0:  #31 (line in Coconut source)
                f = _coconut_match_set_name_f  #31 (line in Coconut source)
                g = _coconut_match_set_name_g  #31 (line in Coconut source)

                return _coconut_tail_call_of(dot)(f, g)  #31 (line in Coconut source)



        if not _coconut_match_check_0:  #20 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def o', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #20 (line in Coconut source)




class WrappedCategory(_coconut.NamedTuple("WrappedCategory", [("unwrapCategory", 'T.Any')]), Wrapper):  #34 (line in Coconut source)
    """
    newtype WrappedCategory k a b = WrapCategory {unwrapCategory :: k a b}
    """  #37 (line in Coconut source)

    __slots__ = ()  #34 (line in Coconut source)
    _coconut_is_data = True  #34 (line in Coconut source)
    __match_args__ = ('unwrapCategory',)  #34 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #34 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #34 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #34 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #34 (line in Coconut source)
    def __eq__(self, other):  #34 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #34 (line in Coconut source)
    def __hash__(self):  #34 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #34 (line in Coconut source)
    if not TYPE_CHECKING:  #34 (line in Coconut source)
        unwrapCategory: T.Any  #34 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #34 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #34 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #34 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #34 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #34 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (unwrapCategory,) = _coconut.data_field_getters(1)  #34 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #34 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #34 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #34 (line in Coconut source)
        __iter_getitem__ = None  #34 (line in Coconut source)

    def __andThen__(self, other: WrappedCategory) -> WrappedCategory:  #39 (line in Coconut source)
        return WrappedCategory(dot(other.unwrapCategory, self.unwrapCategory))  #40 (line in Coconut source)


    @staticmethod  #42 (line in Coconut source)
    def __id__() -> WrappedCategory:  #43 (line in Coconut source)
        return WrappedCategory(id)  #43 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('unwrapCategory',))  #43 (line in Coconut source)

WrapCategory = WrappedCategory  #46 (line in Coconut source)


class Semi(_coconut.NamedTuple("Semi", [("getSemi", 'T.Any')]), Wrapper):  #49 (line in Coconut source)
    """
    newtype Semi m a b = Semi {getSemi :: m}
    -- a Semigroup's values, composed with its <>
    """  #53 (line in Coconut source)

    __slots__ = ()  #49 (line in Coconut source)
    _coconut_is_data = True  #49 (line in Coconut source)
    __match_args__ = ('getSemi',)  #49 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #49 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #49 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #49 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #49 (line in Coconut source)
    def __eq__(self, other):  #49 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #49 (line in Coconut source)
    def __hash__(self):  #49 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #49 (line in Coconut source)
    if not TYPE_CHECKING:  #49 (line in Coconut source)
        getSemi: T.Any  #49 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #49 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #49 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #49 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #49 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #49 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getSemi,) = _coconut.data_field_getters(1)  #49 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #49 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #49 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #49 (line in Coconut source)
        __iter_getitem__ = None  #49 (line in Coconut source)

    def __andThen__(self, other: Semi) -> Semi:  #55 (line in Coconut source)
        return Semi(  #55 (line in Coconut source)
            (mappend)(other.getSemi, self.getSemi))  #56 (line in Coconut source)


    @staticmethod  #59 (line in Coconut source)
    def __id__() -> Semi:  #60 (line in Coconut source)
        return Semi(mempty)  #60 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getSemi',))  #60 (line in Coconut source)

__all__ = ["o", "WrappedCategory", "WrapCategory", "Semi"]  #63 (line in Coconut source)
