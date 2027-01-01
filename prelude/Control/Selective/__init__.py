#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x724f62c4

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../prelude-source/Control/Selective/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Selective (the selective package): between Applicative and Monad.

A selective functor can skip an effect depending on the result of another,
like a Monad, but the effects that it could have are known in advance, like
an Applicative's:

    whenS(asksYesNo("Delete it?"), delete)
    getOver(ifS(Over(["ask"]), Over(["yes"]), Over(["no"]))) == ["ask", "yes", "no"]
    getUnder(ifS(Under(["ask"]), Under(["yes"]), Under(["no"]))) == ["ask"]

Every Monad is one, as is every Applicative (which never skips anything);
define __select__ for a type to do something else.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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
if TYPE_CHECKING:
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
else:
    from __coconut__ import *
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



if TYPE_CHECKING:  #16 (line in Coconut source)
    import typing as T  #16 (line in Coconut source)
else:  #16 (line in Coconut source)
    try:  #16 (line in Coconut source)
        T = _coconut.typing  #16 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #16 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #16 (line in Coconut source)

from prelude.base.classes import fmap  #18 (line in Coconut source)
from prelude.base.classes import asTypeOf  #18 (line in Coconut source)
from prelude.base.classes import bind  #18 (line in Coconut source)
from prelude.base.classes import liftA2  #18 (line in Coconut source)
from prelude.base.classes import mappend  #18 (line in Coconut source)
from prelude.base.classes import mempty  #18 (line in Coconut source)
from prelude.base.classes import pure  #18 (line in Coconut source)
from prelude.base.classes import Polymorphic  #18 (line in Coconut source)
from prelude.base.enum import enumFromTo  #28 (line in Coconut source)
from prelude.base.enum import minBound  #28 (line in Coconut source)
from prelude.base.enum import maxBound  #28 (line in Coconut source)
from prelude.base.foldable import foldr  #29 (line in Coconut source)
from prelude.base.instances import defines  #30 (line in Coconut source)
from prelude.base.instances import method  #30 (line in Coconut source)
from prelude.base.newtype import Wrapper  #31 (line in Coconut source)
from prelude.base.types import Left  #32 (line in Coconut source)
from prelude.base.types import Right  #32 (line in Coconut source)
from prelude.base.types import either  #32 (line in Coconut source)
from prelude.base.types import maybe  #32 (line in Coconut source)
from prelude.Control.Monad.Extra import loopM  #33 (line in Coconut source)
from prelude.typevars import TypeForm  #34 (line in Coconut source)


# Instances:


class Selective(T.Protocol):  #40 (line in Coconut source)
    """
    class Applicative f => Selective f where
        select :: f (Either a b) -> f (a -> b) -> f b
    """  #44 (line in Coconut source)
    def __select__(self, other: T.Any, /) -> T.Any:  #45 (line in Coconut source)
        ...  #45 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #45 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #45 (line in Coconut source)

if TYPE_CHECKING:  #48 (line in Coconut source)
    @_coconut_tco  #48 (line in Coconut source)
    def select(x: T.Any, y: T.Any) -> T.Any:  #48 (line in Coconut source)
        """
    select :: Selective f => f (Either a b) -> f (a -> b) -> f b
    -- calls the function on what's in a Left, and skips it (and its effects,
    --  if possible) for a Right
    """  #48 (line in Coconut source)

        _coconut_case_item_0 = x  #55 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Polymorphic, _coconut.typing.cast(Polymorphic, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #55 (line in Coconut source)
        if _coconut.bool():  #59 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_0, _coconut_case_instance_0)  #59 (line in Coconut source)
            _coconut_case_x_0 = _coconut_case_item_0  #59 (line in Coconut source)
            _coconut_case_y_0 = y  #59 (line in Coconut source)
            if not ((isinstance)(_coconut_case_y_0, Polymorphic)):  #59 (line in Coconut source)
                return select((asTypeOf)(_coconut_case_x_0, _coconut_case_y_0), _coconut_case_y_0)  #59 (line in Coconut source)
        _coconut_case_x_1 = x  #60 (line in Coconut source)
        _coconut_case_y_1 = y  #60 (line in Coconut source)
        if (defines)(_coconut_case_x_1, "__select__"):  #60 (line in Coconut source)
            return method(_coconut_case_x_1, "__select__")((asTypeOf)(_coconut_case_y_1, _coconut_case_x_1))  #60 (line in Coconut source)
        _coconut_case_x_2 = _coconut_case_y_2 = _coconut_sentinel  #61 (line in Coconut source)
        if (defines)(_coconut_case_x_2, "__ap__") and not (  #64 (line in Coconut source)
            (defines)(_coconut_case_x_2, "__bind__") or (defines)(_coconut_case_x_2, "__join__")):  #65 (line in Coconut source)
            return selectA(_coconut_case_x_2, _coconut_case_y_2)  #66 (line in Coconut source)
        _coconut_case_x_3 = _coconut_case_y_3 = _coconut_sentinel  #67 (line in Coconut source)
        return selectM(_coconut_case_x_3, _coconut_case_y_3)  #67 (line in Coconut source)


else:  #48 (line in Coconut source)
    @_coconut_tco  #48 (line in Coconut source)
    @_coconut_match_params('0 x, y', {"x": 'T.Any', "y": 'T.Any', "return": 'T.Any'})  #48 (line in Coconut source)
    def select(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #48 (line in Coconut source)
        """
    select :: Selective f => f (Either a b) -> f (a -> b) -> f b
    -- calls the function on what's in a Left, and skips it (and its effects,
    --  if possible) for a Right
    """  #48 (line in Coconut source)
        while True:  #48 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #48 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #48 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #48 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #48 (line in Coconut source)
            if not _coconut_match_check_0:  #55 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #55 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #55 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #55 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #55 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_0, Polymorphic):  #55 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_0  #55 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_1  #55 (line in Coconut source)
                        if not _coconut_match_kwargs:  #55 (line in Coconut source)
                            _coconut_match_check_0 = True  #55 (line in Coconut source)
                if _coconut_match_check_0:  #55 (line in Coconut source)
                    x = _coconut_match_set_name_x  #55 (line in Coconut source)
                    y = _coconut_match_set_name_y  #55 (line in Coconut source)
                    if not ((isinstance)(y, Polymorphic)):  #59 (line in Coconut source)

                        try:  #59 (line in Coconut source)
                            _coconut_tre_check_0 = select is _coconut_recursive_func_0  #59 (line in Coconut source)
                        except _coconut.NameError:  #59 (line in Coconut source)
                            _coconut_tre_check_0 = False  #59 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_tre_check_0:  #59 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = (  #55 (line in Coconut source)
                                (asTypeOf)(x, y), y,), {}  #59 (line in Coconut source)
                            continue  #55 (line in Coconut source)
                        else:  #59 (line in Coconut source)
                            return _coconut_tail_call_of(select)((asTypeOf)(x, y), y)  #59 (line in Coconut source)

                    else:  #59 (line in Coconut source)
                        _coconut_match_check_0 = False  #55 (line in Coconut source)

            if not _coconut_match_check_0:  #60 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #60 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #60 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #60 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #60 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_2  #60 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_3  #60 (line in Coconut source)
                    if not _coconut_match_kwargs:  #60 (line in Coconut source)
                        _coconut_match_check_0 = True  #60 (line in Coconut source)
                if _coconut_match_check_0:  #60 (line in Coconut source)
                    x = _coconut_match_set_name_x  #60 (line in Coconut source)
                    y = _coconut_match_set_name_y  #60 (line in Coconut source)
                    if (defines)(x, "__select__"):  #60 (line in Coconut source)

                        return _coconut_tail_call_of(method(x, "__select__"))((asTypeOf)(y, x))  #60 (line in Coconut source)
                    else:  #60 (line in Coconut source)
                        _coconut_match_check_0 = False  #60 (line in Coconut source)

            if not _coconut_match_check_0:  #61 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #61 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #61 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #61 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #61 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_4  #61 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_5  #61 (line in Coconut source)
                    if not _coconut_match_kwargs:  #61 (line in Coconut source)
                        _coconut_match_check_0 = True  #61 (line in Coconut source)
                if _coconut_match_check_0:  #61 (line in Coconut source)
                    x = _coconut_match_set_name_x  #61 (line in Coconut source)
                    y = _coconut_match_set_name_y  #61 (line in Coconut source)
                    if (defines)(x, "__ap__") and not (  #64 (line in Coconut source)
                        (defines)(x, "__bind__") or (defines)(x, "__join__")):  #65 (line in Coconut source)

                        return _coconut_tail_call_of(selectA)(x, y)  #66 (line in Coconut source)
                    else:  #64 (line in Coconut source)
                        _coconut_match_check_0 = False  #61 (line in Coconut source)

            if not _coconut_match_check_0:  #67 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #67 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #67 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #67 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #67 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_6  #67 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_7  #67 (line in Coconut source)
                    if not _coconut_match_kwargs:  #67 (line in Coconut source)
                        _coconut_match_check_0 = True  #67 (line in Coconut source)
                if _coconut_match_check_0:  #67 (line in Coconut source)
                    x = _coconut_match_set_name_x  #67 (line in Coconut source)
                    y = _coconut_match_set_name_y  #67 (line in Coconut source)

                    return _coconut_tail_call_of(selectM)(x, y)  #67 (line in Coconut source)



            if _coconut_match_check_0 is False:  #48 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def select', _coconut_match_args, _coconut_match_kwargs)  #48 (line in Coconut source)
            return None  #48 (line in Coconut source)

    _coconut_recursive_func_0 = select  #48 (line in Coconut source)



@_coconut_tco  #70 (line in Coconut source)
def selectA(x: T.Any, y: T.Any) -> T.Any:  #70 (line in Coconut source)
    """
    selectA :: Applicative f => f (Either a b) -> f (a -> b) -> f b
    -- a select for any Applicative, which always has the effects of both
    """  #74 (line in Coconut source)
    @_coconut_tco  #75 (line in Coconut source)
    def _coconut_lambda_0(e: T.Any, f: T.Any):  #75 (line in Coconut source)
        return _coconut_tail_call_of(either)(f, ident, e)  #75 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0, None, lambda: {"T": lambda: T})  #75 (line in Coconut source)



    return _coconut_tail_call_of(liftA2)((_coconut_lambda_0), x, y)  #75 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(selectA)  #70 (line in Coconut source)


@_coconut_tco  #78 (line in Coconut source)
def selectM(x: T.Any, y: T.Any) -> T.Any:  #78 (line in Coconut source)
    """
    selectM :: Monad f => f (Either a b) -> f (a -> b) -> f b
    -- a select for any Monad, which skips y for a Right
    """  #82 (line in Coconut source)
    return _coconut_tail_call_of((bind))(x, _coconut_lambda_partial(either, lambda z: (fmap)(lambda f: f(z), y), pure))  #83 (line in Coconut source)




if not TYPE_CHECKING: _coconut_lazy_annotate_def(selectM)  #78 (line in Coconut source)


@_coconut_tco  #91 (line in Coconut source)
def _coconut_op_U3c_U2a_U3f(x: T.Any, y: T.Any) -> T.Any:  #91 (line in Coconut source)
    """
    (<*?) = select
    """  #94 (line in Coconut source)
    return _coconut_tail_call_of(select)(x, y)  #95 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U2a_U3f)  #91 (line in Coconut source)


@_coconut_tco  #98 (line in Coconut source)
def apS(f: T.Any, x: T.Any) -> T.Any:  #98 (line in Coconut source)
    """
    apS :: Selective f => f (a -> b) -> f a -> f b
    -- <*>, from select
    """  #102 (line in Coconut source)
    return _coconut_tail_call_of(select)((fmap)(Left, f), (fmap)(lambda y: lambda g: g(y), x))  #103 (line in Coconut source)


# Conditions:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(apS)  #98 (line in Coconut source)


@_coconut_tco  #109 (line in Coconut source)
def branch(x: T.Any, left: T.Any, right: T.Any) -> T.Any:  #109 (line in Coconut source)
    """
    branch :: Selective f => f (Either a b) -> f (a -> c) -> f (b -> c) -> f c
    """  #112 (line in Coconut source)
    return _coconut_tail_call_of(select)(  #113 (line in Coconut source)
        select(  #114 (line in Coconut source)
            (fmap)(_coconut_partial(either, Left, _coconut_base_compose(Left, (Right, 0, False))), x), (fmap)(lambda f: _coconut_base_compose(f, (Right, 0, False)), left)),  #115 (line in Coconut source)
        right)  #117 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(branch)  #109 (line in Coconut source)


@_coconut_tco  #121 (line in Coconut source)
def ifS(cond: T.Any, m1: T.Any, m2: T.Any) -> T.Any:  #121 (line in Coconut source)
    """
    ifS :: Selective f => f Bool -> f a -> f a -> f a
    """  #124 (line in Coconut source)
    return _coconut_tail_call_of(branch)(  #125 (line in Coconut source)
        (fmap)(lambda c: Left(()) if c else Right(()), cond),  #126 (line in Coconut source)
        (fmap)(const,  #128 (line in Coconut source)
        m1), (fmap)(const,  #127 (line in Coconut source)
        m2))  #128 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ifS)  #121 (line in Coconut source)


@_coconut_tco  #132 (line in Coconut source)
def whenS(cond: T.Any, m: T.Any) -> T.Any:  #132 (line in Coconut source)
    """
    whenS :: Selective f => f Bool -> f () -> f ()
    """  #135 (line in Coconut source)
    return _coconut_tail_call_of(select)((fmap)(lambda c: Left(()) if c else Right(()), cond), (fmap)(const, m))  #136 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(whenS)  #132 (line in Coconut source)


@_coconut_tco  #139 (line in Coconut source)
def fromMaybeS(default: T.Any, m: T.Any) -> T.Any:  #139 (line in Coconut source)
    """
    fromMaybeS :: Selective f => f a -> f (Maybe a) -> f a
    """  #142 (line in Coconut source)
    return _coconut_tail_call_of(select)((fmap)(_coconut_partial(maybe, Left(()), Right), m), (fmap)(const, default))  #143 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromMaybeS)  #139 (line in Coconut source)


@_coconut_tco  #146 (line in Coconut source)
def _coconut_op_U3c_U7c_U7c_U3e(m1: T.Any, m2: T.Any) -> T.Any:  #146 (line in Coconut source)
    """
    (<||>) :: Selective f => f Bool -> f Bool -> f Bool
    """  #149 (line in Coconut source)
    return _coconut_tail_call_of(ifS)(m1, pure(True), m2)  #150 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U7c_U7c_U3e)  #146 (line in Coconut source)


@_coconut_tco  #153 (line in Coconut source)
def _coconut_op_U3c_U26_U26_U3e(m1: T.Any, m2: T.Any) -> T.Any:  #153 (line in Coconut source)
    """
    (<&&>) :: Selective f => f Bool -> f Bool -> f Bool
    """  #156 (line in Coconut source)
    return _coconut_tail_call_of(ifS)(m1, m2, pure(False))  #157 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U26_U26_U3e)  #153 (line in Coconut source)


@_coconut_tco  #160 (line in Coconut source)
def anyS(pred: _coconut.typing.Callable[[T.Any], T.Any], xs: _coconut.typing.Iterable[T.Any]) -> T.Any:  #160 (line in Coconut source)
    """
    anyS :: Selective f => (a -> f Bool) -> [a] -> f Bool
    """  #163 (line in Coconut source)
    return _coconut_tail_call_of(foldr)(lambda x, acc: (_coconut_op_U3c_U7c_U7c_U3e)(pred(x), acc), pure(False), xs)  #164 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(anyS)  #160 (line in Coconut source)


@_coconut_tco  #167 (line in Coconut source)
def allS(pred: _coconut.typing.Callable[[T.Any], T.Any], xs: _coconut.typing.Iterable[T.Any]) -> T.Any:  #167 (line in Coconut source)
    """
    allS :: Selective f => (a -> f Bool) -> [a] -> f Bool
    """  #170 (line in Coconut source)
    return _coconut_tail_call_of(foldr)(lambda x, acc: (_coconut_op_U3c_U26_U26_U3e)(pred(x), acc), pure(True), xs)  #171 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(allS)  #167 (line in Coconut source)


@_coconut_tco  #174 (line in Coconut source)
def _swap(m: T.Any) -> T.Any:  #174 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(_coconut_partial(either, Right, Left), m)  #174 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_swap)  #174 (line in Coconut source)


@_coconut_tco  #177 (line in Coconut source)
def orElse(m1: T.Any, m2: T.Any) -> T.Any:  #177 (line in Coconut source)
    """
    orElse :: (Selective f, Semigroup e) => f (Either e a) -> f (Either e a) -> f (Either e a)
    -- the first Right, or the errors of both
    """  #181 (line in Coconut source)
    return _coconut_tail_call_of(branch)(  #182 (line in Coconut source)
        m1,  #183 (line in Coconut source)
        (fmap)(lambda e2: lambda e1: either(lambda x: Left((mappend)(e1, x)), Right, e2), m2),  #184 (line in Coconut source)
        pure(Right))  #185 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(orElse)  #177 (line in Coconut source)


@_coconut_tco  #189 (line in Coconut source)
def andAlso(m1: T.Any, m2: T.Any) -> T.Any:  #189 (line in Coconut source)
    """
    andAlso :: (Selective f, Semigroup a) => f (Either e a) -> f (Either e a) -> f (Either e a)
    -- the results of both, or the first Left
    """  #193 (line in Coconut source)
    return _coconut_tail_call_of(_swap)(orElse(_swap(m1), _swap(m2)))  #194 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(andAlso)  #189 (line in Coconut source)


@_coconut_tco  #197 (line in Coconut source)
def foldS(ms: _coconut.typing.Iterable[T.Any]) -> T.Any:  #197 (line in Coconut source)
    """
    foldS :: (Selective f, Foldable t, Monoid a) => t (f (Either e a)) -> f (Either e a)
    -- combines the results, stopping at the first Left
    """  #201 (line in Coconut source)
    return _coconut_tail_call_of(foldr)(andAlso, pure(Right(mempty)), ms)  #202 (line in Coconut source)


# Loops:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldS)  #197 (line in Coconut source)


@_coconut_tco  #208 (line in Coconut source)
def whileS(m: T.Any) -> T.Any:  #208 (line in Coconut source)
    """
    whileS :: Selective f => f Bool -> f ()
    -- runs m until it gives False (here, f has to be a Monad: an infinite
    --  tree of effects would need laziness)
    """  #213 (line in Coconut source)
    return _coconut_tail_call_of(loopM)(lambda _: (fmap)(lambda again: Left(()) if again else Right(()), m), ())  #214 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(whileS)  #208 (line in Coconut source)


@_coconut_tco  #217 (line in Coconut source)
def untilRight(m: T.Any) -> T.Any:  #217 (line in Coconut source)
    """
    untilRight :: (Monoid a, Selective f) => f (Either a b) -> f (a, b)
    -- runs m until it gives a Right, combining the Lefts (f has to be a Monad)
    """  #221 (line in Coconut source)
    return _coconut_tail_call_of(loopM)(  #222 (line in Coconut source)
        lambda acc: (fmap)(_coconut_lambda_partial(either, lambda x: Left((mappend)(acc, x)), lambda y: Right((acc, y))), m),  #223 (line in Coconut source)
        mempty)  #224 (line in Coconut source)


# Choosing by value:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(untilRight)  #217 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #231 (line in Coconut source)

def casesEnum(tp: TypeForm[_coconut_typevar_A_0]) -> T.List[_coconut_typevar_A_0]:  #231 (line in Coconut source)
    """
    casesEnum :: (Bounded a, Enum a) => Cases a
    -- all the values of a type, which Haskell infers
    """  #235 (line in Coconut source)
    return list(enumFromTo(minBound(tp), maxBound(tp)))  #236 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(casesEnum)  #231 (line in Coconut source)


def matchS(cases: _coconut.typing.Iterable[T.Any], m: T.Any, func: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #239 (line in Coconut source)
    """
    matchS :: (Eq a, Selective f) => Cases a -> f a -> (a -> f b) -> f (Either a b)
    -- func on the result of m, if it's one of the cases, which makes it
    --  possible to know the effects of func; Left of it if it isn't
    """  #244 (line in Coconut source)
    @_coconut_tco  #245 (line in Coconut source)
    def _coconut_where_try_case_0(tried, val):  #245 (line in Coconut source)
        return _coconut_tail_call_of(select)(  #246 (line in Coconut source)
            (fmap)(lambda e: Left(()) if e == Left(val) else Right(e), tried),  #247 (line in Coconut source)
            (fmap)(_coconut_base_compose(Right, (const, 0, False)), func(val)))  #248 (line in Coconut source)



    return reduce(_coconut_where_try_case_0, cases, (fmap)(Left, m))  #245 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(matchS)  #239 (line in Coconut source)


@_coconut_tco  #252 (line in Coconut source)
def matchM(cases: _coconut.typing.Iterable[T.Any], m: T.Any, func: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #252 (line in Coconut source)
    """
    matchM :: Monad m => Cases a -> m a -> (a -> m b) -> m (Either a b)
    """  #255 (line in Coconut source)
    return _coconut_tail_call_of((bind))(m, (lambda x: (fmap)(Right, func(x)) if x in cases else pure(Left(x))))  #256 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(matchM)  #252 (line in Coconut source)


@_coconut_tco  #259 (line in Coconut source)
def bindS(tp: T.Any, m: T.Any, func: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #259 (line in Coconut source)
    """
    bindS :: (Bounded a, Enum a, Eq a, Selective f) => f a -> (a -> f b) -> f b
    -- bind for a type with finitely many values, given first
    """  #263 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(((lambda _coconut_obj: _coconut_obj.x) if TYPE_CHECKING else _coconut.operator.attrgetter("x")), matchS(casesEnum(tp), m, func))  #264 (line in Coconut source)


# Static analysis:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bindS)  #259 (line in Coconut source)


_coconut_typevar_M_0 = _coconut.typing.TypeVar("_coconut_typevar_M_0", infer_variance=True)  #270 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #281 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #285 (line in Coconut source)
if TYPE_CHECKING:  #270 (line in Coconut source)
    class _coconut_data_fields_Over(_coconut.typing.Tuple['_coconut_typevar_M_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_M_0]):  #270 (line in Coconut source)
        __match_args__ = ('getOver',)  #270 (line in Coconut source)
        def __new__(cls, getOver: '_coconut_typevar_M_0'):  #270 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #270 (line in Coconut source)
        @_coconut.property  #270 (line in Coconut source)
        def getOver(self) -> '_coconut_typevar_M_0':  #270 (line in Coconut source)
            raise _coconut.NotImplementedError()  #270 (line in Coconut source)
else:  #270 (line in Coconut source)
    class _coconut_data_fields_Over(_coconut.NamedTuple("Over", [("getOver", '_coconut_typevar_M_0')]), _coconut.typing.Generic[_coconut_typevar_M_0]):  #270 (line in Coconut source)
        __slots__ = ()  #270 (line in Coconut source)
class Over(_coconut_data_fields_Over[_coconut_typevar_M_0], Wrapper, _coconut.typing.Generic[_coconut_typevar_M_0]):  #270 (line in Coconut source)
    """
    newtype Over m a = Over {getOver :: m}
    -- only the effects (a Monoid) of a computation: all that it could have
    """  #274 (line in Coconut source)

    __slots__ = ()  #270 (line in Coconut source)
    _coconut_is_data = True  #270 (line in Coconut source)
    __match_args__ = ('getOver',)  #270 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #270 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #270 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #270 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #270 (line in Coconut source)
    def __eq__(self, other):  #270 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #270 (line in Coconut source)
    def __hash__(self):  #270 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #270 (line in Coconut source)
    if not TYPE_CHECKING:  #270 (line in Coconut source)
        getOver: _coconut_typevar_M_0  #270 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #270 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #270 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #270 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #270 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #270 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #270 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getOver,) = _coconut.data_field_getters(1)  #270 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #270 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #270 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #270 (line in Coconut source)
        __iter_getitem__ = None  #270 (line in Coconut source)

    def __fmap__(self, func: _coconut.typing.Callable[[T.Any], T.Any]) -> Over[_coconut_typevar_M_0]:  #276 (line in Coconut source)
        return self  #276 (line in Coconut source)


    @classmethod  #278 (line in Coconut source)
    def __pure__(cls, x: T.Any) -> Over[T.Any]:  #279 (line in Coconut source)
        return Over(mempty)  #279 (line in Coconut source)


    def __ap__(  #281 (line in Coconut source)
        self, other:  #282 (line in Coconut source)
        Over[_coconut_typevar_B_0]) -> Over[_coconut.Union[_coconut_typevar_M_0, _coconut_typevar_B_0]]:  #281 (line in Coconut source)
        return Over(  #281 (line in Coconut source)
            (mappend)(self.getOver, other.getOver))  #282 (line in Coconut source)


    def __select__(  #285 (line in Coconut source)
        self, other:  #286 (line in Coconut source)
        Over[_coconut_typevar_B_1]) -> Over[_coconut.Union[_coconut_typevar_M_0, _coconut_typevar_B_1]]:  #285 (line in Coconut source)
        return Over(  #285 (line in Coconut source)
            (mappend)(self.getOver, other.getOver))  #286 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getOver',))  #285 (line in Coconut source)

_coconut_typevar_M_1 = _coconut.typing.TypeVar("_coconut_typevar_M_1", infer_variance=True)  #290 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #301 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #305 (line in Coconut source)
if TYPE_CHECKING:  #290 (line in Coconut source)
    class _coconut_data_fields_Under(_coconut.typing.Tuple['_coconut_typevar_M_1'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_M_1]):  #290 (line in Coconut source)
        __match_args__ = ('getUnder',)  #290 (line in Coconut source)
        def __new__(cls, getUnder: '_coconut_typevar_M_1'):  #290 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #290 (line in Coconut source)
        @_coconut.property  #290 (line in Coconut source)
        def getUnder(self) -> '_coconut_typevar_M_1':  #290 (line in Coconut source)
            raise _coconut.NotImplementedError()  #290 (line in Coconut source)
else:  #290 (line in Coconut source)
    class _coconut_data_fields_Under(_coconut.NamedTuple("Under", [("getUnder", '_coconut_typevar_M_1')]), _coconut.typing.Generic[_coconut_typevar_M_1]):  #290 (line in Coconut source)
        __slots__ = ()  #290 (line in Coconut source)
class Under(_coconut_data_fields_Under[_coconut_typevar_M_1], Wrapper, _coconut.typing.Generic[_coconut_typevar_M_1]):  #290 (line in Coconut source)
    """
    newtype Under m a = Under {getUnder :: m}
    -- only the effects (a Monoid) that a computation is sure to have
    """  #294 (line in Coconut source)

    __slots__ = ()  #290 (line in Coconut source)
    _coconut_is_data = True  #290 (line in Coconut source)
    __match_args__ = ('getUnder',)  #290 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #290 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #290 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #290 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #290 (line in Coconut source)
    def __eq__(self, other):  #290 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #290 (line in Coconut source)
    def __hash__(self):  #290 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #290 (line in Coconut source)
    if not TYPE_CHECKING:  #290 (line in Coconut source)
        getUnder: _coconut_typevar_M_1  #290 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #290 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #290 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #290 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #290 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #290 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #290 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getUnder,) = _coconut.data_field_getters(1)  #290 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #290 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #290 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #290 (line in Coconut source)
        __iter_getitem__ = None  #290 (line in Coconut source)

    def __fmap__(self, func: _coconut.typing.Callable[[T.Any], T.Any]) -> Under[_coconut_typevar_M_1]:  #296 (line in Coconut source)
        return self  #296 (line in Coconut source)


    @classmethod  #298 (line in Coconut source)
    def __pure__(cls, x: T.Any) -> Under[T.Any]:  #299 (line in Coconut source)
        return Under(mempty)  #299 (line in Coconut source)


    def __ap__(  #301 (line in Coconut source)
        self, other:  #302 (line in Coconut source)
        Under[_coconut_typevar_B_2]) -> Under[_coconut.Union[_coconut_typevar_M_1, _coconut_typevar_B_2]]:  #301 (line in Coconut source)
        return Under(  #301 (line in Coconut source)
            (mappend)(self.getUnder, other.getUnder))  #302 (line in Coconut source)


    def __select__(self, other: Under[_coconut_typevar_B_3]) -> Under[_coconut.Union[_coconut_typevar_M_1, _coconut_typevar_B_3]]:  #305 (line in Coconut source)
        return self  #305 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getUnder',))  #305 (line in Coconut source)

getOver = ((lambda _coconut_obj: _coconut_obj.getOver) if TYPE_CHECKING else _coconut.operator.attrgetter("getOver"))  #308 (line in Coconut source)
getUnder = ((lambda _coconut_obj: _coconut_obj.getUnder) if TYPE_CHECKING else _coconut.operator.attrgetter("getUnder"))  #309 (line in Coconut source)


__all__ = [  #312 (line in Coconut source)
    "Selective",  #313 (line in Coconut source)
    "select",  #314 (line in Coconut source)
    "selectA",  #315 (line in Coconut source)
    "selectM",  #316 (line in Coconut source)
    "apS",  #317 (line in Coconut source)
    "branch",  #318 (line in Coconut source)
    "ifS",  #319 (line in Coconut source)
    "whenS",  #320 (line in Coconut source)
    "fromMaybeS",  #321 (line in Coconut source)
    "anyS",  #322 (line in Coconut source)
    "allS",  #323 (line in Coconut source)
    "orElse",  #324 (line in Coconut source)
    "andAlso",  #325 (line in Coconut source)
    "foldS",  #326 (line in Coconut source)
    "whileS",  #327 (line in Coconut source)
    "untilRight",  #328 (line in Coconut source)
    "casesEnum",  #329 (line in Coconut source)
    "matchS",  #330 (line in Coconut source)
    "matchM",  #331 (line in Coconut source)
    "bindS",  #332 (line in Coconut source)
    "Over",  #333 (line in Coconut source)
    "Under",  #334 (line in Coconut source)
    "getOver",  #335 (line in Coconut source)
    "getUnder", "_coconut_op_U3c_U2a_U3f", "_coconut_op_U3c_U7c_U7c_U3e", "_coconut_op_U3c_U26_U26_U3e"]  #336 (line in Coconut source)
