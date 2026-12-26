#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x3c9ac363

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../../prelude-source/Control/Monad/Managed/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Monad.Managed (the managed package): resources that are released when
the block that uses them is done, without a level of nesting for each.

    @do
    async def copy(source, target) -> Managed[Unit]:
        reader = await managed(withFile(source, ReadMode))
        writer = await managed(withFile(target, WriteMode))
        return liftIO(hGetContents(reader) `bind` hPutStr$(writer))

    runManaged(copy("a", "b"))

They're released in the opposite order, after everything that comes later in
the block.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, fmap, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, MatchError, CoconutWarning, MYPY, enumerate, filter, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType]
else:
    from __coconut__ import *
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



if TYPE_CHECKING:  #17 (line in Coconut source)
    import typing as T  #17 (line in Coconut source)
else:  #17 (line in Coconut source)
    try:  #17 (line in Coconut source)
        T = _coconut.typing  #17 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #17 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #17 (line in Coconut source)

from prelude.base.classes import ByType  #19 (line in Coconut source)
from prelude.base.classes import lift  #19 (line in Coconut source)
from prelude.base.classes import pure  #19 (line in Coconut source)
from prelude.base.classes import seqAl  #19 (line in Coconut source)
from prelude.base.instances import defines  #20 (line in Coconut source)
from prelude.base.instances import method  #20 (line in Coconut source)
from prelude.base.io import IO  #21 (line in Coconut source)
from prelude.base.types import Unit  #22 (line in Coconut source)
from prelude.Control.Monad.Trans.Cont import ContT  #23 (line in Coconut source)
from prelude.Control.Monad.Trans.Cont import runContT  #23 (line in Coconut source)


#: newtype Managed a = Managed {(>>-) :: forall r. (a -> IO r) -> IO r}
#: -- which is a ContT, as Codensity is
_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #28 (line in Coconut source)
if TYPE_CHECKING:  #28 (line in Coconut source)
    Managed = _coconut.TypeAliasType("Managed", 'ContT[T.Any, IO, _coconut_typevar_A_0]', type_params=(_coconut_typevar_A_0,))  # type: _coconut.typing.TypeAlias  #28 (line in Coconut source)
else:  #28 (line in Coconut source)
    Managed = _coconut_type_alias('Managed', 'ContT[T.Any, IO, _coconut_typevar_A_0]', _coconut.globals(), None, None, (_coconut_typevar_A_0,))  #28 (line in Coconut source)



if TYPE_CHECKING:  #31 (line in Coconut source)
    @_coconut_tco  #31 (line in Coconut source)
    def _using_in(example: T.Any, m: Managed[T.Any]) -> T.Any:  #31 (line in Coconut source)

        _coconut_case_instance_0 = _coconut.instance_of(ContT, _coconut.typing.cast(ContT, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #33 (line in Coconut source)
        if _coconut.is_instance(example, _coconut_case_instance_0):  #33 (line in Coconut source)
            _coconut_case_example_0 = example  #33 (line in Coconut source)
            return m  #33 (line in Coconut source)
        _coconut_case_example_1 = example  #34 (line in Coconut source)
        if (defines)(_coconut_case_example_1, "__using__"):  #34 (line in Coconut source)
            return method(_coconut_case_example_1, "__using__")(m)  #34 (line in Coconut source)
        return lift(using(m))  #35 (line in Coconut source)


else:  #31 (line in Coconut source)
    @_coconut_tco  #31 (line in Coconut source)
    @_coconut_match_params('0 example, m', {"example": 'T.Any', "m": 'Managed[T.Any]', "return": 'T.Any'})  #31 (line in Coconut source)
    def _using_in(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #31 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #31 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #31 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #31 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #31 (line in Coconut source)
        if not _coconut_match_check_0:  #33 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #33 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("m" in _coconut_match_kwargs)):  #33 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  #33 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("m")  #33 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_0, ContT):  #33 (line in Coconut source)
                    _coconut_match_set_name_example = _coconut_match_temp_0  #33 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_1  #33 (line in Coconut source)
                    if not _coconut_match_kwargs:  #33 (line in Coconut source)
                        _coconut_match_check_0 = True  #33 (line in Coconut source)
            if _coconut_match_check_0:  #33 (line in Coconut source)
                example = _coconut_match_set_name_example  #33 (line in Coconut source)
                m = _coconut_match_set_name_m  #33 (line in Coconut source)

                return m  #33 (line in Coconut source)

        if not _coconut_match_check_0:  #34 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #34 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("m" in _coconut_match_kwargs)):  #34 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  #34 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("m")  #34 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_2  #34 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_3  #34 (line in Coconut source)
                if not _coconut_match_kwargs:  #34 (line in Coconut source)
                    _coconut_match_check_0 = True  #34 (line in Coconut source)
            if _coconut_match_check_0:  #34 (line in Coconut source)
                example = _coconut_match_set_name_example  #34 (line in Coconut source)
                m = _coconut_match_set_name_m  #34 (line in Coconut source)
                if (defines)(example, "__using__"):  #34 (line in Coconut source)

                    return _coconut_tail_call_of(method(example, "__using__"))(m)  #34 (line in Coconut source)
                else:  #34 (line in Coconut source)
                    _coconut_match_check_0 = False  #34 (line in Coconut source)

        if not _coconut_match_check_0:  #35 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #35 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("m" in _coconut_match_kwargs)):  #35 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("m")  #35 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_4  #35 (line in Coconut source)
                if not _coconut_match_kwargs:  #35 (line in Coconut source)
                    _coconut_match_check_0 = True  #35 (line in Coconut source)
            if _coconut_match_check_0:  #35 (line in Coconut source)
                m = _coconut_match_set_name_m  #35 (line in Coconut source)

                return _coconut_tail_call_of(lift)(using(m))  #35 (line in Coconut source)



        if _coconut_match_check_0 is False:  #31 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _using_in', _coconut_match_args, _coconut_match_kwargs)  #31 (line in Coconut source)




@_coconut_tco  #38 (line in Coconut source)
def using(m: Managed[T.Any]) -> T.Any:  #38 (line in Coconut source)
    """
    using :: MonadManaged m => Managed a -> m a
    -- in a transformer over Managed, or over another one that's over it, or in
    --  a monad of your own with a static __using__ method (as Turtle's Shell has)
    """  #43 (line in Coconut source)
    return _coconut_tail_call_of(ByType)("using", lambda example: _using_in(example, m))  #44 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(using)  #38 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #47 (line in Coconut source)

@_coconut_tco  #48 (line in Coconut source)
def managed(func: _coconut.typing.Callable[[_coconut.typing.Callable[[_coconut_typevar_A_1], IO[T.Any]]], IO[T.Any]]) -> Managed[_coconut_typevar_A_1]:  #47 (line in Coconut source)
    """managed :: MonadManaged m => (forall r. (a -> IO r) -> IO r) -> m a -- anything that takes a callback"""  #48 (line in Coconut source)
    return _coconut_tail_call_of(ContT)(func)  #49 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(managed)  #47 (line in Coconut source)


@_coconut_tco  #52 (line in Coconut source)
def managed_(func: _coconut.typing.Callable[[IO[T.Any]], IO[T.Any]]) -> Managed[Unit]:  #52 (line in Coconut source)
    """managed_ :: MonadManaged m => (forall r. IO r -> IO r) -> m () -- goes around the rest of the block"""  #53 (line in Coconut source)
    return _coconut_tail_call_of(ContT)(lambda k: func(k(())))  #54 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(managed_)  #52 (line in Coconut source)


@_coconut_tco  #57 (line in Coconut source)
def defer(action: IO[T.Any]) -> Managed[Unit]:  #57 (line in Coconut source)
    """defer :: MonadManaged m => IO r -> m () -- after the rest of the block, unless there's an exception"""  #58 (line in Coconut source)
    return _coconut_tail_call_of(managed_)(lambda io: (seqAl)(io, action))  #59 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(defer)  #57 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #62 (line in Coconut source)
_coconut_typevar_R_0 = _coconut.typing.TypeVar("_coconut_typevar_R_0", infer_variance=True)  #62 (line in Coconut source)

@_coconut_tco  #63 (line in Coconut source)
def with_(m: Managed[_coconut_typevar_A_2], func: _coconut.typing.Callable[[_coconut_typevar_A_2], IO[_coconut_typevar_R_0]]) -> IO[_coconut_typevar_R_0]:  #62 (line in Coconut source)
    """with :: Managed a -> (a -> IO r) -> IO r -- what func gives can't use the resources any more"""  #63 (line in Coconut source)
    return _coconut_tail_call_of(runContT)(m, func)  #64 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(with_)  #62 (line in Coconut source)


@_coconut_tco  #67 (line in Coconut source)
def runManaged(m: Managed[Unit]) -> IO[Unit]:  #67 (line in Coconut source)
    """runManaged :: Managed () -> IO ()"""  #68 (line in Coconut source)
    return _coconut_tail_call_of(runContT)(m, pure)  #69 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runManaged)  #67 (line in Coconut source)


__all__ = [  #72 (line in Coconut source)
    "using",  #73 (line in Coconut source)
    "managed",  #74 (line in Coconut source)
    "managed_",  #75 (line in Coconut source)
    "defer",  #76 (line in Coconut source)
    "with_",  #77 (line in Coconut source)
    "runManaged",  #78 (line in Coconut source)
    "Managed"]  #79 (line in Coconut source)
