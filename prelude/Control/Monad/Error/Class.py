#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xf0a4899f

# Compiled with Coconut version 3.4.0-post_dev137
# This file was compiled from ../../../../prelude-source/Control/Monad/Error/Class.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Monad.Error.Class: the MonadError class (as in Haskell's mtl), whose
throwError and catchError work in any monad that can fail with an error:

    Either e          throwError(e) == Left(e)
    Maybe             throwError(()) == Nothing
    IO                throwError(exc) raises exc (a string raises userError)
    Expected          throwError(exc) == Expected(error=exc)
    ExceptT e m       throwError(e) == throwE(e)
    the other transformers over a MonadError: lifted to the inner monad

Instances: a static __throwError__(err) method and a __catchError__(self,
handler) method; transformers without __throwError__ lift it with __lift__.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev137', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-3])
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

from prelude.base.instances import defines  #18 (line in Coconut source)
from prelude.base.instances import method  #18 (line in Coconut source)
from prelude.base.types import Either  #19 (line in Coconut source)
from prelude.base.types import Left  #19 (line in Coconut source)
from prelude.base.types import Right  #19 (line in Coconut source)
from prelude.base.types import Just  #19 (line in Coconut source)
from prelude.base.types import Nothing  #19 (line in Coconut source)
from prelude.base.types import nothing  #19 (line in Coconut source)
from prelude.base.types import either  #19 (line in Coconut source)
from prelude.base.classes import Generalizable  #20 (line in Coconut source)
from prelude.base.classes import fmap  #20 (line in Coconut source)
from prelude.base.classes import pure  #20 (line in Coconut source)
from prelude.base.classes import bind  #20 (line in Coconut source)
from prelude.base.classes import asTypeOf  #20 (line in Coconut source)
from prelude.base.classes import Polymorphic  #20 (line in Coconut source)
from prelude.base.classes import Pure  #20 (line in Coconut source)
from prelude.base.classes import Deferred  #20 (line in Coconut source)
from prelude.base.classes import is_expected  #20 (line in Coconut source)
from prelude.base.io import IO  #31 (line in Coconut source)
from prelude.base.io import unIO  #31 (line in Coconut source)
from prelude.base.io import ioError  #31 (line in Coconut source)
from prelude.base.io import userError  #31 (line in Coconut source)
from prelude.Control.Monad.Trans.Control import _lift_catch  #32 (line in Coconut source)


class MonadError(T.Protocol):  #35 (line in Coconut source)
    """
    class Monad m => MonadError e m | m -> e where
        throwError :: e -> m a
        catchError :: m a -> (e -> m a) -> m a
    """  #40 (line in Coconut source)
    @staticmethod  #41 (line in Coconut source)
    def __throwError__(err: T.Any, /) -> T.Any:  #42 (line in Coconut source)
        ...  #42 (line in Coconut source)


    def __catchError__(self, handler: T.Any, /) -> T.Any:  #44 (line in Coconut source)
        ...  #44 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #44 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #44 (line in Coconut source)

if TYPE_CHECKING:  #47 (line in Coconut source)
    @_coconut_tco  #47 (line in Coconut source)
    def _throw_as(err: T.Any, example: T.Any) -> T.Any:  #47 (line in Coconut source)
        """throwError(err) at the type of example."""  #47 (line in Coconut source)

        _coconut_case_err_0 = err  #50 (line in Coconut source)
        _coconut_case_example_0 = example  #50 (line in Coconut source)
        if (defines)(_coconut_case_example_0, "__throwError__"):  #53 (line in Coconut source)
            return method(_coconut_case_example_0, "__throwError__")(_coconut_case_err_0)  #54 (line in Coconut source)
        _coconut_case_item_0 = example  #55 (line in Coconut source)
        if _coconut.bool():  #55 (line in Coconut source)
            return Left(err)  #55 (line in Coconut source)
        _coconut_case_item_1 = example  #56 (line in Coconut source)
        if _coconut.bool():  #56 (line in Coconut source)
            return nothing  #56 (line in Coconut source)
        _coconut_case_item_2 = err  #57 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(BaseException, _coconut.typing.cast(BaseException, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #57 (line in Coconut source)
        _coconut_case_item_3 = example  #57 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(IO, _coconut.typing.cast(IO, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #57 (line in Coconut source)
        if _coconut.bool():  #57 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_2, _coconut_case_instance_0)  #57 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_3, _coconut_case_instance_1)  #57 (line in Coconut source)
            _coconut_case_err_1 = _coconut_case_item_2  #57 (line in Coconut source)
            return ioError(_coconut_case_err_1)  #57 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(IO, _coconut.typing.cast(IO, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #58 (line in Coconut source)
        if _coconut.is_instance(example, _coconut_case_instance_2):  #58 (line in Coconut source)
            _coconut_case_err_2 = _coconut_sentinel  #58 (line in Coconut source)
            return ioError(userError(str(_coconut_case_err_2)))  #58 (line in Coconut source)
        _coconut_case_item_4 = example  #59 (line in Coconut source)
        if _coconut.bool():  #59 (line in Coconut source)
            _coconut_case_err_3 = _coconut_case_example_1 = _coconut_sentinel  #59 (line in Coconut source)
            return type(_coconut_case_example_1)(error=_coconut_case_err_3)  #59 (line in Coconut source)
        _coconut_case_err_4 = _coconut_case_example_2 = _coconut_sentinel  #60 (line in Coconut source)
        if (defines)(_coconut_case_example_2, "__lift__"):  #60 (line in Coconut source)
            return method(_coconut_case_example_2, "__lift__")(  #60 (line in Coconut source)
                ThrowError(_coconut_case_err_4))  #61 (line in Coconut source)
        _coconut_case_example_3 = _coconut_sentinel  #63 (line in Coconut source)
        raise TypeError(f"no MonadError instance for {type(_coconut_case_example_3).__name__}")  #64 (line in Coconut source)


else:  #47 (line in Coconut source)
    @_coconut_tco  #47 (line in Coconut source)
    @_coconut_match_params('0 err, example', {"err": 'T.Any', "example": 'T.Any', "return": 'T.Any'})  #47 (line in Coconut source)
    def _throw_as(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #47 (line in Coconut source)
        """throwError(err) at the type of example."""  #47 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #47 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #47 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #47 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #47 (line in Coconut source)
        if not _coconut_match_check_0:  #50 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #50 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("err" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #50 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("err")  #50 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #50 (line in Coconut source)
                _coconut_match_set_name_err = _coconut_match_temp_0  #50 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_1  #50 (line in Coconut source)
                if not _coconut_match_kwargs:  #50 (line in Coconut source)
                    _coconut_match_check_0 = True  #50 (line in Coconut source)
            if _coconut_match_check_0:  #50 (line in Coconut source)
                err = _coconut_match_set_name_err  #50 (line in Coconut source)
                example = _coconut_match_set_name_example  #50 (line in Coconut source)
                if (defines)(example, "__throwError__"):  #53 (line in Coconut source)

                    return _coconut_tail_call_of(method(example, "__throwError__"))(err)  #54 (line in Coconut source)
                else:  #53 (line in Coconut source)
                    _coconut_match_check_0 = False  #50 (line in Coconut source)

        if not _coconut_match_check_0:  #55 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #55 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("err" not in _coconut_match_kwargs):  #55 (line in Coconut source)
                _coconut_match_set_name_err = _coconut_match_args[0]  #55 (line in Coconut source)
                if (isinstance)(_coconut_match_args[1], (Left, Right)):  #55 (line in Coconut source)
                    if not _coconut_match_kwargs:  #55 (line in Coconut source)
                        _coconut_match_check_0 = True  #55 (line in Coconut source)
            if _coconut_match_check_0:  #55 (line in Coconut source)
                err = _coconut_match_set_name_err  #55 (line in Coconut source)

                return _coconut_tail_call_of(Left)(err)  #55 (line in Coconut source)

        if not _coconut_match_check_0:  #56 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #56 (line in Coconut source)
            if _coconut_match_args_len == 2:  #56 (line in Coconut source)
                if (isinstance)(_coconut_match_args[1], (Just, Nothing)):  #56 (line in Coconut source)
                    if not _coconut_match_kwargs:  #56 (line in Coconut source)
                        _coconut_match_check_0 = True  #56 (line in Coconut source)
            if _coconut_match_check_0:  #56 (line in Coconut source)

                return nothing  #56 (line in Coconut source)

        if not _coconut_match_check_0:  #57 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #57 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("err" not in _coconut_match_kwargs):  #57 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_args[0], BaseException):  #57 (line in Coconut source)
                    _coconut_match_set_name_err = _coconut_match_args[0]  #57 (line in Coconut source)
                    if (isinstance)(_coconut_match_args[1], IO):  #57 (line in Coconut source)
                        if not _coconut_match_kwargs:  #57 (line in Coconut source)
                            _coconut_match_check_0 = True  #57 (line in Coconut source)
            if _coconut_match_check_0:  #57 (line in Coconut source)
                err = _coconut_match_set_name_err  #57 (line in Coconut source)

                return _coconut_tail_call_of(ioError)(err)  #57 (line in Coconut source)

        if not _coconut_match_check_0:  #58 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #58 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("err" not in _coconut_match_kwargs):  #58 (line in Coconut source)
                _coconut_match_set_name_err = _coconut_match_args[0]  #58 (line in Coconut source)
                if (isinstance)(_coconut_match_args[1], IO):  #58 (line in Coconut source)
                    if not _coconut_match_kwargs:  #58 (line in Coconut source)
                        _coconut_match_check_0 = True  #58 (line in Coconut source)
            if _coconut_match_check_0:  #58 (line in Coconut source)
                err = _coconut_match_set_name_err  #58 (line in Coconut source)

                return _coconut_tail_call_of(ioError)(userError(str(err)))  #58 (line in Coconut source)

        if not _coconut_match_check_0:  #59 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #59 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("err" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #59 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("err")  #59 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #59 (line in Coconut source)
                _coconut_match_set_name_err = _coconut_match_temp_2  #59 (line in Coconut source)
                if (is_expected)(_coconut_match_temp_3):  #59 (line in Coconut source)
                    _coconut_match_set_name_example = _coconut_match_temp_3  #59 (line in Coconut source)
                    if not _coconut_match_kwargs:  #59 (line in Coconut source)
                        _coconut_match_check_0 = True  #59 (line in Coconut source)
            if _coconut_match_check_0:  #59 (line in Coconut source)
                err = _coconut_match_set_name_err  #59 (line in Coconut source)
                example = _coconut_match_set_name_example  #59 (line in Coconut source)

                return _coconut_tail_call_of(type(example))(error=err)  #59 (line in Coconut source)

        if not _coconut_match_check_0:  #60 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #60 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("err" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #60 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("err")  #60 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #60 (line in Coconut source)
                _coconut_match_set_name_err = _coconut_match_temp_4  #60 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_5  #60 (line in Coconut source)
                if not _coconut_match_kwargs:  #60 (line in Coconut source)
                    _coconut_match_check_0 = True  #60 (line in Coconut source)
            if _coconut_match_check_0:  #60 (line in Coconut source)
                err = _coconut_match_set_name_err  #60 (line in Coconut source)
                example = _coconut_match_set_name_example  #60 (line in Coconut source)
                if (defines)(example, "__lift__"):  #60 (line in Coconut source)

                    return _coconut_tail_call_of(method(example, "__lift__"))(  #60 (line in Coconut source)
                        ThrowError(err))  #61 (line in Coconut source)
                else:  #60 (line in Coconut source)
                    _coconut_match_check_0 = False  #60 (line in Coconut source)

        if not _coconut_match_check_0:  #63 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #63 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #63 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #63 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_6  #63 (line in Coconut source)
                if not _coconut_match_kwargs:  #63 (line in Coconut source)
                    _coconut_match_check_0 = True  #63 (line in Coconut source)
            if _coconut_match_check_0:  #63 (line in Coconut source)
                example = _coconut_match_set_name_example  #63 (line in Coconut source)

                raise TypeError(f"no MonadError instance for {type(example).__name__}")  #64 (line in Coconut source)



        if _coconut_match_check_0 is False:  #47 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _throw_as', _coconut_match_args, _coconut_match_kwargs)  #47 (line in Coconut source)




class ThrowError(_coconut.collections.namedtuple("ThrowError", ('err',)), Polymorphic):  #67 (line in Coconut source)
    """
    throwError(err) before it knows what MonadError it's in; resolved
    using the __throwError__ method (see asTypeOf)
    """  #71 (line in Coconut source)

    __slots__ = ()  #67 (line in Coconut source)
    _coconut_is_data = True  #67 (line in Coconut source)
    __match_args__ = ('err',)  #67 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #67 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #67 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #67 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #67 (line in Coconut source)
    def __eq__(self, other):  #67 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #67 (line in Coconut source)
    def __hash__(self):  #67 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #67 (line in Coconut source)
    if not TYPE_CHECKING:  #67 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #67 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #67 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #67 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #67 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (err,) = _coconut.data_field_getters(1)  #67 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #67 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #67 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #67 (line in Coconut source)
        __iter_getitem__ = None  #67 (line in Coconut source)

    @_coconut_tco  #73 (line in Coconut source)
    def resolve_as(self, example: T.Any) -> T.Any:  #73 (line in Coconut source)
        return _coconut_tail_call_of(_throw_as)(self.err, example)  #73 (line in Coconut source)


    def __fmap__(self, func: T.Any) -> T.Any:  #75 (line in Coconut source)
        return self  #75 (line in Coconut source)


    def __bind__(self, func: T.Any) -> T.Any:  #77 (line in Coconut source)
        return self  #77 (line in Coconut source)


    def __repr__(self) -> str:  #79 (line in Coconut source)
        return "throwError(" + repr(self.err) + ")"  #79 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('err',))  #79 (line in Coconut source)

def throwError(err: T.Any) -> T.Any:  #82 (line in Coconut source)
    """
    throwError :: MonadError e m => e -> m a
    """  #85 (line in Coconut source)
    return ThrowError(err)  #86 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(throwError)  #82 (line in Coconut source)


@_coconut_tco  #89 (line in Coconut source)
def _catch_io(m: IO, handler: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #89 (line in Coconut source)
    return _coconut_tail_call_of(safe_call(unIO, m).handle(Exception, lambda e: unIO((asTypeOf)(handler(e), m))).unwrap)()  #90 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_catch_io)  #89 (line in Coconut source)


if TYPE_CHECKING:  #93 (line in Coconut source)
    @_coconut_tco  #93 (line in Coconut source)
    def catchError(m: T.Any, handler: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #93 (line in Coconut source)
        """
    catchError :: MonadError e m => m a -> (e -> m a) -> m a
    -- runs handler on the error if m fails with one (catchError is
    --  overridden by the __catchError__ method)
    """  #93 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #114 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #115 (line in Coconut source)
        if _coconut.isinstance(m, ThrowError):  #100 (line in Coconut source)
            _coconut_case_err_5 = m.err  #100 (line in Coconut source)
            return handler(_coconut_case_err_5)  #100 (line in Coconut source)
        _coconut_case_instance_3 = _coconut.instance_of(Pure, _coconut.typing.cast(Pure, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #101 (line in Coconut source)
        if _coconut.is_instance(m, _coconut_case_instance_3):  #101 (line in Coconut source)
            _coconut_case_m_0 = m  #101 (line in Coconut source)
            return _coconut_case_m_0  #101 (line in Coconut source)
        _coconut_case_instance_4 = _coconut.instance_of(Polymorphic, _coconut.typing.cast(Polymorphic, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #102 (line in Coconut source)
        if _coconut.is_instance(m, _coconut_case_instance_4):  #102 (line in Coconut source)
            _coconut_case_m_1 = m  #102 (line in Coconut source)
            return Deferred(_coconut_case_m_1, _coconut_complex_partial(catchError, {1: handler}, 2, ()))  #102 (line in Coconut source)
        _coconut_case_m_2 = m  #103 (line in Coconut source)
        if (defines)(_coconut_case_m_2, "__catchError__"):  #106 (line in Coconut source)
            return method(_coconut_case_m_2, "__catchError__")(handler)  #107 (line in Coconut source)
        _coconut_case_m_3 = _coconut_sentinel  #108 (line in Coconut source)
        if (defines)(_coconut_case_m_3, "__controlT__"):  #111 (line in Coconut source)
            return _lift_catch(_coconut_case_m_3, catchError, _coconut_case_m_3, handler)  #112 (line in Coconut source)
        _coconut_case_instance_5 = _coconut.instance_of(Generalizable, _coconut.typing.cast(Generalizable, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #113 (line in Coconut source)
        if _coconut.is_instance(m, _coconut_case_instance_5):  #113 (line in Coconut source)
            _coconut_case_m_4 = _coconut_sentinel  #113 (line in Coconut source)
            return catchError(_coconut_case_m_4.generalize(), handler)  #113 (line in Coconut source)
        if _coconut.isinstance(m, Left):  #114 (line in Coconut source)
            _coconut_case_err_6 = _coconut_sentinel  #114 (line in Coconut source)
            return handler(_coconut_case_err_6)  #114 (line in Coconut source)
        _coconut_case_instance_6 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #115 (line in Coconut source)
        if _coconut.is_instance(m, _coconut_case_instance_6):  #115 (line in Coconut source)
            return handler(())  #115 (line in Coconut source)
        _coconut_case_item_5 = m  #116 (line in Coconut source)
        if _coconut.bool():  #116 (line in Coconut source)
            _coconut_case_m_5 = _coconut_sentinel  #116 (line in Coconut source)
            return _coconut_case_m_5  #116 (line in Coconut source)
        _coconut_case_instance_7 = _coconut.instance_of(IO, _coconut.typing.cast(IO, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #117 (line in Coconut source)
        if _coconut.is_instance(m, _coconut_case_instance_7):  #117 (line in Coconut source)
            _coconut_case_m_6 = _coconut_sentinel  #117 (line in Coconut source)
            return IO(lambda: _catch_io(_coconut_case_m_6, handler))  #117 (line in Coconut source)
        _coconut_case_item_6 = m  #118 (line in Coconut source)
        if _coconut.bool():  #118 (line in Coconut source)
            _coconut_case_m_7 = _coconut_sentinel  #118 (line in Coconut source)
            return _coconut_case_m_7 if _coconut_case_m_7 else handler(_coconut_case_m_7.error)  #118 (line in Coconut source)
        _coconut_case_m_8 = _coconut_sentinel  #119 (line in Coconut source)
        raise TypeError(f"no MonadError instance for {type(_coconut_case_m_8).__name__}")  #120 (line in Coconut source)


else:  #93 (line in Coconut source)
    @_coconut_tco  #93 (line in Coconut source)
    @_coconut_match_params('0 m, handler', {"m": 'T.Any', "handler": '_coconut.typing.Callable[[T.Any], T.Any]', "return": 'T.Any'})  #93 (line in Coconut source)
    def catchError(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #93 (line in Coconut source)
        """
    catchError :: MonadError e m => m a -> (e -> m a) -> m a
    -- runs handler on the error if m fails with one (catchError is
    --  overridden by the __catchError__ method)
    """  #93 (line in Coconut source)
        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #93 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #93 (line in Coconut source)
        while True:  #93 (line in Coconut source)

            _coconut_match_check_1 = False  # type: _coconut.bool  #93 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #93 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #93 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #93 (line in Coconut source)
            if not _coconut_match_check_1:  #100 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #100 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("handler" in _coconut_match_kwargs)):  #100 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[0]  #100 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("handler")  #100 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_7, ThrowError):  #100 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_data_fields(_coconut_match_temp_7, ThrowError, 'ThrowError', 1)  #100 (line in Coconut source)
                        _coconut_match_set_name_handler = _coconut_match_temp_8  #100 (line in Coconut source)
                        if _coconut_match_temp_9 is not None:  #100 (line in Coconut source)
                            _coconut_match_set_name_err = _coconut_match_temp_9[0]  #100 (line in Coconut source)
                            if not _coconut_match_kwargs:  #100 (line in Coconut source)
                                _coconut_match_check_1 = True  #100 (line in Coconut source)
                if _coconut_match_check_1:  #100 (line in Coconut source)
                    err = _coconut_match_set_name_err  #100 (line in Coconut source)
                    handler = _coconut_match_set_name_handler  #100 (line in Coconut source)

                    return _coconut_tail_call_of(handler)(err)  #100 (line in Coconut source)

            if not _coconut_match_check_1:  #101 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #101 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("m" not in _coconut_match_kwargs):  #101 (line in Coconut source)
                    if (isinstance)(_coconut_match_args[0], Pure):  #101 (line in Coconut source)
                        _coconut_match_set_name_m = _coconut_match_args[0]  #101 (line in Coconut source)
                        if not _coconut_match_kwargs:  #101 (line in Coconut source)
                            _coconut_match_check_1 = True  #101 (line in Coconut source)
                if _coconut_match_check_1:  #101 (line in Coconut source)
                    m = _coconut_match_set_name_m  #101 (line in Coconut source)

                    return m  #101 (line in Coconut source)

            if not _coconut_match_check_1:  #102 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #102 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("handler" in _coconut_match_kwargs)):  #102 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #102 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("handler")  #102 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_10, Polymorphic):  #102 (line in Coconut source)
                        _coconut_match_set_name_m = _coconut_match_temp_10  #102 (line in Coconut source)
                        _coconut_match_set_name_handler = _coconut_match_temp_11  #102 (line in Coconut source)
                        if not _coconut_match_kwargs:  #102 (line in Coconut source)
                            _coconut_match_check_1 = True  #102 (line in Coconut source)
                if _coconut_match_check_1:  #102 (line in Coconut source)
                    m = _coconut_match_set_name_m  #102 (line in Coconut source)
                    handler = _coconut_match_set_name_handler  #102 (line in Coconut source)

                    return _coconut_tail_call_of(Deferred)(m, _coconut_complex_partial(catchError, {1: handler}, 2, ()))  #102 (line in Coconut source)

            if not _coconut_match_check_1:  #103 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #103 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("handler" in _coconut_match_kwargs)):  #103 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #103 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("handler")  #103 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_12  #103 (line in Coconut source)
                    _coconut_match_set_name_handler = _coconut_match_temp_13  #103 (line in Coconut source)
                    if not _coconut_match_kwargs:  #103 (line in Coconut source)
                        _coconut_match_check_1 = True  #103 (line in Coconut source)
                if _coconut_match_check_1:  #103 (line in Coconut source)
                    m = _coconut_match_set_name_m  #103 (line in Coconut source)
                    handler = _coconut_match_set_name_handler  #103 (line in Coconut source)
                    if (defines)(m, "__catchError__"):  #106 (line in Coconut source)

                        return _coconut_tail_call_of(method(m, "__catchError__"))(handler)  #107 (line in Coconut source)
                    else:  #106 (line in Coconut source)
                        _coconut_match_check_1 = False  #103 (line in Coconut source)

            if not _coconut_match_check_1:  #108 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #108 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("handler" in _coconut_match_kwargs)):  #108 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #108 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("handler")  #108 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_14  #108 (line in Coconut source)
                    _coconut_match_set_name_handler = _coconut_match_temp_15  #108 (line in Coconut source)
                    if not _coconut_match_kwargs:  #108 (line in Coconut source)
                        _coconut_match_check_1 = True  #108 (line in Coconut source)
                if _coconut_match_check_1:  #108 (line in Coconut source)
                    m = _coconut_match_set_name_m  #108 (line in Coconut source)
                    handler = _coconut_match_set_name_handler  #108 (line in Coconut source)
                    if (defines)(m, "__controlT__"):  #111 (line in Coconut source)

                        return _coconut_tail_call_of(_lift_catch)(m, catchError, m, handler)  #112 (line in Coconut source)
                    else:  #111 (line in Coconut source)
                        _coconut_match_check_1 = False  #108 (line in Coconut source)

            if not _coconut_match_check_1:  #113 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #113 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("handler" in _coconut_match_kwargs)):  #113 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #113 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("handler")  #113 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_16, Generalizable):  #113 (line in Coconut source)
                        _coconut_match_set_name_m = _coconut_match_temp_16  #113 (line in Coconut source)
                        _coconut_match_set_name_handler = _coconut_match_temp_17  #113 (line in Coconut source)
                        if not _coconut_match_kwargs:  #113 (line in Coconut source)
                            _coconut_match_check_1 = True  #113 (line in Coconut source)
                if _coconut_match_check_1:  #113 (line in Coconut source)
                    m = _coconut_match_set_name_m  #113 (line in Coconut source)
                    handler = _coconut_match_set_name_handler  #113 (line in Coconut source)

                    try:  #113 (line in Coconut source)
                        _coconut_tre_check_0 = catchError is _coconut_recursive_func_0  #113 (line in Coconut source)
                    except _coconut.NameError:  #113 (line in Coconut source)
                        _coconut_tre_check_0 = False  #113 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #113 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(m.generalize(), handler)  #113 (line in Coconut source)
                        continue  #113 (line in Coconut source)
                    else:  #113 (line in Coconut source)
                        return _coconut_tail_call_of(catchError)(m.generalize(), handler)  #113 (line in Coconut source)


            if not _coconut_match_check_1:  #114 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #114 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("handler" in _coconut_match_kwargs)):  #114 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_args[0]  #114 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("handler")  #114 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_18, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #114 (line in Coconut source)
                        _coconut_match_temp_20 = _coconut_match_fields(_coconut_match_temp_18, Left, 'Left', 1)  # type: _coconut_matched_fields  #114 (line in Coconut source)
                        _coconut_match_set_name_handler = _coconut_match_temp_19  #114 (line in Coconut source)
                        if _coconut_match_temp_20 is not None:  #114 (line in Coconut source)
                            _coconut_match_set_name_err = _coconut_match_temp_20[0]  #114 (line in Coconut source)
                            if not _coconut_match_kwargs:  #114 (line in Coconut source)
                                _coconut_match_check_1 = True  #114 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_20 is None:  #114 (line in Coconut source)
                            _coconut_match_check_1 = None  #114 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_18, Left, 'Left', 1, ())  #114 (line in Coconut source)
                if _coconut_match_check_1:  #114 (line in Coconut source)
                    err = _coconut_match_set_name_err  #114 (line in Coconut source)
                    handler = _coconut_match_set_name_handler  #114 (line in Coconut source)

                    return _coconut_tail_call_of(handler)(err)  #114 (line in Coconut source)

            if not _coconut_match_check_1:  #115 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #115 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("handler" in _coconut_match_kwargs)):  #115 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_args[0]  #115 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("handler")  #115 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_21, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #115 (line in Coconut source)
                        _coconut_match_temp_23 = _coconut_match_fields(_coconut_match_temp_21, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #115 (line in Coconut source)
                        _coconut_match_set_name_handler = _coconut_match_temp_22  #115 (line in Coconut source)
                        if _coconut_match_temp_23 is not None:  #115 (line in Coconut source)
                            if not _coconut_match_kwargs:  #115 (line in Coconut source)
                                _coconut_match_check_1 = True  #115 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_23 is None:  #115 (line in Coconut source)
                            _coconut_match_check_1 = None  #115 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_21, Nothing, 'Nothing', 0, ())  #115 (line in Coconut source)
                if _coconut_match_check_1:  #115 (line in Coconut source)
                    handler = _coconut_match_set_name_handler  #115 (line in Coconut source)

                    return _coconut_tail_call_of(handler)(())  #115 (line in Coconut source)

            if not _coconut_match_check_1:  #116 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #116 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("m" not in _coconut_match_kwargs):  #116 (line in Coconut source)
                    if (isinstance)(_coconut_match_args[0], (Right, Just)):  #116 (line in Coconut source)
                        _coconut_match_set_name_m = _coconut_match_args[0]  #116 (line in Coconut source)
                        if not _coconut_match_kwargs:  #116 (line in Coconut source)
                            _coconut_match_check_1 = True  #116 (line in Coconut source)
                if _coconut_match_check_1:  #116 (line in Coconut source)
                    m = _coconut_match_set_name_m  #116 (line in Coconut source)

                    return m  #116 (line in Coconut source)

            if not _coconut_match_check_1:  #117 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #117 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("handler" in _coconut_match_kwargs)):  #117 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #117 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("handler")  #117 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_24, IO):  #117 (line in Coconut source)
                        _coconut_match_set_name_m = _coconut_match_temp_24  #117 (line in Coconut source)
                        _coconut_match_set_name_handler = _coconut_match_temp_25  #117 (line in Coconut source)
                        if not _coconut_match_kwargs:  #117 (line in Coconut source)
                            _coconut_match_check_1 = True  #117 (line in Coconut source)
                if _coconut_match_check_1:  #117 (line in Coconut source)
                    m = _coconut_match_set_name_m  #117 (line in Coconut source)
                    handler = _coconut_match_set_name_handler  #117 (line in Coconut source)

                    return _coconut_tail_call_of(IO)(lambda: _catch_io(m, handler))  #117 (line in Coconut source)

            if not _coconut_match_check_1:  #118 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #118 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("handler" in _coconut_match_kwargs)):  #118 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #118 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("handler")  #118 (line in Coconut source)
                    if (is_expected)(_coconut_match_temp_26):  #118 (line in Coconut source)
                        _coconut_match_set_name_m = _coconut_match_temp_26  #118 (line in Coconut source)
                        _coconut_match_set_name_handler = _coconut_match_temp_27  #118 (line in Coconut source)
                        if not _coconut_match_kwargs:  #118 (line in Coconut source)
                            _coconut_match_check_1 = True  #118 (line in Coconut source)
                if _coconut_match_check_1:  #118 (line in Coconut source)
                    m = _coconut_match_set_name_m  #118 (line in Coconut source)
                    handler = _coconut_match_set_name_handler  #118 (line in Coconut source)

                    if m:  #118 (line in Coconut source)
                        return m  #118 (line in Coconut source)
                    return _coconut_tail_call_of(handler)(m.error)  #118 (line in Coconut source)

            if not _coconut_match_check_1:  #119 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #119 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("m" not in _coconut_match_kwargs):  #119 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_args[0]  #119 (line in Coconut source)
                    if not _coconut_match_kwargs:  #119 (line in Coconut source)
                        _coconut_match_check_1 = True  #119 (line in Coconut source)
                if _coconut_match_check_1:  #119 (line in Coconut source)
                    m = _coconut_match_set_name_m  #119 (line in Coconut source)

                    raise TypeError(f"no MonadError instance for {type(m).__name__}")  #120 (line in Coconut source)



            if not _coconut_match_check_1:  #93 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def catchError', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_0)  #93 (line in Coconut source)
            return None  #93 (line in Coconut source)

    _coconut_recursive_func_0 = catchError  #93 (line in Coconut source)



@_coconut_tco  #123 (line in Coconut source)
def handleError(handler: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> T.Any:  #123 (line in Coconut source)
    """
    handleError :: MonadError e m => (e -> m a) -> m a -> m a
    """  #126 (line in Coconut source)
    return _coconut_tail_call_of(catchError)(m, handler)  #127 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(handleError)  #123 (line in Coconut source)


@_coconut_tco  #130 (line in Coconut source)
def liftEither(e: Either[T.Any, T.Any]) -> T.Any:  #130 (line in Coconut source)
    """
    liftEither :: MonadError e m => Either e a -> m a
    """  #133 (line in Coconut source)
    return _coconut_tail_call_of(either)(throwError, pure, e)  #134 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftEither)  #130 (line in Coconut source)


@_coconut_tco  #137 (line in Coconut source)
def tryError(m: T.Any) -> T.Any:  #137 (line in Coconut source)
    """
    tryError :: MonadError e m => m a -> m (Either e a)
    """  #140 (line in Coconut source)
    return _coconut_tail_call_of(catchError)(fmap(Right, m), lambda e: pure(Left(e)))  #141 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tryError)  #137 (line in Coconut source)


@_coconut_tco  #144 (line in Coconut source)
def withError(func: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> T.Any:  #144 (line in Coconut source)
    """
    withError :: MonadError e m => (e -> e) -> m a -> m a
    """  #147 (line in Coconut source)
    return _coconut_tail_call_of(catchError)(m, lambda e: throwError(func(e)))  #148 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withError)  #144 (line in Coconut source)


@_coconut_tco  #151 (line in Coconut source)
def onError(m: T.Any, handler: T.Any) -> T.Any:  #151 (line in Coconut source)
    """
    onError :: MonadError e m => m a -> m b -> m a
    -- runs handler, and then fails with m's error (or handler's, if it has
    --  one), if m fails
    """  #156 (line in Coconut source)
    return _coconut_tail_call_of(catchError)(m, lambda err: (bind)(handler, (lambda _: throwError(err))))  #157 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(onError)  #151 (line in Coconut source)


@_coconut_tco  #160 (line in Coconut source)
def modifyError(func: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> T.Any:  #160 (line in Coconut source)
    """
    modifyError :: MonadError e' m => (e -> e') -> ExceptT e m a -> m a
    -- runs an ExceptT, throwing its error, modified by func, in the inner
    --  monad
    """  #165 (line in Coconut source)
    from prelude.Control.Monad.Trans.Except import runExceptT  #166 (line in Coconut source)
    return _coconut_tail_call_of((bind))(runExceptT(m), _coconut_partial(either, _coconut_base_compose(func, (throwError, 0, False)), pure))  #167 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(modifyError)  #160 (line in Coconut source)


@_coconut_tco  #170 (line in Coconut source)
def mapError(func: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> T.Any:  #170 (line in Coconut source)
    """
    mapError :: (MonadError e m, MonadError e' n) => (m (Either e a) -> n (Either e' b)) -> m a -> n b
    """  #173 (line in Coconut source)
    return _coconut_tail_call_of((bind))(func(tryError(m)), liftEither)  #174 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapError)  #170 (line in Coconut source)


__all__ = [  #177 (line in Coconut source)
    "MonadError",  #178 (line in Coconut source)
    "ThrowError",  #179 (line in Coconut source)
    "throwError",  #180 (line in Coconut source)
    "catchError",  #181 (line in Coconut source)
    "handleError",  #182 (line in Coconut source)
    "liftEither",  #183 (line in Coconut source)
    "tryError",  #184 (line in Coconut source)
    "withError",  #185 (line in Coconut source)
    "mapError",  #186 (line in Coconut source)
    "onError",  #187 (line in Coconut source)
    "modifyError"]  #188 (line in Coconut source)
