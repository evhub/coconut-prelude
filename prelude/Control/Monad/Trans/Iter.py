#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x1f98b57f

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../../prelude-source/Control/Monad/Trans/Iter.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Monad.Trans.Iter (the free package): the iterative monad, for
computations that might not terminate, which take their steps one at a time
so that you can stop them (cutoff) or run several at once (interleave).

    @do
    async def collatz(n):
        await step
        return pure(n) if n == 1 else collatz(3 * n + 1 if n % 2 else n // 2)

    runIdentity(retract(cutoff(100, collatz(6)))) == Just(1)

An IterT is a FreeT (see Control.Monad.Trans.Free) whose one instruction
says that there's another step to take.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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



if TYPE_CHECKING:  #17 (line in Coconut source)
    import typing as T  #17 (line in Coconut source)
else:  #17 (line in Coconut source)
    try:  #17 (line in Coconut source)
        T = _coconut.typing  #17 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #17 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #17 (line in Coconut source)

from prelude.base.types import Unit  #19 (line in Coconut source)
from prelude.base.types import Either  #19 (line in Coconut source)
from prelude.base.types import Left  #19 (line in Coconut source)
from prelude.base.types import Right  #19 (line in Coconut source)
from prelude.base.types import Just  #19 (line in Coconut source)
from prelude.base.types import nothing  #19 (line in Coconut source)
from prelude.base.types import either  #19 (line in Coconut source)
from prelude.base.classes import fmap  #20 (line in Coconut source)
from prelude.base.classes import asTypeOf  #20 (line in Coconut source)
from prelude.base.classes import pure  #20 (line in Coconut source)
from prelude.base.classes import bind  #20 (line in Coconut source)
from prelude.base.foldable import mapM  #21 (line in Coconut source)
from prelude.Control.Monad.Trans.Free import FreeT  #22 (line in Coconut source)
from prelude.Control.Monad.Trans.Free import FreeF  #22 (line in Coconut source)
from prelude.Control.Monad.Trans.Free import Pure  #22 (line in Coconut source)
from prelude.Control.Monad.Trans.Free import Free  #22 (line in Coconut source)
from prelude.Control.Monad.Trans.Free import runFreeT  #22 (line in Coconut source)
from prelude.Control.Monad.Trans.Free import hoistFreeT  #22 (line in Coconut source)
from prelude.Control.Monad.Trans.Free import wrap  #22 (line in Coconut source)
from prelude.Control.Monad.Trans.Free import _later  #22 (line in Coconut source)
from prelude.Data.Functor.Identity import Identity  #32 (line in Coconut source)
from prelude.Data.Functor.Identity import runIdentity  #32 (line in Coconut source)


_coconut_typevar_M_0 = _coconut.typing.TypeVar("_coconut_typevar_M_0", infer_variance=True)  #35 (line in Coconut source)
_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #35 (line in Coconut source)
if TYPE_CHECKING:  #35 (line in Coconut source)
    IterT = _coconut.TypeAliasType("IterT", 'FreeT[Identity, _coconut_typevar_M_0, _coconut_typevar_A_0]', type_params=(_coconut_typevar_M_0, _coconut_typevar_A_0,))  # type: _coconut.typing.TypeAlias  #35 (line in Coconut source)
else:  #35 (line in Coconut source)
    IterT = _coconut_type_alias('IterT', 'FreeT[Identity, _coconut_typevar_M_0, _coconut_typevar_A_0]', _coconut.globals(), None, None, (_coconut_typevar_M_0, _coconut_typevar_A_0,))  #35 (line in Coconut source)


#: Iter: IterT over Identity (or over nothing in particular)
_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #38 (line in Coconut source)
if TYPE_CHECKING:  #38 (line in Coconut source)
    Iter = _coconut.TypeAliasType("Iter", 'IterT[Identity, _coconut_typevar_A_1]', type_params=(_coconut_typevar_A_1,))  # type: _coconut.typing.TypeAlias  #38 (line in Coconut source)
else:  #38 (line in Coconut source)
    Iter = _coconut_type_alias('Iter', 'IterT[Identity, _coconut_typevar_A_1]', _coconut.globals(), None, None, (_coconut_typevar_A_1,))  #38 (line in Coconut source)



if TYPE_CHECKING:  #41 (line in Coconut source)
    @_coconut_tco  #41 (line in Coconut source)
    def _to_either(result: FreeF) -> Either[T.Any, T.Any]:  #41 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #41 (line in Coconut source)
            if _coconut.isinstance(result, _coconut.unhandled_data_type(Pure, 1)[0] or Pure):  #41 (line in Coconut source)
                pass  #41 (line in Coconut source)
            elif _coconut.isinstance(result, _coconut.unhandled_data_type(Free, 1)[0] or Free):  #41 (line in Coconut source)
                _coconut.match_unhandled(result)  #41 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = _coconut.data_fields_tuple(_coconut.fields_of(Free)(result))[0]  #41 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(Identity, 1)[0] or Identity):  #41 (line in Coconut source)
                    pass  #41 (line in Coconut source)
                else:  #41 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_0)  #41 (line in Coconut source)
            else:  #41 (line in Coconut source)
                _coconut.match_must_be_total(result)  #41 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Pure, 'Pure', 1)  # type: _coconut_matched_fields  #43 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Free, 'Free', 1)  # type: _coconut_matched_fields  #44 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Identity, 'Identity', 1)  # type: _coconut_matched_fields  #44 (line in Coconut source)
        if _coconut.isinstance(result, Pure):  #43 (line in Coconut source)
            x = _coconut.data_fields_tuple(_coconut.fields_of(Pure)(result))[0]  #43 (line in Coconut source)
            return Left(x)  #43 (line in Coconut source)
        if _coconut.isinstance(result, Free) and _coconut.bool():  #44 (line in Coconut source)
            _coconut_case_item_0 = _coconut.data_fields_tuple(_coconut.fields_of(Free)(result))[0]  #44 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, Identity)  #44 (line in Coconut source)
            rest = _coconut.data_fields_tuple(_coconut.fields_of(Identity)(_coconut_case_item_0))[0]  #44 (line in Coconut source)
            return Right(rest)  #44 (line in Coconut source)


        raise _coconut.NotImplementedError  #41 (line in Coconut source)
else:  #41 (line in Coconut source)
    @_coconut_tco  #41 (line in Coconut source)
    @_coconut_match_params('1 result', {"result": 'FreeF', "return": 'Either[T.Any, T.Any]'})  #41 (line in Coconut source)
    def _to_either(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #41 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #41 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #41 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #41 (line in Coconut source)
        if not _coconut_match_check_0:  #43 (line in Coconut source)
            if _coconut_match_args_len == 1:  #43 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #43 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Pure if TYPE_CHECKING or _coconut_type(Pure) is _coconut_type else _coconut_checkable(Pure)):  #43 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, Pure, 'Pure', 1)  # type: _coconut_matched_fields  #43 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #43 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_1[0]  #43 (line in Coconut source)
                        if not _coconut_match_kwargs:  #43 (line in Coconut source)
                            _coconut_match_check_0 = True  #43 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #43 (line in Coconut source)
                        _coconut_match_check_0 = None  #43 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, Pure, 'Pure', 1, ())  #43 (line in Coconut source)
            if _coconut_match_check_0:  #43 (line in Coconut source)
                x = _coconut_match_set_name_x  #43 (line in Coconut source)

                return _coconut_tail_call_of(Left)(x)  #43 (line in Coconut source)

        if not _coconut_match_check_0:  #44 (line in Coconut source)
            if _coconut_match_args_len == 1:  #44 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #44 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, Free if TYPE_CHECKING or _coconut_type(Free) is _coconut_type else _coconut_checkable(Free)):  #44 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, Free, 'Free', 1)  # type: _coconut_matched_fields  #44 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #44 (line in Coconut source)
                        _coconut_match_temp_4 = _coconut_match_temp_3[0]  #44 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_4, Identity if TYPE_CHECKING or _coconut_type(Identity) is _coconut_type else _coconut_checkable(Identity)):  #44 (line in Coconut source)
                            _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, Identity, 'Identity', 1)  # type: _coconut_matched_fields  #44 (line in Coconut source)
                            if _coconut_match_temp_5 is not None:  #44 (line in Coconut source)
                                _coconut_match_set_name_rest = _coconut_match_temp_5[0]  #44 (line in Coconut source)
                                if not _coconut_match_kwargs:  #44 (line in Coconut source)
                                    _coconut_match_check_0 = True  #44 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_5 is None:  #44 (line in Coconut source)
                                _coconut_match_check_0 = None  #44 (line in Coconut source)
                                _coconut_match_left_out_0 = (_coconut_match_temp_4, Identity, 'Identity', 1, ())  #44 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #44 (line in Coconut source)
                        _coconut_match_check_0 = None  #44 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_2, Free, 'Free', 1, ())  #44 (line in Coconut source)
            if _coconut_match_check_0:  #44 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #44 (line in Coconut source)

                return _coconut_tail_call_of(Right)(rest)  #44 (line in Coconut source)



        if not _coconut_match_check_0:  #41 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _to_either', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #41 (line in Coconut source)




@_coconut_tco  #47 (line in Coconut source)
def runIterT(m: T.Any) -> T.Any:  #47 (line in Coconut source)
    """
    runIterT :: IterT m a -> m (Either a (IterT m a))
    -- takes one step: Left(result) if m finished, or Right(the rest of it)
    """  #51 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(_to_either, runFreeT(m))  #52 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runIterT)  #47 (line in Coconut source)


@_coconut_tco  #55 (line in Coconut source)
def iterT(action: T.Any) -> FreeT:  #55 (line in Coconut source)
    """
    IterT :: m (Either a (IterT m a)) -> IterT m a
    -- the inverse of runIterT (the constructor, in Haskell)
    """  #59 (line in Coconut source)
    return _coconut_tail_call_of(FreeT)((fmap)(_coconut_partial(either, Pure, _coconut_base_compose(Identity, (Free, 0, False))), action))  #60 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(iterT)  #55 (line in Coconut source)


@_coconut_tco  #63 (line in Coconut source)
def iter(step: Either[T.Any, T.Any]) -> FreeT:  #63 (line in Coconut source)
    """
    iter :: Either a (Iter a) -> Iter a
    """  #66 (line in Coconut source)
    return _coconut_tail_call_of(iterT)(Identity(step))  #67 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(iter)  #63 (line in Coconut source)


@_coconut_tco  #70 (line in Coconut source)
def runIter(m: T.Any) -> Either[T.Any, T.Any]:  #70 (line in Coconut source)
    """
    runIter :: Iter a -> Either a (Iter a)
    """  #73 (line in Coconut source)
    return _coconut_tail_call_of(runIdentity)((asTypeOf)(runIterT(m), Identity(None)))  #74 (line in Coconut source)


#: step :: IterT m ()
#: -- does nothing, for one step
if not TYPE_CHECKING: _coconut_lazy_annotate_def(runIter)  #70 (line in Coconut source)


step: FreeT = wrap(Identity(FreeT.__pure__(())))  #79 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #79 (line in Coconut source)


@_coconut_tco  #82 (line in Coconut source)
def delay(thunk: _coconut.typing.Callable[[], T.Any]) -> FreeT:  #82 (line in Coconut source)
    """
    delay :: (() -> IterT m a) -> IterT m a
    -- thunk(), after a step (Python is strict, so a recursive
    --  computation needs the thunk to not unfold forever)
    """  #87 (line in Coconut source)
    return _coconut_tail_call_of(step.__bind__)(lambda _: thunk())  #88 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(delay)  #82 (line in Coconut source)


@_coconut_tco  #91 (line in Coconut source)
def _forever(_: Unit) -> FreeT:  #91 (line in Coconut source)
    return _coconut_tail_call_of(step.__bind__)(_forever)  #91 (line in Coconut source)


#: never :: IterT m a
#: -- takes steps forever
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_forever)  #91 (line in Coconut source)


never: FreeT = _forever(())  #96 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #96 (line in Coconut source)


@_coconut_tco  #99 (line in Coconut source)
def cutoff(n: int, m: T.Any) -> FreeT:  #99 (line in Coconut source)
    """
    cutoff :: Monad m => Integer -> IterT m a -> IterT m (Maybe a)
    -- m's result, or Nothing if it isn't finished after n steps
    """  #103 (line in Coconut source)
    if n <= 0:  #104 (line in Coconut source)
        return _coconut_tail_call_of(FreeT)(pure(Pure(nothing)))  #104 (line in Coconut source)
    return _coconut_tail_call_of(iterT)(  #104 (line in Coconut source)
        (fmap)(_coconut_lambda_partial(either, _coconut_forward_compose(Just, Left), lambda rest: Right(_later(_coconut_partial(cutoff, n - 1))(rest))),  #106 (line in Coconut source)
        runIterT(m)))  #105 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cutoff)  #99 (line in Coconut source)


@_coconut_tco  #110 (line in Coconut source)
def retract(m: T.Any) -> T.Any:  #110 (line in Coconut source)
    """
    retract :: Monad m => IterT m a -> m a
    -- runs all of m's steps
    """  #114 (line in Coconut source)
    return _coconut_tail_call_of((bind))(runIterT(m), _retract_rest)  #115 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(retract)  #110 (line in Coconut source)


if TYPE_CHECKING:  # (a case def rather than either, so that it's a tail call)  #118 (line in Coconut source)
    @_coconut_tco  # (a case def rather than either, so that it's a tail call)  #118 (line in Coconut source)
    def _retract_rest(result: Either[T.Any, T.Any]) -> T.Any:  # (a case def rather than either, so that it's a tail call)  #118 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  # (a case def rather than either, so that it's a tail call)  #118 (line in Coconut source)
            if _coconut.isinstance(result, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(result, _coconut.unhandled_data_type(Right, 1)[0] or Right):  # (a case def rather than either, so that it's a tail call)  #118 (line in Coconut source)
                pass  # (a case def rather than either, so that it's a tail call)  #118 (line in Coconut source)
            else:  # (a case def rather than either, so that it's a tail call)  #118 (line in Coconut source)
                _coconut.match_must_be_total(result)  # (a case def rather than either, so that it's a tail call)  #118 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #120 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #121 (line in Coconut source)
        if _coconut.isinstance(result, Left):  #120 (line in Coconut source)
            x = _coconut.data_fields_tuple(_coconut.fields_of(Left)(result))[0]  #120 (line in Coconut source)
            return pure(x)  #120 (line in Coconut source)
        if _coconut.isinstance(result, Right):  #121 (line in Coconut source)
            rest = _coconut.data_fields_tuple(_coconut.fields_of(Right)(result))[0]  #121 (line in Coconut source)
            return retract(rest)  #121 (line in Coconut source)


        raise _coconut.NotImplementedError  # (a case def rather than either, so that it's a tail call)  #118 (line in Coconut source)
else:  # (a case def rather than either, so that it's a tail call)  #118 (line in Coconut source)
    @_coconut_tco  # (a case def rather than either, so that it's a tail call)  #118 (line in Coconut source)
    @_coconut_match_params('1 result', {"result": 'Either[T.Any, T.Any]', "return": 'T.Any'})  # (a case def rather than either, so that it's a tail call)  #118 (line in Coconut source)
    def _retract_rest(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  # (a case def rather than either, so that it's a tail call)  #118 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  # (a case def rather than either, so that it's a tail call)  #118 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  # (a case def rather than either, so that it's a tail call)  #118 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  # (a case def rather than either, so that it's a tail call)  #118 (line in Coconut source)
        if not _coconut_match_check_1:  #120 (line in Coconut source)
            if _coconut_match_args_len == 1:  #120 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #120 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #120 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, Left, 'Left', 1)  # type: _coconut_matched_fields  #120 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #120 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_7[0]  #120 (line in Coconut source)
                        if not _coconut_match_kwargs:  #120 (line in Coconut source)
                            _coconut_match_check_1 = True  #120 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_7 is None:  #120 (line in Coconut source)
                        _coconut_match_check_1 = None  #120 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_6, Left, 'Left', 1, ())  #120 (line in Coconut source)
            if _coconut_match_check_1:  #120 (line in Coconut source)
                x = _coconut_match_set_name_x  #120 (line in Coconut source)

                return _coconut_tail_call_of(pure)(x)  #120 (line in Coconut source)

        if not _coconut_match_check_1:  #121 (line in Coconut source)
            if _coconut_match_args_len == 1:  #121 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #121 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #121 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, Right, 'Right', 1)  # type: _coconut_matched_fields  #121 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #121 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_9[0]  #121 (line in Coconut source)
                        if not _coconut_match_kwargs:  #121 (line in Coconut source)
                            _coconut_match_check_1 = True  #121 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_9 is None:  #121 (line in Coconut source)
                        _coconut_match_check_1 = None  #121 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_8, Right, 'Right', 1, ())  #121 (line in Coconut source)
            if _coconut_match_check_1:  #121 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #121 (line in Coconut source)

                return _coconut_tail_call_of(retract)(rest)  #121 (line in Coconut source)



        if not _coconut_match_check_1:  # (a case def rather than either, so that it's a tail call)  #118 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _retract_rest', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  # (a case def rather than either, so that it's a tail call)  #118 (line in Coconut source)




@_coconut_tco  #124 (line in Coconut source)
def foldM(alg: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> T.Any:  #124 (line in Coconut source)
    """
    foldM :: (Monad m, Monad n) => (m (n a) -> n a) -> IterT m a -> n a
    """  #127 (line in Coconut source)
    return _coconut_tail_call_of(alg)((fmap)(_coconut_partial(either, pure, _coconut_partial(foldM, alg)), runIterT(m)))  #128 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldM)  #124 (line in Coconut source)


@_coconut_tco  #131 (line in Coconut source)
def fold(alg: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> T.Any:  #131 (line in Coconut source)
    """
    fold :: Monad m => (m a -> a) -> IterT m a -> a
    """  #134 (line in Coconut source)
    return _coconut_tail_call_of(alg)((fmap)(_coconut_partial(either, ident, _coconut_partial(fold, alg)), runIterT(m)))  #135 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fold)  #131 (line in Coconut source)


@_coconut_tco  #138 (line in Coconut source)
def untilJust(action: T.Any) -> FreeT:  #138 (line in Coconut source)
    """
    untilJust :: Monad m => m (Maybe a) -> IterT m a
    -- runs action over and over, once per step, until it gives a Just
    """  #142 (line in Coconut source)
    return _coconut_tail_call_of(FreeT.__lift__(action).__bind__)(  #143 (line in Coconut source)
        lambda m: pure(m.x) if (isinstance)(m, Just) else delay(lambda: untilJust(action)))  #144 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(untilJust)  #138 (line in Coconut source)


@_coconut_tco  #148 (line in Coconut source)
def interleave(ms: _coconut.typing.Iterable[T.Any]) -> FreeT:  #148 (line in Coconut source)
    """
    interleave :: Monad m => [IterT m a] -> IterT m [a]
    -- runs them all, one step of each at a time
    """  #152 (line in Coconut source)
    return _coconut_tail_call_of(iterT)((fmap)(_interleaved, mapM(runIterT, list(ms))))  #153 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(interleave)  #148 (line in Coconut source)


@_coconut_tco  #156 (line in Coconut source)
def _go(steps: T.List[T.Any]) -> FreeT:  #156 (line in Coconut source)
    return _coconut_tail_call_of(iterT)(  #156 (line in Coconut source)
        (fmap)(_interleaved, mapM(_coconut_partial(either, _coconut_base_compose(Left, (pure, 0, False)), runIterT), steps)))  #157 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_go)  #156 (line in Coconut source)


@_coconut_tco  #161 (line in Coconut source)
def _interleaved(steps: _coconut.typing.Iterable[T.Any]) -> Either[T.Any, T.Any]:  #161 (line in Coconut source)
    _coconut_where_results_0 = list(steps)  #165 (line in Coconut source)


    def _coconut_match_comp_0(_coconut_match_comp_item_0):  #162 (line in Coconut source)
        _coconut_match_check_2 = False  #162 (line in Coconut source)
        if TYPE_CHECKING:  #162 (line in Coconut source)
            _coconut_match_set_name_x = _coconut.unmatched  #162 (line in Coconut source)
            x = _coconut.unmatched  #162 (line in Coconut source)
        if _coconut.isinstance(_coconut_match_comp_item_0, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #162 (line in Coconut source)
            _coconut_match_temp_10 = _coconut_match_fields(_coconut_match_comp_item_0, Left, 'Left', 1)  # type: _coconut_matched_fields  #162 (line in Coconut source)
            if _coconut_match_temp_10 is not None:  #162 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_10[0]  #162 (line in Coconut source)
                _coconut_match_check_2 = True  #162 (line in Coconut source)
            elif not TYPE_CHECKING and _coconut_match_temp_10 is None:  #162 (line in Coconut source)
                _coconut_match_check_2 = None  #162 (line in Coconut source)
                _coconut_match_left_out_2 = (_coconut_match_comp_item_0, Left, 'Left', 1, ())  #162 (line in Coconut source)
        if _coconut_match_check_2:  #162 (line in Coconut source)
            x = _coconut_match_set_name_x  #162 (line in Coconut source)

        if not _coconut_match_check_2:  #162 (line in Coconut source)
            raise _coconut_MatchError('Left([x for Left(x) in results]) if all(s `isinstance` Left for s in results)', _coconut_match_comp_item_0, (), not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_2)  #162 (line in Coconut source)

        return (x,)  #162 (line in Coconut source)


    if all(((isinstance)(s, Left) for s in _coconut_where_results_0)):  #162 (line in Coconut source)
        return _coconut_tail_call_of(Left)([x for _coconut_match_comp_item_0 in _coconut_where_results_0 for (x,) in (_coconut_match_comp_0(_coconut_match_comp_item_0),)])  #161 (line in Coconut source)
    return _coconut_tail_call_of(Right)(_later(_go)(_coconut_where_results_0))  #163 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_interleaved)  #161 (line in Coconut source)


@_coconut_tco  #168 (line in Coconut source)
def interleave_(ms: _coconut.typing.Iterable[T.Any]) -> FreeT:  #168 (line in Coconut source)
    """
    interleave_ :: Monad m => [IterT m a] -> IterT m ()
    """  #171 (line in Coconut source)
    def _coconut_lambda_0(_) -> Unit:  #172 (line in Coconut source)
        return ()  #172 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0, None, lambda: {"Unit": lambda: Unit})  #172 (line in Coconut source)



    return _coconut_tail_call_of((fmap))(_coconut_lambda_0, interleave(ms))  #172 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(interleave_)  #168 (line in Coconut source)


@_coconut_tco  #175 (line in Coconut source)
def race(ms: _coconut.typing.Iterable[T.Any]) -> FreeT:  #175 (line in Coconut source)
    """
    race :: Monad m => [IterT m a] -> IterT m a
    -- runs them all, one step of each at a time, until one finishes (the
    --  first of them, if several do); msum in Haskell
    """  #180 (line in Coconut source)
    return _coconut_tail_call_of(iterT)((fmap)(_raced, mapM(runIterT, list(ms))))  #181 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(race)  #175 (line in Coconut source)


def _raced(steps: _coconut.typing.Iterable[T.Any]) -> Either[T.Any, T.Any]:  #184 (line in Coconut source)
    _coconut_where_results_1 = list(steps)  #189 (line in Coconut source)


    return next(  #185 (line in Coconut source)
        (s for s in _coconut_where_results_1 if (isinstance)(s, Left)),  #186 (line in Coconut source)
        Right(_later(race)([s.x for s in _coconut_where_results_1])))  #187 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_raced)  #184 (line in Coconut source)


@_coconut_tco  #192 (line in Coconut source)
def hoistIterT(nat: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> FreeT:  #192 (line in Coconut source)
    """
    hoistIterT :: Monad n => (forall a. m a -> n a) -> IterT m b -> IterT n b
    """  #195 (line in Coconut source)
    return _coconut_tail_call_of(hoistFreeT)(nat, m)  #196 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hoistIterT)  #192 (line in Coconut source)


@_coconut_tco  #199 (line in Coconut source)
def liftIter(m: T.Any) -> FreeT:  #199 (line in Coconut source)
    """
    liftIter :: Monad m => Iter a -> IterT m a
    """  #202 (line in Coconut source)
    return _coconut_tail_call_of(hoistIterT)(_coconut_base_compose(runIdentity, (pure, 0, False)), m)  #203 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftIter)  #199 (line in Coconut source)


__all__ = [  #206 (line in Coconut source)
    "IterT",  #207 (line in Coconut source)
    "Iter",  #208 (line in Coconut source)
    "iterT",  #209 (line in Coconut source)
    "runIterT",  #210 (line in Coconut source)
    "iter",  #211 (line in Coconut source)
    "runIter",  #212 (line in Coconut source)
    "step",  #213 (line in Coconut source)
    "delay",  #214 (line in Coconut source)
    "never",  #215 (line in Coconut source)
    "cutoff",  #216 (line in Coconut source)
    "retract",  #217 (line in Coconut source)
    "fold",  #218 (line in Coconut source)
    "foldM",  #219 (line in Coconut source)
    "untilJust",  #220 (line in Coconut source)
    "interleave",  #221 (line in Coconut source)
    "interleave_",  #222 (line in Coconut source)
    "race",  #223 (line in Coconut source)
    "hoistIterT",  #224 (line in Coconut source)
    "liftIter"]  #225 (line in Coconut source)
