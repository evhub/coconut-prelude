#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x65f558e5

# Compiled with Coconut version 3.4.0-post_dev137
# This file was compiled from ../../prelude-source/Data/Group.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Group (the groups package): monoids in which everything has an inverse.

A Group is a Monoid with an __inverse__ method, such that x <> invert(x) is
mempty. Sums, Products (of numbers that can be divided), functions to groups, and
tuples of groups are Groups. Haskell's class of Abelian ones, in which x <> y is
always y <> x, has no methods, so there's nothing for it here.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev137', '39', True)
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

from prelude.base.classes import _is_function  #12 (line in Coconut source)
from prelude.base.classes import _is_plain_tuple  #12 (line in Coconut source)
from prelude.base.classes import mappend  #12 (line in Coconut source)
from prelude.base.classes import mempty_as  #12 (line in Coconut source)
from prelude.base.classes import stimes  #12 (line in Coconut source)
from prelude.base.instances import defines  #19 (line in Coconut source)
from prelude.base.instances import method  #19 (line in Coconut source)
from prelude.base.instances import noInstance  #19 (line in Coconut source)
from prelude.Data.Functor.Const import Const  #20 (line in Coconut source)
from prelude.Data.Functor.Contravariant import Op  #21 (line in Coconut source)
from prelude.Data.Functor.Identity import Identity  #22 (line in Coconut source)
from prelude.Data.Monoid import Dual  #23 (line in Coconut source)
from prelude.Data.Monoid import Product  #23 (line in Coconut source)
from prelude.Data.Monoid import Sum  #23 (line in Coconut source)
from prelude.Data.Ord import Down  #24 (line in Coconut source)
from prelude.Data.Proxy import Proxy  #25 (line in Coconut source)
from prelude.util import type_parts  #26 (line in Coconut source)


class Group(T.Protocol):  #29 (line in Coconut source)
    """
    class Monoid m => Group m where
        invert :: m -> m
        (~~) :: m -> m -> m
        pow :: Integral x => m -> x -> m
    -- only __inverse__ is needed. pow uses __stimes__, if there is one
    """  #36 (line in Coconut source)
    def __inverse__(self) -> T.Any:  #37 (line in Coconut source)
        ...  #37 (line in Coconut source)



    #: newtypes of something that's a group itself

    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #37 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #37 (line in Coconut source)

_wrappers = (Dual, Down, Const, Identity)  #43 (line in Coconut source)


if TYPE_CHECKING:  #46 (line in Coconut source)
    _coconut_typevar_G_0 = _coconut.typing.TypeVar("_coconut_typevar_G_0", infer_variance=True)  #46 (line in Coconut source)
    @_coconut_tco  #46 (line in Coconut source)
    def invert(x: _coconut_typevar_G_0) -> _coconut_typevar_G_0:  #46 (line in Coconut source)
        """
    invert :: Group m => m -> m
    """  #46 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Sum, 'Sum', 1)  # type: _coconut_matched_fields  #52 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Product, 'Product', 1)  # type: _coconut_matched_fields  #53 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Op, 'Op', 1)  # type: _coconut_matched_fields  #57 (line in Coconut source)
        if (defines)(x, "__inverse__"):  #51 (line in Coconut source)
            return method(x, "__inverse__")()  #51 (line in Coconut source)
        if _coconut.isinstance(x, Sum):  #52 (line in Coconut source)
            _coconut_case_x_0 = _coconut_sentinel  #52 (line in Coconut source)
            return T.cast(T.Any, Sum(-T.cast(T.Any, _coconut_case_x_0)))  #52 (line in Coconut source)
        if _coconut.isinstance(x, Product):  #53 (line in Coconut source)
            _coconut_case_x_1 = _coconut_sentinel  #53 (line in Coconut source)
            return T.cast(T.Any, Product(1 / T.cast(T.Any, _coconut_case_x_1)))  #53 (line in Coconut source)
        _coconut_case_x_2 = _coconut_sentinel  #54 (line in Coconut source)
        if (isinstance)(_coconut_case_x_2, _wrappers):  #54 (line in Coconut source)
            return (T.cast(T.Any, type(_coconut_case_x_2))(invert(T.cast(T.Any, _coconut_case_x_2)[0])))  #55 (line in Coconut source)
        if _coconut.isinstance(x, Op):  #57 (line in Coconut source)
            func = _coconut_sentinel  #57 (line in Coconut source)
            return T.cast(T.Any, Op(_coconut_base_compose(func, (invert, 0, False))))  #57 (line in Coconut source)
        _coconut_case_x_3 = _coconut_sentinel  #58 (line in Coconut source)
        if (isinstance)(_coconut_case_x_3, Proxy):  #58 (line in Coconut source)
            return T.cast(T.Any, _coconut_case_x_3)  #58 (line in Coconut source)
        _coconut_case_x_4 = _coconut_sentinel  #59 (line in Coconut source)
        if (_is_plain_tuple)(_coconut_case_x_4):  #59 (line in Coconut source)
            return T.cast(T.Any, tuple(map(invert, T.cast(T.Any, _coconut_case_x_4))))  #59 (line in Coconut source)
        _coconut_case_x_5 = _coconut_sentinel  #60 (line in Coconut source)
        if (_is_function)(_coconut_case_x_5):  #60 (line in Coconut source)
            return T.cast(T.Any, _coconut_base_compose(T.cast(T.Any, _coconut_case_x_5), (invert, 0, False)))  #60 (line in Coconut source)
        _coconut_case_x_6 = _coconut_sentinel  #61 (line in Coconut source)
        return noInstance("Group", _coconut_case_x_6)  #61 (line in Coconut source)


else:  #46 (line in Coconut source)
    @_coconut_tco  #46 (line in Coconut source)
    @_coconut_match_params('0 x')  #46 (line in Coconut source)
    def invert(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #46 (line in Coconut source)
        """
    invert :: Group m => m -> m
    """  #46 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #46 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #46 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #46 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #46 (line in Coconut source)
        if not _coconut_match_check_0:  #51 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #51 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #51 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #51 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_0  #51 (line in Coconut source)
                if not _coconut_match_kwargs:  #51 (line in Coconut source)
                    _coconut_match_check_0 = True  #51 (line in Coconut source)
            if _coconut_match_check_0:  #51 (line in Coconut source)
                x = _coconut_match_set_name_x  #51 (line in Coconut source)
                if (defines)(x, "__inverse__"):  #51 (line in Coconut source)

                    return _coconut_tail_call_of(method(x, "__inverse__"))()  #51 (line in Coconut source)
                else:  #51 (line in Coconut source)
                    _coconut_match_check_0 = False  #51 (line in Coconut source)

        if not _coconut_match_check_0:  #52 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #52 (line in Coconut source)
            if _coconut_match_args_len == 1:  #52 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0]  #52 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_1, Sum if TYPE_CHECKING or _coconut_type(Sum) is _coconut_type else _coconut_checkable(Sum)):  #52 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_fields(_coconut_match_temp_1, Sum, 'Sum', 1)  # type: _coconut_matched_fields  #52 (line in Coconut source)
                    if _coconut_match_temp_2 is not None:  #52 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_2[0]  #52 (line in Coconut source)
                        if not _coconut_match_kwargs:  #52 (line in Coconut source)
                            _coconut_match_check_0 = True  #52 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_2 is None:  #52 (line in Coconut source)
                        _coconut_match_check_0 = None  #52 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_1, Sum, 'Sum', 1, ())  #52 (line in Coconut source)
            if _coconut_match_check_0:  #52 (line in Coconut source)
                x = _coconut_match_set_name_x  #52 (line in Coconut source)

                return T.cast(T.Any, Sum(-T.cast(T.Any, x)))  #52 (line in Coconut source)

        if not _coconut_match_check_0:  #53 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #53 (line in Coconut source)
            if _coconut_match_args_len == 1:  #53 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0]  #53 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_3, Product if TYPE_CHECKING or _coconut_type(Product) is _coconut_type else _coconut_checkable(Product)):  #53 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_fields(_coconut_match_temp_3, Product, 'Product', 1)  # type: _coconut_matched_fields  #53 (line in Coconut source)
                    if _coconut_match_temp_4 is not None:  #53 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_4[0]  #53 (line in Coconut source)
                        if not _coconut_match_kwargs:  #53 (line in Coconut source)
                            _coconut_match_check_0 = True  #53 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_4 is None:  #53 (line in Coconut source)
                        _coconut_match_check_0 = None  #53 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_3, Product, 'Product', 1, ())  #53 (line in Coconut source)
            if _coconut_match_check_0:  #53 (line in Coconut source)
                x = _coconut_match_set_name_x  #53 (line in Coconut source)

                return T.cast(T.Any, Product(1 / T.cast(T.Any, x)))  #53 (line in Coconut source)

        if not _coconut_match_check_0:  #54 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #54 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #54 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #54 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_5  #54 (line in Coconut source)
                if not _coconut_match_kwargs:  #54 (line in Coconut source)
                    _coconut_match_check_0 = True  #54 (line in Coconut source)
            if _coconut_match_check_0:  #54 (line in Coconut source)
                x = _coconut_match_set_name_x  #54 (line in Coconut source)
                if (isinstance)(x, _wrappers):  #54 (line in Coconut source)

                    return (T.cast(T.Any, type(x))(invert(T.cast(T.Any, x)[0])))  #55 (line in Coconut source)
                else:  #54 (line in Coconut source)
                    _coconut_match_check_0 = False  #54 (line in Coconut source)

        if not _coconut_match_check_0:  #57 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #57 (line in Coconut source)
            if _coconut_match_args_len == 1:  #57 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #57 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, Op if TYPE_CHECKING or _coconut_type(Op) is _coconut_type else _coconut_checkable(Op)):  #57 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, Op, 'Op', 1)  # type: _coconut_matched_fields  #57 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #57 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_7[0]  #57 (line in Coconut source)
                        if not _coconut_match_kwargs:  #57 (line in Coconut source)
                            _coconut_match_check_0 = True  #57 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_7 is None:  #57 (line in Coconut source)
                        _coconut_match_check_0 = None  #57 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_6, Op, 'Op', 1, ())  #57 (line in Coconut source)
            if _coconut_match_check_0:  #57 (line in Coconut source)
                func = _coconut_match_set_name_func  #57 (line in Coconut source)

                return T.cast(T.Any, Op(_coconut_base_compose(func, (invert, 0, False))))  #57 (line in Coconut source)

        if not _coconut_match_check_0:  #58 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #58 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #58 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #58 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_8  #58 (line in Coconut source)
                if not _coconut_match_kwargs:  #58 (line in Coconut source)
                    _coconut_match_check_0 = True  #58 (line in Coconut source)
            if _coconut_match_check_0:  #58 (line in Coconut source)
                x = _coconut_match_set_name_x  #58 (line in Coconut source)
                if (isinstance)(x, Proxy):  #58 (line in Coconut source)

                    return T.cast(T.Any, x)  #58 (line in Coconut source)
                else:  #58 (line in Coconut source)
                    _coconut_match_check_0 = False  #58 (line in Coconut source)

        if not _coconut_match_check_0:  #59 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #59 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #59 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #59 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_9  #59 (line in Coconut source)
                if not _coconut_match_kwargs:  #59 (line in Coconut source)
                    _coconut_match_check_0 = True  #59 (line in Coconut source)
            if _coconut_match_check_0:  #59 (line in Coconut source)
                x = _coconut_match_set_name_x  #59 (line in Coconut source)
                if (_is_plain_tuple)(x):  #59 (line in Coconut source)

                    return T.cast(T.Any, tuple(map(invert, T.cast(T.Any, x))))  #59 (line in Coconut source)
                else:  #59 (line in Coconut source)
                    _coconut_match_check_0 = False  #59 (line in Coconut source)

        if not _coconut_match_check_0:  #60 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #60 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #60 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #60 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_10  #60 (line in Coconut source)
                if not _coconut_match_kwargs:  #60 (line in Coconut source)
                    _coconut_match_check_0 = True  #60 (line in Coconut source)
            if _coconut_match_check_0:  #60 (line in Coconut source)
                x = _coconut_match_set_name_x  #60 (line in Coconut source)
                if (_is_function)(x):  #60 (line in Coconut source)

                    return T.cast(T.Any, _coconut_base_compose(T.cast(T.Any, x), (invert, 0, False)))  #60 (line in Coconut source)
                else:  #60 (line in Coconut source)
                    _coconut_match_check_0 = False  #60 (line in Coconut source)

        if not _coconut_match_check_0:  #61 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #61 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #61 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #61 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_11  #61 (line in Coconut source)
                if not _coconut_match_kwargs:  #61 (line in Coconut source)
                    _coconut_match_check_0 = True  #61 (line in Coconut source)
            if _coconut_match_check_0:  #61 (line in Coconut source)
                x = _coconut_match_set_name_x  #61 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("Group", x)  #61 (line in Coconut source)



        if not _coconut_match_check_0:  #46 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def invert[G]', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #46 (line in Coconut source)




_coconut_typevar_G_1 = _coconut.typing.TypeVar("_coconut_typevar_G_1", infer_variance=True)  #64 (line in Coconut source)

@_coconut_tco  #68 (line in Coconut source)
def minus(x: _coconut_typevar_G_1, y: _coconut_typevar_G_1) -> _coconut_typevar_G_1:  #64 (line in Coconut source)
    """
    (~~) :: Group m => m -> m -> m
    -- x <> invert(y)
    """  #68 (line in Coconut source)
    return _coconut_tail_call_of((mappend))(x, invert(y))  #69 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(minus)  #64 (line in Coconut source)


_coconut_op_U7e_U7e = minus  #72 (line in Coconut source)


if TYPE_CHECKING:  #75 (line in Coconut source)
    _coconut_typevar_G_2 = _coconut.typing.TypeVar("_coconut_typevar_G_2", infer_variance=True)  #75 (line in Coconut source)
    @_coconut_tco  #75 (line in Coconut source)
    def pow(x: _coconut_typevar_G_2, n: int) -> _coconut_typevar_G_2:  #75 (line in Coconut source)
        """
    pow :: (Group m, Integral x) => m -> x -> m
    -- x <> x <> … n times, or the inverse of that if n is negative
    """  #75 (line in Coconut source)

        _coconut_case_fields_3 = _coconut_match_fields(None, Sum, 'Sum', 1)  # type: _coconut_matched_fields  #81 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, Product, 'Product', 1)  # type: _coconut_matched_fields  #82 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, Op, 'Op', 1)  # type: _coconut_matched_fields  #89 (line in Coconut source)
        if _coconut.isinstance(x, Sum):  #81 (line in Coconut source)
            _coconut_case_x_7 = _coconut.data_fields_tuple(_coconut.fields_of(Sum)(x))[0]  #81 (line in Coconut source)
            return T.cast(T.Any, Sum(T.cast(T.Any, _coconut_case_x_7) * n))  #81 (line in Coconut source)
        if _coconut.isinstance(x, Product):  #82 (line in Coconut source)
            _coconut_case_x_8 = _coconut.data_fields_tuple(_coconut.fields_of(Product)(x))[0]  #82 (line in Coconut source)
            return T.cast(T.Any, Product(T.cast(T.Any, _coconut_case_x_8)**n))  #82 (line in Coconut source)
        if _coconut.bool():  #83 (line in Coconut source)
            _coconut_case_x_9 = _coconut_sentinel  #83 (line in Coconut source)
            return T.cast(  #83 (line in Coconut source)
                T.Any, tuple((pow(y, n) for y in T.cast(T.Any, _coconut_case_x_9))))  #84 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(_wrappers, _coconut.typing.cast(_wrappers, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #86 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_0):  #87 (line in Coconut source)
            _coconut_case_x_10 = _coconut_sentinel  #86 (line in Coconut source)
            return (T.cast(T.Any, type(_coconut_case_x_10))(pow(T.cast(T.Any, _coconut_case_x_10)[0], n)))  #87 (line in Coconut source)
        if _coconut.isinstance(x, Op):  #89 (line in Coconut source)
            func = _coconut_sentinel  #89 (line in Coconut source)
            return T.cast(T.Any, Op(_coconut_base_compose(func, (_coconut_complex_partial(pow, {1: n}, 2, ()), 0, False))))  #89 (line in Coconut source)
        _coconut_case_x_11 = _coconut_sentinel  #90 (line in Coconut source)
        if (_is_function)(_coconut_case_x_11) and not (defines)(_coconut_case_x_11, "__inverse__"):  #90 (line in Coconut source)
            return (T.cast(T.Any, _coconut_base_compose(T.cast(T.Any, _coconut_case_x_11), (_coconut_complex_partial(pow, {1: n}, 2, ()), 0, False))))  #91 (line in Coconut source)
        if n == 0:  #93 (line in Coconut source)
            _coconut_case_x_12 = _coconut_sentinel  #93 (line in Coconut source)
            return mempty_as(_coconut_case_x_12)  #93 (line in Coconut source)
        _coconut_case_x_13 = _coconut_sentinel  #94 (line in Coconut source)
        return stimes(n, _coconut_case_x_13) if n > 0 else invert(stimes(-n, _coconut_case_x_13))  #94 (line in Coconut source)


else:  #75 (line in Coconut source)
    @_coconut_tco  #75 (line in Coconut source)
    @_coconut_match_params('0 x, n', {"n": 'int'})  #75 (line in Coconut source)
    def pow(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #75 (line in Coconut source)
        """
    pow :: (Group m, Integral x) => m -> x -> m
    -- x <> x <> … n times, or the inverse of that if n is negative
    """  #75 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #75 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #75 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #75 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #75 (line in Coconut source)
        if not _coconut_match_check_1:  #81 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #81 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("n" in _coconut_match_kwargs)):  #81 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0]  #81 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("n")  #81 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_12, Sum if TYPE_CHECKING or _coconut_type(Sum) is _coconut_type else _coconut_checkable(Sum)):  #81 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_fields(_coconut_match_temp_12, Sum, 'Sum', 1)  # type: _coconut_matched_fields  #81 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_13  #81 (line in Coconut source)
                    if _coconut_match_temp_14 is not None:  #81 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_14[0]  #81 (line in Coconut source)
                        if not _coconut_match_kwargs:  #81 (line in Coconut source)
                            _coconut_match_check_1 = True  #81 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_14 is None:  #81 (line in Coconut source)
                        _coconut_match_check_1 = None  #81 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_12, Sum, 'Sum', 1, ())  #81 (line in Coconut source)
            if _coconut_match_check_1:  #81 (line in Coconut source)
                x = _coconut_match_set_name_x  #81 (line in Coconut source)
                n = _coconut_match_set_name_n  #81 (line in Coconut source)

                return T.cast(T.Any, Sum(T.cast(T.Any, x) * n))  #81 (line in Coconut source)

        if not _coconut_match_check_1:  #82 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #82 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("n" in _coconut_match_kwargs)):  #82 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0]  #82 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("n")  #82 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_15, Product if TYPE_CHECKING or _coconut_type(Product) is _coconut_type else _coconut_checkable(Product)):  #82 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_fields(_coconut_match_temp_15, Product, 'Product', 1)  # type: _coconut_matched_fields  #82 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_16  #82 (line in Coconut source)
                    if _coconut_match_temp_17 is not None:  #82 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_17[0]  #82 (line in Coconut source)
                        if not _coconut_match_kwargs:  #82 (line in Coconut source)
                            _coconut_match_check_1 = True  #82 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_17 is None:  #82 (line in Coconut source)
                        _coconut_match_check_1 = None  #82 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_15, Product, 'Product', 1, ())  #82 (line in Coconut source)
            if _coconut_match_check_1:  #82 (line in Coconut source)
                x = _coconut_match_set_name_x  #82 (line in Coconut source)
                n = _coconut_match_set_name_n  #82 (line in Coconut source)

                return T.cast(T.Any, Product(T.cast(T.Any, x)**n))  #82 (line in Coconut source)

        if not _coconut_match_check_1:  #83 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #83 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("n" in _coconut_match_kwargs)):  #83 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #83 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("n")  #83 (line in Coconut source)
                if (_is_plain_tuple)(_coconut_match_temp_18):  #83 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_18  #83 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_19  #83 (line in Coconut source)
                    if not _coconut_match_kwargs:  #83 (line in Coconut source)
                        _coconut_match_check_1 = True  #83 (line in Coconut source)
            if _coconut_match_check_1:  #83 (line in Coconut source)
                x = _coconut_match_set_name_x  #83 (line in Coconut source)
                n = _coconut_match_set_name_n  #83 (line in Coconut source)

                return T.cast(  #83 (line in Coconut source)
                    T.Any, tuple((pow(y, n) for y in T.cast(T.Any, x))))  #84 (line in Coconut source)

        if not _coconut_match_check_1:  #86 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #86 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("n" in _coconut_match_kwargs)):  #86 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #86 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("n")  #86 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_20, _wrappers):  #86 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_20  #86 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_21  #86 (line in Coconut source)
                    if not _coconut_match_kwargs:  #86 (line in Coconut source)
                        _coconut_match_check_1 = True  #86 (line in Coconut source)
            if _coconut_match_check_1:  #86 (line in Coconut source)
                x = _coconut_match_set_name_x  #86 (line in Coconut source)
                n = _coconut_match_set_name_n  #86 (line in Coconut source)

                return (T.cast(T.Any, type(x))(pow(T.cast(T.Any, x)[0], n)))  #87 (line in Coconut source)

        if not _coconut_match_check_1:  #89 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #89 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("n" in _coconut_match_kwargs)):  #89 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[0]  #89 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("n")  #89 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_22, Op if TYPE_CHECKING or _coconut_type(Op) is _coconut_type else _coconut_checkable(Op)):  #89 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_fields(_coconut_match_temp_22, Op, 'Op', 1)  # type: _coconut_matched_fields  #89 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_23  #89 (line in Coconut source)
                    if _coconut_match_temp_24 is not None:  #89 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_24[0]  #89 (line in Coconut source)
                        if not _coconut_match_kwargs:  #89 (line in Coconut source)
                            _coconut_match_check_1 = True  #89 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_24 is None:  #89 (line in Coconut source)
                        _coconut_match_check_1 = None  #89 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_22, Op, 'Op', 1, ())  #89 (line in Coconut source)
            if _coconut_match_check_1:  #89 (line in Coconut source)
                func = _coconut_match_set_name_func  #89 (line in Coconut source)
                n = _coconut_match_set_name_n  #89 (line in Coconut source)

                return T.cast(T.Any, Op(_coconut_base_compose(func, (_coconut_complex_partial(pow, {1: n}, 2, ()), 0, False))))  #89 (line in Coconut source)

        if not _coconut_match_check_1:  #90 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #90 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("n" in _coconut_match_kwargs)):  #90 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #90 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("n")  #90 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_25  #90 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_26  #90 (line in Coconut source)
                if not _coconut_match_kwargs:  #90 (line in Coconut source)
                    _coconut_match_check_1 = True  #90 (line in Coconut source)
            if _coconut_match_check_1:  #90 (line in Coconut source)
                x = _coconut_match_set_name_x  #90 (line in Coconut source)
                n = _coconut_match_set_name_n  #90 (line in Coconut source)
                if (_is_function)(x) and not (defines)(x, "__inverse__"):  #90 (line in Coconut source)

                    return (T.cast(T.Any, _coconut_base_compose(T.cast(T.Any, x), (_coconut_complex_partial(pow, {1: n}, 2, ()), 0, False))))  #91 (line in Coconut source)
                else:  #90 (line in Coconut source)
                    _coconut_match_check_1 = False  #90 (line in Coconut source)

        if not _coconut_match_check_1:  #93 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #93 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  #93 (line in Coconut source)
                if _coconut_match_args[1] == 0:  #93 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_args[0]  #93 (line in Coconut source)
                    if not _coconut_match_kwargs:  #93 (line in Coconut source)
                        _coconut_match_check_1 = True  #93 (line in Coconut source)
            if _coconut_match_check_1:  #93 (line in Coconut source)
                x = _coconut_match_set_name_x  #93 (line in Coconut source)

                return _coconut_tail_call_of(mempty_as)(x)  #93 (line in Coconut source)

        if not _coconut_match_check_1:  #94 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #94 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("n" in _coconut_match_kwargs)):  #94 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #94 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("n")  #94 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_27  #94 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_28  #94 (line in Coconut source)
                if not _coconut_match_kwargs:  #94 (line in Coconut source)
                    _coconut_match_check_1 = True  #94 (line in Coconut source)
            if _coconut_match_check_1:  #94 (line in Coconut source)
                x = _coconut_match_set_name_x  #94 (line in Coconut source)
                n = _coconut_match_set_name_n  #94 (line in Coconut source)

                if n > 0:  #94 (line in Coconut source)
                    return _coconut_tail_call_of(stimes)(n, x)  #94 (line in Coconut source)
                return _coconut_tail_call_of(invert)(stimes(-n, x))  #94 (line in Coconut source)



        if not _coconut_match_check_1:  #75 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def \\pow[G]', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #75 (line in Coconut source)




@_coconut_tco  #97 (line in Coconut source)
def generator(tp: T.Any) -> T.Any:  #97 (line in Coconut source)
    """
    generator :: Cyclic a => a
    -- a value that gives every other one when it's combined with itself, given the type: Sum's
    -- is Sum(1). A Cyclic defines a static __generator__ method
    """  #102 (line in Coconut source)
    return _coconut_tail_call_of(_generator)(*type_parts(tp))  #103 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(generator)  #97 (line in Coconut source)


if TYPE_CHECKING:  #106 (line in Coconut source)
    @_coconut_tco  #106 (line in Coconut source)
    def _generator(origin: T.Any, args: T.Tuple[T.Any, ...]) -> T.Any:  #106 (line in Coconut source)

        _coconut_case_tp_0 = origin  #108 (line in Coconut source)
        if (defines)(_coconut_case_tp_0, "__generator__"):  #108 (line in Coconut source)
            return method(_coconut_case_tp_0, "__generator__")()  #108 (line in Coconut source)
        _coconut_case_tp_1 = _coconut_sentinel  #109 (line in Coconut source)
        if _coconut_case_tp_1 is Sum:  #109 (line in Coconut source)
            return Sum(1)  #109 (line in Coconut source)
        _coconut_case_tp_2 = _coconut_sentinel  #110 (line in Coconut source)
        if _coconut_case_tp_2 in _wrappers and args:  #110 (line in Coconut source)
            return _coconut_case_tp_2(generator(args[0]))  #110 (line in Coconut source)
        _coconut_case_tp_3 = _coconut_sentinel  #111 (line in Coconut source)
        if _coconut_case_tp_3 is Proxy:  #111 (line in Coconut source)
            return Proxy()  #111 (line in Coconut source)
        _coconut_case_tp_4 = _coconut_case_args_0 = _coconut_sentinel  #112 (line in Coconut source)
        if _coconut_case_tp_4 is tuple and not _coconut_case_args_0:  #112 (line in Coconut source)
            return ()  #112 (line in Coconut source)
        _coconut_case_tp_5 = _coconut_sentinel  #113 (line in Coconut source)
        return noInstance("Cyclic", _coconut_case_tp_5)  #113 (line in Coconut source)


else:  #106 (line in Coconut source)
    @_coconut_tco  #106 (line in Coconut source)
    @_coconut_match_params('1 origin, args', {"origin": 'T.Any', "args": 'T.Tuple[T.Any, ...]', "return": 'T.Any'})  #106 (line in Coconut source)
    def _generator(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #106 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #106 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #106 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #106 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #106 (line in Coconut source)
        if not _coconut_match_check_2:  #108 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("tp" not in _coconut_match_kwargs):  #108 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_args[0]  #108 (line in Coconut source)
                if not _coconut_match_kwargs:  #108 (line in Coconut source)
                    _coconut_match_check_2 = True  #108 (line in Coconut source)
            if _coconut_match_check_2:  #108 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #108 (line in Coconut source)
                if (defines)(tp, "__generator__"):  #108 (line in Coconut source)

                    return _coconut_tail_call_of(method(tp, "__generator__"))()  #108 (line in Coconut source)
                else:  #108 (line in Coconut source)
                    _coconut_match_check_2 = False  #108 (line in Coconut source)

        if not _coconut_match_check_2:  #109 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("tp" not in _coconut_match_kwargs):  #109 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_args[0]  #109 (line in Coconut source)
                if not _coconut_match_kwargs:  #109 (line in Coconut source)
                    _coconut_match_check_2 = True  #109 (line in Coconut source)
            if _coconut_match_check_2:  #109 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #109 (line in Coconut source)
                if tp is Sum:  #109 (line in Coconut source)

                    return _coconut_tail_call_of(Sum)(1)  #109 (line in Coconut source)
                else:  #109 (line in Coconut source)
                    _coconut_match_check_2 = False  #109 (line in Coconut source)

        if not _coconut_match_check_2:  #110 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #110 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)):  #110 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #110 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #110 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_29  #110 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_30  #110 (line in Coconut source)
                if not _coconut_match_kwargs:  #110 (line in Coconut source)
                    _coconut_match_check_2 = True  #110 (line in Coconut source)
            if _coconut_match_check_2:  #110 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #110 (line in Coconut source)
                args = _coconut_match_set_name_args  #110 (line in Coconut source)
                if tp in _wrappers and args:  #110 (line in Coconut source)

                    return _coconut_tail_call_of(tp)(generator(args[0]))  #110 (line in Coconut source)
                else:  #110 (line in Coconut source)
                    _coconut_match_check_2 = False  #110 (line in Coconut source)

        if not _coconut_match_check_2:  #111 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #111 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("tp" not in _coconut_match_kwargs):  #111 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_args[0]  #111 (line in Coconut source)
                if not _coconut_match_kwargs:  #111 (line in Coconut source)
                    _coconut_match_check_2 = True  #111 (line in Coconut source)
            if _coconut_match_check_2:  #111 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #111 (line in Coconut source)
                if tp is Proxy:  #111 (line in Coconut source)

                    return _coconut_tail_call_of(Proxy)()  #111 (line in Coconut source)
                else:  #111 (line in Coconut source)
                    _coconut_match_check_2 = False  #111 (line in Coconut source)

        if not _coconut_match_check_2:  #112 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #112 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)):  #112 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #112 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #112 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_31  #112 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_32  #112 (line in Coconut source)
                if not _coconut_match_kwargs:  #112 (line in Coconut source)
                    _coconut_match_check_2 = True  #112 (line in Coconut source)
            if _coconut_match_check_2:  #112 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #112 (line in Coconut source)
                args = _coconut_match_set_name_args  #112 (line in Coconut source)
                if tp is tuple and not args:  #112 (line in Coconut source)

                    return ()  #112 (line in Coconut source)
                else:  #112 (line in Coconut source)
                    _coconut_match_check_2 = False  #112 (line in Coconut source)

        if not _coconut_match_check_2:  #113 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #113 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("tp" not in _coconut_match_kwargs):  #113 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_args[0]  #113 (line in Coconut source)
                if not _coconut_match_kwargs:  #113 (line in Coconut source)
                    _coconut_match_check_2 = True  #113 (line in Coconut source)
            if _coconut_match_check_2:  #113 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #113 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("Cyclic", tp)  #113 (line in Coconut source)



        if _coconut_match_check_2 is False:  #106 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _generator', _coconut_match_args, _coconut_match_kwargs)  #106 (line in Coconut source)




@_coconut_tco  #116 (line in Coconut source)
def generated(tp: T.Any) -> _coconut.typing.Iterable[T.Any]:  #116 (line in Coconut source)
    """
    generated :: Cyclic a => [a]
    -- mempty, the generator, twice the generator, …, forever
    """  #120 (line in Coconut source)
    _coconut_where_start_0 = generator(tp)  #122 (line in Coconut source)


    return _coconut_tail_call_of(iterate)(_coconut_partial(mappend, _coconut_where_start_0), mempty_as(_coconut_where_start_0))  #121 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(generated)  #116 (line in Coconut source)


def generated_(tp: T.Any) -> _coconut.typing.Iterable[T.Any]:  #125 (line in Coconut source)
    """
    generated' :: (Eq a, Cyclic a) => [a]
    -- the generator, twice the generator, …, until it's the generator again
    """  #129 (line in Coconut source)
    _coconut_where_start_1 = generator(tp)  #131 (line in Coconut source)


    return _coconut_chain(_coconut_lazy_list(_coconut_func() for _coconut_func in (lambda: (_coconut_where_start_1,), lambda: takewhile((_coconut_complex_partial(_coconut.operator.ne, {1: _coconut_where_start_1}, 2, ())), _coconut_iter_getitem(iterate(_coconut_partial(mappend, _coconut_where_start_1), _coconut_where_start_1), _coconut.slice(1, None))))))  #130 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(generated_)  #125 (line in Coconut source)


__all__ = ["_coconut_op_U7e_U7e",  #134 (line in Coconut source)
    "Group",  #136 (line in Coconut source)
    "invert",  #137 (line in Coconut source)
    "minus",  #138 (line in Coconut source)
    "pow",  #139 (line in Coconut source)
    "generator",  #140 (line in Coconut source)
    "generated",  #141 (line in Coconut source)
    "generated_"]  #142 (line in Coconut source)
