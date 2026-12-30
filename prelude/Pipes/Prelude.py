#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xc8d25830

# Compiled with Coconut version 3.4.0-post_dev113
# This file was compiled from ../../prelude-source/Pipes/Prelude.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Pipes.Prelude: ready-made producers, pipes, consumers, and folds for Pipes.
Most of its names are also list functions, so import it qualified:

    import prelude.Pipes.Prelude as P

    P.sum(each(range(10)) >-> P.filter(even) >-> P.map((.*2)))

The folds run a producer in its inner monad, so they return an action
(pure(x) if the producer has no effects; P.toList is for that case).
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev113', '39', True)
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
if TYPE_CHECKING:
    from __coconut__ import TYPE_CHECKING, Expected, reduce, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, MatchError, CoconutWarning, MYPY, enumerate, max, min, reversed, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
else:
    from __coconut__ import *
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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



if TYPE_CHECKING:  #13 (line in Coconut source)
    import typing as T  #13 (line in Coconut source)
else:  #13 (line in Coconut source)
    try:  #13 (line in Coconut source)
        T = _coconut.typing  #13 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #13 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #13 (line in Coconut source)

from prelude.base.types import Unit  #15 (line in Coconut source)
from prelude.base.types import Maybe  #15 (line in Coconut source)
from prelude.base.types import Just  #15 (line in Coconut source)
from prelude.base.types import nothing  #15 (line in Coconut source)
from prelude.base.types import Either  #15 (line in Coconut source)
from prelude.base.types import Left  #15 (line in Coconut source)
from prelude.base.types import Right  #15 (line in Coconut source)
from prelude.base.classes import pure  #16 (line in Coconut source)
from prelude.base.classes import bind  #16 (line in Coconut source)
from prelude.base.classes import fmap  #16 (line in Coconut source)
from prelude.base.classes import liftIO  #16 (line in Coconut source)
from prelude.base.classes import Pure  #16 (line in Coconut source)
from prelude.base.show import show as _show  #17 (line in Coconut source)
from prelude.base.do_notation import do  #18 (line in Coconut source)
from prelude.base.io import putStrLn  #19 (line in Coconut source)
from prelude.Control.Monad import forever  #20 (line in Coconut source)
from prelude.System.IO import Handle  #21 (line in Coconut source)
from prelude.System.IO import hGetLine  #21 (line in Coconut source)
from prelude.System.IO import hIsEOF  #21 (line in Coconut source)
from prelude.System.IO import hPutStrLn  #21 (line in Coconut source)
from prelude.System.IO import stdin  #21 (line in Coconut source)
from prelude.Text.Read import readMaybe  #22 (line in Coconut source)
from prelude.Pipes import Proxy  #23 (line in Coconut source)
from prelude.Pipes import Producer  #23 (line in Coconut source)
from prelude.Pipes import Consumer  #23 (line in Coconut source)
from prelude.Pipes import Pipe  #23 (line in Coconut source)
from prelude.Pipes import runEffect  #23 (line in Coconut source)
from prelude.Pipes import Finished  #23 (line in Coconut source)
from prelude.Pipes import Awaited  #23 (line in Coconut source)
from prelude.Pipes import Yielded  #23 (line in Coconut source)
from prelude.Pipes import Stepped  #23 (line in Coconut source)
from prelude.Pipes import every  #23 (line in Coconut source)
from prelude.Pipes import request  #23 (line in Coconut source)
from prelude.Pipes import respond  #23 (line in Coconut source)
from prelude.Pipes import step  #23 (line in Coconut source)
from prelude.Pipes import yield_  #23 (line in Coconut source)
from prelude.Pipes import await_  #23 (line in Coconut source)
from prelude.Pipes import each  #23 (line in Coconut source)
from prelude.Pipes import cat  #23 (line in Coconut source)
from prelude.Pipes import connect  #23 (line in Coconut source)
from prelude.Pipes import _Return  #23 (line in Coconut source)
from prelude.Pipes import _Action  #23 (line in Coconut source)
from prelude.Pipes import _next  #23 (line in Coconut source)
from prelude.Pipes import _Under  #23 (line in Coconut source)
from prelude.Pipes import _Fold  #23 (line in Coconut source)
from prelude.Pipes import _FoldM  #23 (line in Coconut source)


@_coconut_tco  #51 (line in Coconut source)
def _forEach(body: _coconut.typing.Callable[[T.Any], T.Any]) -> Pipe[T.Any, T.Any, T.Never]:  #51 (line in Coconut source)
    # for_(cat, body), but without a yield and an await in between
    return _coconut_tail_call_of(forever)((bind)(await_, body))  #53 (line in Coconut source)


# Producers:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_forEach)  #51 (line in Coconut source)


@_coconut_tco  #59 (line in Coconut source)
def repeatM(m: T.Any) -> Producer[T.Any, T.Never]:  #59 (line in Coconut source)
    """
    repeatM :: Monad m => m a -> Producer' a m r
    -- runs m again and again, yielding each result
    """  #63 (line in Coconut source)
    return _coconut_tail_call_of(forever)((bind)(_Action(m), yield_))  #64 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(repeatM)  #59 (line in Coconut source)


@_coconut_tco  #67 (line in Coconut source)
def replicateM(n: int, m: T.Any) -> Producer[T.Any, Unit]:  #67 (line in Coconut source)
    """
    replicateM :: Monad m => Int -> m a -> Producer' a m ()
    """  #70 (line in Coconut source)
    return _coconut_tail_call_of(connect)(repeatM(m), take(n))  #71 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(replicateM)  #67 (line in Coconut source)


@do  #74 (line in Coconut source)
async def unfoldr(func: _coconut.typing.Callable[[T.Any], T.Any], s: T.Any) -> Producer[T.Any, T.Any]:  #75 (line in Coconut source)
    """
    unfoldr :: Monad m => (s -> m (Either r (a, s))) -> s -> Producer a m r
    """  #78 (line in Coconut source)
    res: Either[T.Any, (_coconut.typing.Tuple[T.Any, T.Any])] = await _Action(func(s))  #79 (line in Coconut source)
    _coconut_case_match_to_0 = res  #80 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #81 (line in Coconut source)
    if TYPE_CHECKING:  #81 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #81 (line in Coconut source)
        _coconut_match_set_name_r = _coconut_sentinel  #81 (line in Coconut source)
        r = _coconut_sentinel  #81 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Left):  #81 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Left, 'Left', 1)  # type: _coconut_matched_fields  #81 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #81 (line in Coconut source)
            _coconut_match_set_name_r = _coconut_match_temp_0[0]  #81 (line in Coconut source)
            _coconut_case_match_check_0 = True  #81 (line in Coconut source)
    if _coconut_case_match_check_0:  #81 (line in Coconut source)
        r = _coconut_match_set_name_r  #81 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #81 (line in Coconut source)
        return _Return(r)  #82 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #83 (line in Coconut source)
        if TYPE_CHECKING:  #83 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #83 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #83 (line in Coconut source)
            _coconut_match_set_name_new_s = _coconut_sentinel  #83 (line in Coconut source)
            x = _coconut_sentinel  #83 (line in Coconut source)
            new_s = _coconut_sentinel  #83 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Right):  #83 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Right, 'Right', 1)  # type: _coconut_matched_fields  #83 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #83 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_temp_1[0]  #83 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_2) == 2):  #83 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_2[0]  #83 (line in Coconut source)
                    _coconut_match_set_name_new_s = _coconut_match_temp_2[1]  #83 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #83 (line in Coconut source)
        if _coconut_case_match_check_0:  #83 (line in Coconut source)
            x = _coconut_match_set_name_x  #83 (line in Coconut source)
            new_s = _coconut_match_set_name_new_s  #83 (line in Coconut source)
        if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types)):  #83 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case Right((x, new_s))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #83 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #83 (line in Coconut source)
            await yield_(x)  #84 (line in Coconut source)
            return unfoldr(func, new_s)  #85 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #80 (line in Coconut source)
        if TYPE_CHECKING:  #80 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #80 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #80 (line in Coconut source)
                _coconut.match_already_handled()  #80 (line in Coconut source)
            elif _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #80 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #80 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = _coconut.data_fields_tuple(_coconut.fields_of(Right)(_coconut_case_match_to_0))[0]  #80 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.tuple) and _coconut.len(_coconut_exhaustiveness_field_0) == 2:  #80 (line in Coconut source)
                    _coconut.match_already_handled()  #80 (line in Coconut source)
                else:  #80 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut.tuple_leftover(_coconut_exhaustiveness_field_0, _coconut_exhaustiveness_field_0 if not _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #80 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_exhaustiveness_field_0)  #80 (line in Coconut source)
            else:  #80 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #80 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #80 (line in Coconut source)
            assert not _coconut.isinstance(res, _coconut.unhandled_data_type(Left, 1)[0] or Left)  #80 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unfoldr)  #74 (line in Coconut source)


@do  #88 (line in Coconut source)
async def fromHandle(handle: Handle) -> Producer[str, Unit]:  #89 (line in Coconut source)
    """
    fromHandle :: MonadIO m => Handle -> Producer' String m ()
    -- the handle's lines, without their newlines, until its end
    """  #93 (line in Coconut source)
    if await _Action(liftIO(hIsEOF(handle))):  #94 (line in Coconut source)
        return _Return(())  #95 (line in Coconut source)
    await yield_(await _Action(liftIO(hGetLine(handle))))  #96 (line in Coconut source)
    return fromHandle(handle)  #97 (line in Coconut source)


#: stdinLn :: MonadIO m => Producer' String m ()

if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromHandle)  #88 (line in Coconut source)


stdinLn: Producer[str, Unit] = (bind)(_Return(()), (lambda _: fromHandle(stdin)))  #101 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #101 (line in Coconut source)


#: readLn :: (MonadIO m, Read a) => Producer' a m ()
readLn: Producer[T.Any, Unit] = (bind)(_Return(()), (lambda _: connect(stdinLn, read)))  #105 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #105 (line in Coconut source)


# Consumers:


@_coconut_tco  #111 (line in Coconut source)
def mapM_(func: _coconut.typing.Callable[[T.Any], T.Any]) -> Consumer[T.Any, T.Never]:  #111 (line in Coconut source)
    """
    mapM_ :: Monad m => (a -> m ()) -> Consumer' a m r
    """  #114 (line in Coconut source)
    return _coconut_tail_call_of(_forEach)(lambda x: _Action(func(x)))  #115 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapM_)  #111 (line in Coconut source)


@_coconut_tco  #118 (line in Coconut source)
def toHandle(handle: Handle) -> Consumer[str, T.Never]:  #118 (line in Coconut source)
    """
    toHandle :: MonadIO m => Handle -> Consumer' String m r
    """  #121 (line in Coconut source)
    return _coconut_tail_call_of(_forEach)(lambda line: _Action(liftIO(hPutStrLn(handle, line))))  #122 (line in Coconut source)


#: stdoutLn :: MonadIO m => Consumer' String m r
if not TYPE_CHECKING: _coconut_lazy_annotate_def(toHandle)  #118 (line in Coconut source)


stdoutLn: Consumer[str, T.Never] = _forEach(lambda line: _Action(liftIO(putStrLn(line))))  #126 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #126 (line in Coconut source)


#: print :: (MonadIO m, Show a) => Consumer' a m r
print: Consumer[T.Any, T.Never] = _forEach(lambda x: _Action(liftIO(putStrLn(_show(x)))))  #130 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #130 (line in Coconut source)


#: stdoutLn' :: MonadIO m => Consumer' String m r
stdoutLn_ = stdoutLn  #134 (line in Coconut source)


#: drain :: Functor m => Consumer' a m r
drain: Consumer[T.Any, T.Never] = _forEach(lambda _: _Return(()))  #138 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #138 (line in Coconut source)


# Pipes:


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #144 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #144 (line in Coconut source)

@_coconut_tco  #147 (line in Coconut source)
def map(func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_0]) -> Pipe[_coconut_typevar_A_0, _coconut_typevar_B_0, T.Never]:  #144 (line in Coconut source)
    """
    map :: Functor m => (a -> b) -> Pipe a b m r
    """  #147 (line in Coconut source)
    return _coconut_tail_call_of(_forEach)(_coconut_base_compose(func, (yield_, 0, False)))  #148 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(map)  #144 (line in Coconut source)


@_coconut_tco  #151 (line in Coconut source)
def mapM(func: _coconut.typing.Callable[[T.Any], T.Any]) -> Pipe[T.Any, T.Any, T.Never]:  #151 (line in Coconut source)
    """
    mapM :: Monad m => (a -> m b) -> Pipe a b m r
    """  #154 (line in Coconut source)
    return _coconut_tail_call_of(_forEach)(lambda x: (bind)(_Action(func(x)), yield_))  #155 (line in Coconut source)


#: sequence :: Monad m => Pipe (m a) a m r
if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapM)  #151 (line in Coconut source)


sequence: Pipe[T.Any, T.Any, T.Never] = mapM(ident)  #159 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #159 (line in Coconut source)


@_coconut_tco  #162 (line in Coconut source)
def wither(func: _coconut.typing.Callable[[T.Any], T.Any]) -> Pipe[T.Any, T.Any, T.Never]:  #162 (line in Coconut source)
    """
    wither :: Monad m => (a -> m (Maybe b)) -> Pipe a b m r
    """  #165 (line in Coconut source)
    return _coconut_tail_call_of(_forEach)(lambda x: (bind)(_Action(func(x)), each))  #166 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(wither)  #162 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #169 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #169 (line in Coconut source)

@_coconut_tco  #172 (line in Coconut source)
def mapMaybe(func: _coconut.typing.Callable[[_coconut_typevar_A_1], Maybe[_coconut_typevar_B_1]]) -> Pipe[_coconut_typevar_A_1, _coconut_typevar_B_1, T.Never]:  #169 (line in Coconut source)
    """
    mapMaybe :: Functor m => (a -> Maybe b) -> Pipe a b m r
    """  #172 (line in Coconut source)
    return _coconut_tail_call_of(_forEach)(_coconut_base_compose(func, (each, 0, False)))  #173 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapMaybe)  #169 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #176 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #176 (line in Coconut source)

@_coconut_tco  #179 (line in Coconut source)
def mapFoldable(func: _coconut.typing.Callable[[_coconut_typevar_A_2], _coconut.typing.Iterable[_coconut_typevar_B_2]]) -> Pipe[_coconut_typevar_A_2, _coconut_typevar_B_2, T.Never]:  #176 (line in Coconut source)
    """
    mapFoldable :: (Functor m, Foldable t) => (a -> t b) -> Pipe a b m r
    """  #179 (line in Coconut source)
    return _coconut_tail_call_of(_forEach)(_coconut_base_compose(func, (each, 0, False)))  #180 (line in Coconut source)


#: concat :: (Functor m, Foldable f) => Pipe (f a) a m r
if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapFoldable)  #176 (line in Coconut source)


concat: Pipe[_coconut.typing.Iterable[T.Any], T.Any, T.Never] = _forEach(each)  #184 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #184 (line in Coconut source)


@_coconut_tco  #187 (line in Coconut source)
def loop(func: _coconut.typing.Callable[[T.Any], T.Any]) -> Pipe[T.Any, T.Any, T.Never]:  #187 (line in Coconut source)
    """
    loop :: Monad m => (a -> ListT m b) -> Pipe a b m r
    -- yields every result of func for each value
    """  #191 (line in Coconut source)
    return _coconut_tail_call_of(_forEach)(_coconut_base_compose(func, (every, 0, False)))  #192 (line in Coconut source)


#: seq :: Monad m => Pipe a a m r
#: -- forces each value before passing it on (which Python already has)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(loop)  #187 (line in Coconut source)


seq: Pipe[T.Any, T.Any, T.Never] = cat  #197 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #197 (line in Coconut source)


@_coconut_tco  #200 (line in Coconut source)
def generalize(p: Pipe[T.Any, T.Any, T.Any], x: T.Any) -> Proxy[T.Any, T.Any, T.Any]:  #200 (line in Coconut source)
    """
    generalize :: Monad m => Pipe a b m r -> x -> Proxy x a x b m r
    -- a bidirectional proxy that sends each value it's given (starting with
    --  x) upstream when p awaits
    """  #205 (line in Coconut source)
    return _coconut_tail_call_of((bind))(step(p), _coconut_partial(_generalize, x))  #206 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(generalize)  #200 (line in Coconut source)


if TYPE_CHECKING:  #209 (line in Coconut source)
    @_coconut_tco  #209 (line in Coconut source)
    def _generalize(x: T.Any, stepped: Stepped[T.Any, T.Any, T.Any]) -> Proxy[T.Any, T.Any, T.Any]:  #209 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #209 (line in Coconut source)
            if _coconut.isinstance(stepped, _coconut.unhandled_data_type(Finished, 1)[0] or Finished) or _coconut.isinstance(stepped, _coconut.unhandled_data_type(Awaited, 2)[0] or Awaited) or _coconut.isinstance(stepped, _coconut.unhandled_data_type(Yielded, 2)[0] or Yielded):  #209 (line in Coconut source)
                pass  #209 (line in Coconut source)
            else:  #209 (line in Coconut source)
                _coconut.match_must_be_total(stepped)  #209 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Finished, 'Finished', 1)  # type: _coconut_matched_fields  #211 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Awaited, 'Awaited', 2)  # type: _coconut_matched_fields  #212 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Yielded, 'Yielded', 2)  # type: _coconut_matched_fields  #213 (line in Coconut source)
        if _coconut.isinstance(stepped, Finished):  #211 (line in Coconut source)
            result = _coconut.data_fields_tuple(_coconut.fields_of(Finished)(stepped))[0]  #211 (line in Coconut source)
            return _Return(result)  #211 (line in Coconut source)
        if _coconut.isinstance(stepped, Awaited):  #212 (line in Coconut source)
            _coconut_case_resume_0 = _coconut.data_fields_tuple(_coconut.fields_of(Awaited)(stepped))[1]  #212 (line in Coconut source)
            return (bind)(request(x), (lambda y: generalize(_coconut_case_resume_0(y), x)))  #212 (line in Coconut source)
        if _coconut.isinstance(stepped, Yielded):  #213 (line in Coconut source)
            _coconut_case_y_0 = _coconut.data_fields_tuple(_coconut.fields_of(Yielded)(stepped))[0]  #213 (line in Coconut source)
            _coconut_case_resume_1 = _coconut.data_fields_tuple(_coconut.fields_of(Yielded)(stepped))[1]  #213 (line in Coconut source)
            return (bind)(respond(_coconut_case_y_0), (lambda x: generalize(_coconut_case_resume_1(()), x)))  #213 (line in Coconut source)


        raise _coconut.NotImplementedError  #209 (line in Coconut source)
else:  #209 (line in Coconut source)
    @_coconut_tco  #209 (line in Coconut source)
    @_coconut_match_params('2 x, stepped', {"x": 'T.Any', "stepped": 'Stepped[T.Any, T.Any, T.Any]', "return": 'Proxy[T.Any, T.Any, T.Any]'})  #209 (line in Coconut source)
    def _generalize(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #209 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #209 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #209 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #209 (line in Coconut source)
        if not _coconut_match_check_0:  #211 (line in Coconut source)
            if _coconut_match_args_len == 2:  #211 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1]  #211 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_3, Finished):  #211 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_fields(_coconut_match_temp_3, Finished, 'Finished', 1)  # type: _coconut_matched_fields  #211 (line in Coconut source)
                    if _coconut_match_temp_4 is not None:  #211 (line in Coconut source)
                        _coconut_match_set_name_result = _coconut_match_temp_4[0]  #211 (line in Coconut source)
                        if not _coconut_match_kwargs:  #211 (line in Coconut source)
                            _coconut_match_check_0 = True  #211 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_4 is None:  #211 (line in Coconut source)
                        _coconut_match_check_0 = None  #211 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_3, Finished, 'Finished', 1, ())  #211 (line in Coconut source)
            if _coconut_match_check_0:  #211 (line in Coconut source)
                result = _coconut_match_set_name_result  #211 (line in Coconut source)

                return _coconut_tail_call_of(_Return)(result)  #211 (line in Coconut source)

        if not _coconut_match_check_0:  #212 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  #212 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_args[0]  #212 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1]  #212 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_5, Awaited):  #212 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_fields(_coconut_match_temp_5, Awaited, 'Awaited', 2)  # type: _coconut_matched_fields  #212 (line in Coconut source)
                    if _coconut_match_temp_6 is not None:  #212 (line in Coconut source)
                        _coconut_match_set_name_resume = _coconut_match_temp_6[1]  #212 (line in Coconut source)
                        if not _coconut_match_kwargs:  #212 (line in Coconut source)
                            _coconut_match_check_0 = True  #212 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_6 is None:  #212 (line in Coconut source)
                        _coconut_match_check_0 = None  #212 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_5, Awaited, 'Awaited', 2, ())  #212 (line in Coconut source)
            if _coconut_match_check_0:  #212 (line in Coconut source)
                x = _coconut_match_set_name_x  #212 (line in Coconut source)
                resume = _coconut_match_set_name_resume  #212 (line in Coconut source)

                return _coconut_tail_call_of((bind))(request(x), (lambda y: generalize(resume(y), x)))  #212 (line in Coconut source)

        if not _coconut_match_check_0:  #213 (line in Coconut source)
            if _coconut_match_args_len == 2:  #213 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1]  #213 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_7, Yielded):  #213 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_fields(_coconut_match_temp_7, Yielded, 'Yielded', 2)  # type: _coconut_matched_fields  #213 (line in Coconut source)
                    if _coconut_match_temp_8 is not None:  #213 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_8[0]  #213 (line in Coconut source)
                        _coconut_match_set_name_resume = _coconut_match_temp_8[1]  #213 (line in Coconut source)
                        if not _coconut_match_kwargs:  #213 (line in Coconut source)
                            _coconut_match_check_0 = True  #213 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_8 is None:  #213 (line in Coconut source)
                        _coconut_match_check_0 = None  #213 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_7, Yielded, 'Yielded', 2, ())  #213 (line in Coconut source)
            if _coconut_match_check_0:  #213 (line in Coconut source)
                y = _coconut_match_set_name_y  #213 (line in Coconut source)
                resume = _coconut_match_set_name_resume  #213 (line in Coconut source)

                return _coconut_tail_call_of((bind))(respond(y), (lambda x: generalize(resume(()), x)))  #213 (line in Coconut source)



        if not _coconut_match_check_0:  #209 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _generalize', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #209 (line in Coconut source)




_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #216 (line in Coconut source)

@_coconut_tco  #219 (line in Coconut source)
def filter(pred: _coconut.typing.Callable[[_coconut_typevar_A_3], T.Any]) -> Pipe[_coconut_typevar_A_3, _coconut_typevar_A_3, T.Never]:  #216 (line in Coconut source)
    """
    filter :: Functor m => (a -> Bool) -> Pipe a a m r
    """  #219 (line in Coconut source)
    return _coconut_tail_call_of(_forEach)(lambda x: yield_(x) if pred(x) else _Return(()))  #220 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(filter)  #216 (line in Coconut source)


@_coconut_tco  #223 (line in Coconut source)
def filterM(pred: _coconut.typing.Callable[[T.Any], T.Any]) -> Pipe[T.Any, T.Any, T.Never]:  #223 (line in Coconut source)
    """
    filterM :: Monad m => (a -> m Bool) -> Pipe a a m r
    """  #226 (line in Coconut source)
    return _coconut_tail_call_of(_forEach)(lambda x: (bind)(_Action(pred(x)), (lambda keep: yield_(x) if keep else pure(()))))  #227 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(filterM)  #223 (line in Coconut source)


@_coconut_tco  #230 (line in Coconut source)
def take(n: int) -> Pipe[T.Any, T.Any, Unit]:  #230 (line in Coconut source)
    """
    take :: Functor m => Int -> Pipe a a m ()
    """  #233 (line in Coconut source)
    if n <= 0:  #234 (line in Coconut source)
        return _coconut_tail_call_of(_Return)(())  #234 (line in Coconut source)
    return _coconut_tail_call_of((bind))((bind)(await_, yield_), (lambda _: take(n - 1)))  #234 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(take)  #230 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #238 (line in Coconut source)

@do  #237 (line in Coconut source)
async def takewhile(pred: _coconut.typing.Callable[[_coconut_typevar_A_4], T.Any]) -> Pipe[_coconut_typevar_A_4, _coconut_typevar_A_4, Unit]:  #238 (line in Coconut source)
    """
    takeWhile :: Functor m => (a -> Bool) -> Pipe a a m ()
    """  #241 (line in Coconut source)
    x = await await_  #242 (line in Coconut source)
    if not pred(x):  #243 (line in Coconut source)
        return _Return(())  #244 (line in Coconut source)
    await yield_(x)  #245 (line in Coconut source)
    return takewhile(pred)  #246 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(takewhile)  #237 (line in Coconut source)


takeWhile = takewhile  #249 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #253 (line in Coconut source)

@do  #252 (line in Coconut source)
async def takeWhile_(pred: _coconut.typing.Callable[[_coconut_typevar_A_5], T.Any]) -> Pipe[_coconut_typevar_A_5, _coconut_typevar_A_5, _coconut_typevar_A_5]:  #253 (line in Coconut source)
    """
    takeWhile' :: Functor m => (a -> Bool) -> Pipe a a m a
    -- also returns the first element that fails pred
    """  #257 (line in Coconut source)
    x = await await_  #258 (line in Coconut source)
    if not pred(x):  #259 (line in Coconut source)
        return _Return(x)  #260 (line in Coconut source)
    await yield_(x)  #261 (line in Coconut source)
    return takeWhile_(pred)  #262 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(takeWhile_)  #252 (line in Coconut source)


@_coconut_tco  #265 (line in Coconut source)
def drop(n: int) -> Pipe[T.Any, T.Any, T.Never]:  #265 (line in Coconut source)
    """
    drop :: Functor m => Int -> Pipe a a m r
    """  #268 (line in Coconut source)
    if n <= 0:  #269 (line in Coconut source)
        return cat  #269 (line in Coconut source)
    return _coconut_tail_call_of((bind))(await_, (lambda _: drop(n - 1)))  #269 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(drop)  #265 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #273 (line in Coconut source)

@do  #272 (line in Coconut source)
async def dropwhile(pred: _coconut.typing.Callable[[_coconut_typevar_A_6], T.Any]) -> Pipe[_coconut_typevar_A_6, _coconut_typevar_A_6, T.Never]:  #273 (line in Coconut source)
    """
    dropWhile :: Functor m => (a -> Bool) -> Pipe a a m r
    """  #276 (line in Coconut source)
    x = await await_  #277 (line in Coconut source)
    if pred(x):  #278 (line in Coconut source)
        return dropwhile(pred)  #279 (line in Coconut source)
    await yield_(x)  #280 (line in Coconut source)
    return cat  #281 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(dropwhile)  #272 (line in Coconut source)


dropWhile = dropwhile  #284 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #288 (line in Coconut source)
_coconut_typevar_X_0 = _coconut.typing.TypeVar("_coconut_typevar_X_0", infer_variance=True)  #288 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #288 (line in Coconut source)

@do  #287 (line in Coconut source)
async def scan(  #288 (line in Coconut source)
    func: _coconut.typing.Callable[[_coconut_typevar_X_0, _coconut_typevar_A_7], _coconut_typevar_X_0],  #289 (line in Coconut source)
    begin: _coconut_typevar_X_0,  #290 (line in Coconut source)
    done: _coconut.typing.Callable[[_coconut_typevar_X_0], _coconut_typevar_B_3]  #291 (line in Coconut source)
    ) -> Pipe[_coconut_typevar_A_7, _coconut_typevar_B_3, T.Never]:  #292 (line in Coconut source)
    """
    scan :: Functor m => (x -> a -> x) -> x -> (x -> b) -> Pipe a b m r
    -- yields done(begin), and then the new state after each element
    """  #296 (line in Coconut source)
    await yield_(done(begin))  #297 (line in Coconut source)
    x = await await_  #298 (line in Coconut source)
    return scan(func, func(begin, x), done)  #299 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(scan)  #287 (line in Coconut source)


@do  #302 (line in Coconut source)
async def scanM(  #303 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any, T.Any], T.Any],  #304 (line in Coconut source)
    begin: T.Any,  #305 (line in Coconut source)
    done: _coconut.typing.Callable[[T.Any], T.Any]  #306 (line in Coconut source)
    ) -> Pipe[T.Any, T.Any, T.Never]:  #307 (line in Coconut source)
    """
    scanM :: Monad m => (x -> a -> m x) -> m x -> (x -> m b) -> Pipe a b m r
    """  #310 (line in Coconut source)
    acc = await _Action(begin)  #311 (line in Coconut source)
    await yield_(await _Action(done(acc)))  #312 (line in Coconut source)
    x = await await_  #313 (line in Coconut source)
    return scanM(func, func(acc, x), done)  #314 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(scanM)  #302 (line in Coconut source)


@_coconut_tco  #317 (line in Coconut source)
def findIndices(pred: _coconut.typing.Callable[[T.Any], T.Any]) -> Pipe[T.Any, int, T.Never]:  #317 (line in Coconut source)
    """
    findIndices :: Functor m => (a -> Bool) -> Pipe a Int m r
    """  #320 (line in Coconut source)
    return _coconut_tail_call_of(_findIndices)(pred, 0)  #321 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(findIndices)  #317 (line in Coconut source)


@do  #324 (line in Coconut source)
async def _findIndices(pred: _coconut.typing.Callable[[T.Any], T.Any], i: int) -> Pipe[T.Any, int, T.Never]:  #325 (line in Coconut source)
    if pred(await await_):  #326 (line in Coconut source)
        await yield_(i)  #327 (line in Coconut source)
    return _findIndices(pred, i + 1)  #328 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_findIndices)  #324 (line in Coconut source)


@_coconut_tco  #331 (line in Coconut source)
def elemIndices(x: T.Any) -> Pipe[T.Any, int, T.Never]:  #331 (line in Coconut source)
    """
    elemIndices :: (Functor m, Eq a) => a -> Pipe a Int m r
    """  #334 (line in Coconut source)
    return _coconut_tail_call_of(findIndices)((_coconut_complex_partial(_coconut.operator.eq, {1: x}, 2, ())))  #335 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(elemIndices)  #331 (line in Coconut source)


@_coconut_tco  #338 (line in Coconut source)
def chain(func: _coconut.typing.Callable[[T.Any], T.Any]) -> Pipe[T.Any, T.Any, T.Never]:  #338 (line in Coconut source)
    """
    chain :: Monad m => (a -> m ()) -> Pipe a a m r
    -- runs func on each element as it passes through
    """  #342 (line in Coconut source)
    return _coconut_tail_call_of(_forEach)(lambda x: (bind)(_Action(func(x)), (lambda _: yield_(x))))  #343 (line in Coconut source)


#: read :: (Functor m, Read a) => Pipe String a m r
#: (skips what doesn't parse)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(chain)  #338 (line in Coconut source)


read: Pipe[str, T.Any, T.Never] = mapMaybe(lambda s: readMaybe(s))  #348 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #348 (line in Coconut source)


#: show :: (Functor m, Show a) => Pipe a String m r
show: Pipe[T.Any, str, T.Never] = map(_show)  #352 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #352 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #355 (line in Coconut source)
_coconut_typevar_R_0 = _coconut.typing.TypeVar("_coconut_typevar_R_0", infer_variance=True)  #355 (line in Coconut source)

@_coconut_tco  #359 (line in Coconut source)
def tee(p: Consumer[_coconut_typevar_A_8, _coconut_typevar_R_0]) -> Pipe[_coconut_typevar_A_8, _coconut_typevar_A_8, _coconut_typevar_R_0]:  #355 (line in Coconut source)
    """
    tee :: Monad m => Consumer a m r -> Pipe a a m r
    -- passes on each element once p has dealt with it
    """  #359 (line in Coconut source)
    return _coconut_tail_call_of(_tee)(nothing, p)  #360 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tee)  #355 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #364 (line in Coconut source)
_coconut_typevar_R_1 = _coconut.typing.TypeVar("_coconut_typevar_R_1", infer_variance=True)  #364 (line in Coconut source)

@do  #363 (line in Coconut source)
async def _tee(pending: Maybe[_coconut_typevar_A_9], p: Consumer[_coconut_typevar_A_9, _coconut_typevar_R_1]) -> Pipe[_coconut_typevar_A_9, _coconut_typevar_A_9, _coconut_typevar_R_1]:  #364 (line in Coconut source)
    stepped = await step(p)  #365 (line in Coconut source)
    await each(pending)  #366 (line in Coconut source)
    _coconut_case_match_to_1 = stepped  #367 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #368 (line in Coconut source)
    if TYPE_CHECKING:  #368 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #368 (line in Coconut source)
        _coconut_match_set_name_r = _coconut_sentinel  #368 (line in Coconut source)
        r = _coconut_sentinel  #368 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Finished):  #368 (line in Coconut source)
        _coconut_match_temp_9 = _coconut_match_fields(_coconut_case_match_to_1, Finished, 'Finished', 1)  # type: _coconut_matched_fields  #368 (line in Coconut source)
        if _coconut_match_temp_9 is not None:  #368 (line in Coconut source)
            _coconut_match_set_name_r = _coconut_match_temp_9[0]  #368 (line in Coconut source)
            _coconut_case_match_check_1 = True  #368 (line in Coconut source)
    if _coconut_case_match_check_1:  #368 (line in Coconut source)
        r = _coconut_match_set_name_r  #368 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #368 (line in Coconut source)
        return _Return(r)  #369 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #370 (line in Coconut source)
        if TYPE_CHECKING:  #370 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #370 (line in Coconut source)
            _coconut_match_set_name_resume = _coconut_sentinel  #370 (line in Coconut source)
            resume = _coconut_sentinel  #370 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Awaited):  #370 (line in Coconut source)
            _coconut_match_temp_10 = _coconut_match_fields(_coconut_case_match_to_1, Awaited, 'Awaited', 2)  # type: _coconut_matched_fields  #370 (line in Coconut source)
            if _coconut_match_temp_10 is not None:  #370 (line in Coconut source)
                _coconut_match_set_name_resume = _coconut_match_temp_10[1]  #370 (line in Coconut source)
                _coconut_case_match_check_1 = True  #370 (line in Coconut source)
        if _coconut_case_match_check_1:  #370 (line in Coconut source)
            resume = _coconut_match_set_name_resume  #370 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #370 (line in Coconut source)
            x = await await_  #371 (line in Coconut source)
            return _tee(Just(x), resume(x))  #372 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #373 (line in Coconut source)
        if TYPE_CHECKING:  #373 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #373 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Yielded):  #373 (line in Coconut source)
            _coconut_match_temp_11 = _coconut_match_fields(_coconut_case_match_to_1, Yielded, 'Yielded', 0, star=True)  #373 (line in Coconut source)
            if _coconut_match_temp_11 is not None:  #373 (line in Coconut source)
                _coconut_case_match_check_1 = True  #373 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #373 (line in Coconut source)
            raise TypeError("Pipes.Prelude.tee: the consumer yields")  #374 (line in Coconut source)


    # Zips:


    if _coconut_case_match_check_1 is False:  #367 (line in Coconut source)
        if TYPE_CHECKING:  #367 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #367 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Finished, 1)[0] or Finished) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Awaited, 2)[0] or Awaited) or _coconut.isinstance(_coconut_case_match_to_1, Yielded):  #367 (line in Coconut source)
                _coconut.match_already_handled()  #367 (line in Coconut source)
            else:  #367 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_1)  #367 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #367 (line in Coconut source)
            assert not _coconut.isinstance(stepped, (_coconut.unhandled_data_type(Finished, 1)[0] or Finished, _coconut.unhandled_data_type(Awaited, 2)[0] or Awaited, Yielded))  #367 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_tee)  #363 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #381 (line in Coconut source)
_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #381 (line in Coconut source)
_coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", infer_variance=True)  #381 (line in Coconut source)
_coconut_typevar_R_2 = _coconut.typing.TypeVar("_coconut_typevar_R_2", infer_variance=True)  #381 (line in Coconut source)

@do  #380 (line in Coconut source)
async def zipWith(  #381 (line in Coconut source)
    func: _coconut.typing.Callable[[_coconut_typevar_A_10, _coconut_typevar_B_4], _coconut_typevar_C_0],  #382 (line in Coconut source)
    xs: Producer[_coconut_typevar_A_10, _coconut_typevar_R_2],  #383 (line in Coconut source)
    ys: Producer[_coconut_typevar_B_4, _coconut_typevar_R_2]  #384 (line in Coconut source)
    ) -> Producer[_coconut_typevar_C_0, _coconut_typevar_R_2]:  #385 (line in Coconut source)
    """
    zipWith :: Monad m => (a -> b -> c) -> Producer a m r -> Producer b m r -> Producer c m r
    """  #388 (line in Coconut source)
    _coconut_case_match_to_2 = await _next(xs)  #389 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #390 (line in Coconut source)
    if TYPE_CHECKING:  #390 (line in Coconut source)
        _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #390 (line in Coconut source)
        _coconut_match_set_name_r = _coconut_sentinel  #390 (line in Coconut source)
        r = _coconut_sentinel  #390 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_2, Left):  #390 (line in Coconut source)
        _coconut_match_temp_12 = _coconut_match_fields(_coconut_case_match_to_2, Left, 'Left', 1)  # type: _coconut_matched_fields  #390 (line in Coconut source)
        if _coconut_match_temp_12 is not None:  #390 (line in Coconut source)
            _coconut_match_set_name_r = _coconut_match_temp_12[0]  #390 (line in Coconut source)
            _coconut_case_match_check_2 = True  #390 (line in Coconut source)
    if _coconut_case_match_check_2:  #390 (line in Coconut source)
        r = _coconut_match_set_name_r  #390 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #390 (line in Coconut source)
        return _Return(r)  #391 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #392 (line in Coconut source)
        if TYPE_CHECKING:  #392 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #392 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #392 (line in Coconut source)
            _coconut_match_set_name_more_xs = _coconut_sentinel  #392 (line in Coconut source)
            x = _coconut_sentinel  #392 (line in Coconut source)
            more_xs = _coconut_sentinel  #392 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, Right):  #392 (line in Coconut source)
            _coconut_match_temp_13 = _coconut_match_fields(_coconut_case_match_to_2, Right, 'Right', 1)  # type: _coconut_matched_fields  #392 (line in Coconut source)
            if _coconut_match_temp_13 is not None:  #392 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_temp_13[0]  #392 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_14, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_14, _coconut.list) or _coconut.isinstance(_coconut_match_temp_14, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_14) == 2):  #392 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_14[0]  #392 (line in Coconut source)
                    _coconut_match_set_name_more_xs = _coconut_match_temp_14[1]  #392 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #392 (line in Coconut source)
        if _coconut_case_match_check_2:  #392 (line in Coconut source)
            x = _coconut_match_set_name_x  #392 (line in Coconut source)
            more_xs = _coconut_match_set_name_more_xs  #392 (line in Coconut source)
        if _coconut_case_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_14, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_14, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_14, _coconut.str_like_types)):  #392 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case Right((x, more_xs))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #392 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #392 (line in Coconut source)
            _coconut_case_match_to_3 = await _next(ys)  #393 (line in Coconut source)
            _coconut_case_match_check_3 = False  # type: _coconut.bool  #394 (line in Coconut source)
            if TYPE_CHECKING:  #394 (line in Coconut source)
                _coconut_case_match_to_3_orig = _coconut_case_match_to_3  #394 (line in Coconut source)
                _coconut_match_set_name_r2 = _coconut_sentinel  #394 (line in Coconut source)
                r2 = _coconut_sentinel  #394 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_3, Left):  #394 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_fields(_coconut_case_match_to_3, Left, 'Left', 1)  # type: _coconut_matched_fields  #394 (line in Coconut source)
                if _coconut_match_temp_15 is not None:  #394 (line in Coconut source)
                    _coconut_match_set_name_r2 = _coconut_match_temp_15[0]  #394 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #394 (line in Coconut source)
            if _coconut_case_match_check_3:  #394 (line in Coconut source)
                r2 = _coconut_match_set_name_r2  #394 (line in Coconut source)
            if _coconut_case_match_check_3 is True:  #394 (line in Coconut source)
                return _Return(r2)  #395 (line in Coconut source)
            if _coconut_case_match_check_3 is False:  #396 (line in Coconut source)
                if TYPE_CHECKING:  #396 (line in Coconut source)
                    _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #396 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_sentinel  #396 (line in Coconut source)
                    _coconut_match_set_name_more_ys = _coconut_sentinel  #396 (line in Coconut source)
                    y = _coconut_sentinel  #396 (line in Coconut source)
                    more_ys = _coconut_sentinel  #396 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_3, Right):  #396 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_fields(_coconut_case_match_to_3, Right, 'Right', 1)  # type: _coconut_matched_fields  #396 (line in Coconut source)
                    if _coconut_match_temp_16 is not None:  #396 (line in Coconut source)
                        _coconut_match_temp_17 = _coconut_match_temp_16[0]  #396 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_17, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_17, _coconut.list) or _coconut.isinstance(_coconut_match_temp_17, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_17) == 2):  #396 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_17[0]  #396 (line in Coconut source)
                            _coconut_match_set_name_more_ys = _coconut_match_temp_17[1]  #396 (line in Coconut source)
                            _coconut_case_match_check_3 = True  #396 (line in Coconut source)
                if _coconut_case_match_check_3:  #396 (line in Coconut source)
                    y = _coconut_match_set_name_y  #396 (line in Coconut source)
                    more_ys = _coconut_match_set_name_more_ys  #396 (line in Coconut source)
                if _coconut_case_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_17, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_17, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_17, _coconut.str_like_types)):  #396 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case Right((y, more_ys))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #396 (line in Coconut source)
                if _coconut_case_match_check_3 is True:  #396 (line in Coconut source)
                    await yield_(func(x, y))  #397 (line in Coconut source)
                    return zipWith(func, more_xs, more_ys)  #398 (line in Coconut source)


            if _coconut_case_match_check_3 is False:  #393 (line in Coconut source)
                if TYPE_CHECKING:  #393 (line in Coconut source)
                    _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #393 (line in Coconut source)
                    if _coconut.isinstance(_coconut_case_match_to_3, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #393 (line in Coconut source)
                        _coconut.match_already_handled()  #393 (line in Coconut source)
                    elif _coconut.isinstance(_coconut_case_match_to_3, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #393 (line in Coconut source)
                        _coconut.match_unhandled(_coconut_case_match_to_3)  #393 (line in Coconut source)
                        _coconut_exhaustiveness_field_1 = _coconut.data_fields_tuple(_coconut.fields_of(Right)(_coconut_case_match_to_3))[0]  #393 (line in Coconut source)
                        if _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.tuple) and _coconut.len(_coconut_exhaustiveness_field_1) == 2:  #393 (line in Coconut source)
                            _coconut.match_already_handled()  #393 (line in Coconut source)
                        else:  #393 (line in Coconut source)
                            _coconut.match_must_be_total(_coconut.tuple_leftover(_coconut_exhaustiveness_field_1, _coconut_exhaustiveness_field_1 if not _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #393 (line in Coconut source)
                            _coconut.match_unhandled(_coconut_exhaustiveness_field_1)  #393 (line in Coconut source)
                    else:  #393 (line in Coconut source)
                        _coconut.match_must_be_total(_coconut_case_match_to_3)  #393 (line in Coconut source)
                        _coconut.match_unhandled(_coconut_case_match_to_3)  #393 (line in Coconut source)

        else:  #389 (line in Coconut source)
            if TYPE_CHECKING:  #389 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #389 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #389 (line in Coconut source)
                    _coconut.match_already_handled()  #389 (line in Coconut source)
                elif _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #389 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_2)  #389 (line in Coconut source)
                    _coconut_exhaustiveness_field_2 = _coconut.data_fields_tuple(_coconut.fields_of(Right)(_coconut_case_match_to_2))[0]  #389 (line in Coconut source)
                    if _coconut.isinstance(_coconut_exhaustiveness_field_2, _coconut.tuple) and _coconut.len(_coconut_exhaustiveness_field_2) == 2:  #389 (line in Coconut source)
                        _coconut.match_already_handled()  #389 (line in Coconut source)
                    else:  #389 (line in Coconut source)
                        _coconut.match_must_be_total(_coconut.tuple_leftover(_coconut_exhaustiveness_field_2, _coconut_exhaustiveness_field_2 if not _coconut.isinstance(_coconut_exhaustiveness_field_2, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #389 (line in Coconut source)
                        _coconut.match_unhandled(_coconut_exhaustiveness_field_2)  #389 (line in Coconut source)
                else:  #389 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_2)  #389 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_2)  #389 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zipWith)  #380 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #401 (line in Coconut source)
_coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #401 (line in Coconut source)
_coconut_typevar_R_3 = _coconut.typing.TypeVar("_coconut_typevar_R_3", infer_variance=True)  #401 (line in Coconut source)

@_coconut_tco  #404 (line in Coconut source)
def zip(xs: Producer[_coconut_typevar_A_11, _coconut_typevar_R_3], ys: Producer[_coconut_typevar_B_5, _coconut_typevar_R_3]) -> Producer[(_coconut.typing.Tuple[_coconut_typevar_A_11, _coconut_typevar_B_5]), _coconut_typevar_R_3]:  #401 (line in Coconut source)
    """
    zip :: Monad m => Producer a m r -> Producer b m r -> Producer (a, b) m r
    """  #404 (line in Coconut source)
    return _coconut_tail_call_of(zipWith)((_coconut_comma_op), xs, ys)  #405 (line in Coconut source)


# Folds:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zip)  #401 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #411 (line in Coconut source)
_coconut_typevar_X_1 = _coconut.typing.TypeVar("_coconut_typevar_X_1", infer_variance=True)  #411 (line in Coconut source)
_coconut_typevar_B_6 = _coconut.typing.TypeVar("_coconut_typevar_B_6", infer_variance=True)  #411 (line in Coconut source)

@_coconut_tco  #419 (line in Coconut source)
def fold_(  #411 (line in Coconut source)
    func: _coconut.typing.Callable[[_coconut_typevar_X_1, _coconut_typevar_A_12], _coconut_typevar_X_1],  #412 (line in Coconut source)
    begin: _coconut_typevar_X_1,  #413 (line in Coconut source)
    done: _coconut.typing.Callable[[_coconut_typevar_X_1], _coconut_typevar_B_6],  #414 (line in Coconut source)
    p: Producer[_coconut_typevar_A_12, T.Any]  #415 (line in Coconut source)
    ) -> T.Any:  #416 (line in Coconut source)
    """
    fold' :: Monad m => (x -> a -> x) -> x -> (x -> b) -> Producer a m r -> m (b, r)
    """  #419 (line in Coconut source)
    @_coconut_tco  #420 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #420 (line in Coconut source)
    def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #420 (line in Coconut source)
        if TYPE_CHECKING:  #420 (line in Coconut source)
            _coconut_match_set_name_acc = _coconut_sentinel  #420 (line in Coconut source)
            _coconut_match_set_name_r = _coconut_sentinel  #420 (line in Coconut source)
            acc = _coconut_sentinel  #420 (line in Coconut source)
            r = _coconut_sentinel  #420 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #421 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #420 (line in Coconut source)
        if not (_coconut_match_args_len == 1):  #420 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((acc, r))', _coconut_match_args, _coconut_match_kwargs)  #420 (line in Coconut source)
        _coconut_match_temp_18 = _coconut_match_args[0]  #420 (line in Coconut source)
        if not (((_coconut.isinstance(_coconut_match_temp_18, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_18, _coconut.list) or _coconut.isinstance(_coconut_match_temp_18, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_18) == 2)):  #420 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((acc, r))', _coconut_match_args, _coconut_match_kwargs)  #420 (line in Coconut source)
        _coconut_match_set_name_acc = _coconut_match_temp_18[0]  #420 (line in Coconut source)
        _coconut_match_set_name_r = _coconut_match_temp_18[1]  #420 (line in Coconut source)
        if _coconut_match_kwargs:  #420 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((acc, r))', _coconut_match_args, _coconut_match_kwargs)  #420 (line in Coconut source)
        acc = _coconut_match_set_name_acc  #420 (line in Coconut source)
        r = _coconut_match_set_name_r  #420 (line in Coconut source)
        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_18, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_18, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_18, _coconut.str_like_types)):  #420 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((acc, r))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #420 (line in Coconut source)
        return _coconut_tail_call_of(pure)((done(acc), r))  #421 (line in Coconut source)

    return _coconut_tail_call_of(runEffect)(  #420 (line in Coconut source)
        (bind)  #421 (line in Coconut source)
        (  #420 (line in Coconut source)
        _Under(p, _Fold(func, begin)), (_coconut_lambda_0)))  #421 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fold_)  #411 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #425 (line in Coconut source)
_coconut_typevar_X_2 = _coconut.typing.TypeVar("_coconut_typevar_X_2", infer_variance=True)  #425 (line in Coconut source)
_coconut_typevar_B_7 = _coconut.typing.TypeVar("_coconut_typevar_B_7", infer_variance=True)  #425 (line in Coconut source)

@_coconut_tco  #433 (line in Coconut source)
def fold(  #425 (line in Coconut source)
    func: _coconut.typing.Callable[[_coconut_typevar_X_2, _coconut_typevar_A_13], _coconut_typevar_X_2],  #426 (line in Coconut source)
    begin: _coconut_typevar_X_2,  #427 (line in Coconut source)
    done: _coconut.typing.Callable[[_coconut_typevar_X_2], _coconut_typevar_B_7],  #428 (line in Coconut source)
    p: Producer[_coconut_typevar_A_13, T.Any]  #429 (line in Coconut source)
    ) -> T.Any:  #430 (line in Coconut source)
    """
    fold :: Monad m => (x -> a -> x) -> x -> (x -> b) -> Producer a m () -> m b
    """  #433 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(_coconut.operator.itemgetter((0)), fold_(func, begin, done, p))  #434 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fold)  #425 (line in Coconut source)


@_coconut_tco  #437 (line in Coconut source)
def foldM_(  #437 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any, T.Any], T.Any],  #438 (line in Coconut source)
    begin: T.Any,  #439 (line in Coconut source)
    done: _coconut.typing.Callable[[T.Any], T.Any],  #440 (line in Coconut source)
    p: Producer[T.Any, T.Any]  #441 (line in Coconut source)
    ) -> T.Any:  #442 (line in Coconut source)
    """
    foldM' :: Monad m => (x -> a -> m x) -> m x -> (x -> m b) -> Producer a m r -> m (b, r)
    """  #445 (line in Coconut source)
    @_coconut_tco  #446 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #446 (line in Coconut source)
    def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #446 (line in Coconut source)
        if TYPE_CHECKING:  #446 (line in Coconut source)
            _coconut_match_set_name_acc = _coconut_sentinel  #446 (line in Coconut source)
            _coconut_match_set_name_r = _coconut_sentinel  #446 (line in Coconut source)
            acc = _coconut_sentinel  #446 (line in Coconut source)
            r = _coconut_sentinel  #446 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #449 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #446 (line in Coconut source)
        if not (_coconut_match_args_len == 1):  #446 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((acc, r))', _coconut_match_args, _coconut_match_kwargs)  #446 (line in Coconut source)
        _coconut_match_temp_19 = _coconut_match_args[0]  #446 (line in Coconut source)
        if not (((_coconut.isinstance(_coconut_match_temp_19, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_19, _coconut.list) or _coconut.isinstance(_coconut_match_temp_19, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_19) == 2)):  #446 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((acc, r))', _coconut_match_args, _coconut_match_kwargs)  #446 (line in Coconut source)
        _coconut_match_set_name_acc = _coconut_match_temp_19[0]  #446 (line in Coconut source)
        _coconut_match_set_name_r = _coconut_match_temp_19[1]  #446 (line in Coconut source)
        if _coconut_match_kwargs:  #446 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((acc, r))', _coconut_match_args, _coconut_match_kwargs)  #446 (line in Coconut source)
        acc = _coconut_match_set_name_acc  #446 (line in Coconut source)
        r = _coconut_match_set_name_r  #446 (line in Coconut source)
        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_19, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_19, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_19, _coconut.str_like_types)):  #446 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((acc, r))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #446 (line in Coconut source)
        return _coconut_tail_call_of((bind))(_Action(done(acc)), (lambda b: pure((b, r))))  #449 (line in Coconut source)

    return _coconut_tail_call_of(runEffect)((bind)((bind)(  #446 (line in Coconut source)
        _Action(begin),  #447 (line in Coconut source)
        (lambda acc: _Under(p, _FoldM(func, acc)))), (_coconut_lambda_1)))  #448 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldM_)  #437 (line in Coconut source)


@_coconut_tco  #453 (line in Coconut source)
def foldM(  #453 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any, T.Any], T.Any],  #454 (line in Coconut source)
    begin: T.Any,  #455 (line in Coconut source)
    done: _coconut.typing.Callable[[T.Any], T.Any],  #456 (line in Coconut source)
    p: Producer[T.Any, T.Any]  #457 (line in Coconut source)
    ) -> T.Any:  #458 (line in Coconut source)
    """
    foldM :: Monad m => (x -> a -> m x) -> m x -> (x -> m b) -> Producer a m () -> m b
    """  #461 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(_coconut.operator.itemgetter((0)), foldM_(func, begin, done, p))  #462 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldM)  #453 (line in Coconut source)


@_coconut_tco  #465 (line in Coconut source)
def toListM(p: Producer[T.Any, T.Any]) -> T.Any:  #465 (line in Coconut source)
    """
    toListM :: Monad m => Producer a m () -> m [a]
    """  #468 (line in Coconut source)
    return _coconut_tail_call_of(fold)(_cons, None, _reversed, p)  #469 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toListM)  #465 (line in Coconut source)


@_coconut_tco  #472 (line in Coconut source)
def toListM_(p: Producer[T.Any, T.Any]) -> T.Any:  #472 (line in Coconut source)
    """
    toListM' :: Monad m => Producer a m r -> m ([a], r)
    """  #475 (line in Coconut source)
    return _coconut_tail_call_of(fold_)(_cons, None, _reversed, p)  #476 (line in Coconut source)


# toListM accumulates (last, (second to last, ... None)), so that it takes
#  linear time without mutating anything


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toListM_)  #472 (line in Coconut source)


def _cons(acc: T.Any, x: T.Any) -> T.Any:  #483 (line in Coconut source)
    return (x, acc)  #483 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_cons)  #483 (line in Coconut source)


def _reversed(acc: T.Any) -> T.List[T.Any]:  #486 (line in Coconut source)
    return ((list)((unfold)(lambda cell: cell, acc)))[::-1]  #487 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_reversed)  #486 (line in Coconut source)


_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #490 (line in Coconut source)

@_coconut_tco  #495 (line in Coconut source)
def toList(p: Producer[_coconut_typevar_A_14, T.Any]) -> _coconut.typing.Iterable[_coconut_typevar_A_14]:  #490 (line in Coconut source)
    """
    toList :: Producer a Identity () -> [a]
    -- the values of a producer without effects, lazily, so
    --  toList(p)$[:n] works for an infinite p
    """  #495 (line in Coconut source)
    return _coconut_tail_call_of(unfold)(_uncons, p)  #496 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toList)  #490 (line in Coconut source)


def _uncons(p: T.Any) -> _coconut.typing.Optional[(_coconut.typing.Tuple[T.Any, T.Any])]:  #499 (line in Coconut source)
    _coconut_match_to_0 = runEffect(step(p))  #500 (line in Coconut source)
    _coconut_match_check_1 = False  #500 (line in Coconut source)
    if TYPE_CHECKING:  #500 (line in Coconut source)
        _coconut_match_set_name_stepped = _coconut_sentinel  #500 (line in Coconut source)
        stepped = _coconut_sentinel  #500 (line in Coconut source)
    if _coconut.isinstance(_coconut_match_to_0, Pure):  #500 (line in Coconut source)
        _coconut_match_temp_20 = _coconut_match_fields(_coconut_match_to_0, Pure, 'Pure', 1)  # type: _coconut_matched_fields  #500 (line in Coconut source)
        if _coconut_match_temp_20 is not None:  #500 (line in Coconut source)
            _coconut_match_set_name_stepped = _coconut_match_temp_20[0]  #500 (line in Coconut source)
            _coconut_match_check_1 = True  #500 (line in Coconut source)
    if _coconut_match_check_1:  #500 (line in Coconut source)
        stepped = _coconut_match_set_name_stepped  #500 (line in Coconut source)
    if _coconut_match_check_1:  #500 (line in Coconut source)
        return (stepped.x, stepped.resume(())) if (isinstance)(stepped, Yielded) else None  #501 (line in Coconut source)
    raise TypeError("Pipes.Prelude.toList: the producer has effects (use toListM)")  #502 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_uncons)  #499 (line in Coconut source)


@_coconut_tco  #505 (line in Coconut source)
def head(p: Producer[T.Any, T.Any]) -> T.Any:  #505 (line in Coconut source)
    """
    head :: Monad m => Producer a m () -> m (Maybe a)
    """  #508 (line in Coconut source)
    return _coconut_tail_call_of(runEffect)(  #509 (line in Coconut source)
        (bind)  #511 (line in Coconut source)
        (  #509 (line in Coconut source)
        step(p),  #510 (line in Coconut source)
            (lambda stepped: pure(Just(stepped.x) if (isinstance)(stepped, Yielded) else nothing))))  #512 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(head)  #505 (line in Coconut source)


@_coconut_tco  #517 (line in Coconut source)
def last(p: Producer[T.Any, T.Any]) -> T.Any:  #517 (line in Coconut source)
    """
    last :: Monad m => Producer a m () -> m (Maybe a)
    """  #520 (line in Coconut source)
    return _coconut_tail_call_of(fold)(_coconut_lambda_partial(_pick, lambda _, x: x), nothing, ident, p)  #521 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(last)  #517 (line in Coconut source)


@_coconut_tco  #524 (line in Coconut source)
def find(pred: _coconut.typing.Callable[[T.Any], T.Any], p: Producer[T.Any, T.Any]) -> T.Any:  #524 (line in Coconut source)
    """
    find :: Monad m => (a -> Bool) -> Producer a m () -> m (Maybe a)
    -- stops at the first match, as do findIndex, any, all, elem, and null
    """  #528 (line in Coconut source)
    return _coconut_tail_call_of(head)(connect(p, filter(pred)))  #529 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(find)  #524 (line in Coconut source)


@_coconut_tco  #532 (line in Coconut source)
def findIndex(pred: _coconut.typing.Callable[[T.Any], T.Any], p: Producer[T.Any, T.Any]) -> T.Any:  #532 (line in Coconut source)
    """
    findIndex :: Monad m => (a -> Bool) -> Producer a m () -> m (Maybe Int)
    """  #535 (line in Coconut source)
    return _coconut_tail_call_of(head)(connect(p, findIndices(pred)))  #536 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(findIndex)  #532 (line in Coconut source)


@_coconut_tco  #539 (line in Coconut source)
def index(n: int, p: Producer[T.Any, T.Any]) -> T.Any:  #539 (line in Coconut source)
    """
    index :: Monad m => Int -> Producer a m () -> m (Maybe a)
    """  #542 (line in Coconut source)
    return _coconut_tail_call_of(head)(connect(p, drop(n)))  #543 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(index)  #539 (line in Coconut source)


@_coconut_tco  #546 (line in Coconut source)
def null(p: Producer[T.Any, T.Any]) -> T.Any:  #546 (line in Coconut source)
    """
    null :: Monad m => Producer a m () -> m Bool
    """  #549 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(lambda m: m == nothing, head(p))  #550 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(null)  #546 (line in Coconut source)


@_coconut_tco  #553 (line in Coconut source)
def any(pred: _coconut.typing.Callable[[T.Any], T.Any], p: Producer[T.Any, T.Any]) -> T.Any:  #553 (line in Coconut source)
    """
    any :: Monad m => (a -> Bool) -> Producer a m () -> m Bool
    """  #556 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(lambda m: (isinstance)(m, Just), find(pred, p))  #557 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(any)  #553 (line in Coconut source)


@_coconut_tco  #560 (line in Coconut source)
def all(pred: _coconut.typing.Callable[[T.Any], T.Any], p: Producer[T.Any, T.Any]) -> T.Any:  #560 (line in Coconut source)
    """
    all :: Monad m => (a -> Bool) -> Producer a m () -> m Bool
    """  #563 (line in Coconut source)
    return _coconut_tail_call_of(null)(connect(p, filter(lambda x: not pred(x))))  #564 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(all)  #560 (line in Coconut source)


@_coconut_tco  #567 (line in Coconut source)
def and_(p: Producer[T.Any, T.Any]) -> T.Any:  #567 (line in Coconut source)
    """
    and :: Monad m => Producer Bool m () -> m Bool
    """  #570 (line in Coconut source)
    return _coconut_tail_call_of(all)(ident, p)  #571 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(and_)  #567 (line in Coconut source)


@_coconut_tco  #574 (line in Coconut source)
def or_(p: Producer[T.Any, T.Any]) -> T.Any:  #574 (line in Coconut source)
    """
    or :: Monad m => Producer Bool m () -> m Bool
    """  #577 (line in Coconut source)
    return _coconut_tail_call_of(any)(ident, p)  #578 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(or_)  #574 (line in Coconut source)


@_coconut_tco  #581 (line in Coconut source)
def elem(x: T.Any, p: Producer[T.Any, T.Any]) -> T.Any:  #581 (line in Coconut source)
    """
    elem :: (Monad m, Eq a) => a -> Producer a m () -> m Bool
    """  #584 (line in Coconut source)
    return _coconut_tail_call_of(any)((_coconut_complex_partial(_coconut.operator.eq, {1: x}, 2, ())), p)  #585 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(elem)  #581 (line in Coconut source)


@_coconut_tco  #588 (line in Coconut source)
def notElem(x: T.Any, p: Producer[T.Any, T.Any]) -> T.Any:  #588 (line in Coconut source)
    """
    notElem :: (Monad m, Eq a) => a -> Producer a m () -> m Bool
    """  #591 (line in Coconut source)
    return _coconut_tail_call_of(all)((_coconut_complex_partial(_coconut.operator.ne, {1: x}, 2, ())), p)  #592 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(notElem)  #588 (line in Coconut source)


@_coconut_tco  #595 (line in Coconut source)
def length(p: Producer[T.Any, T.Any]) -> T.Any:  #595 (line in Coconut source)
    """
    length :: Monad m => Producer a m () -> m Int
    """  #598 (line in Coconut source)
    return _coconut_tail_call_of(fold)(lambda n, _: n + 1, 0, ident, p)  #599 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(length)  #595 (line in Coconut source)


@_coconut_tco  #602 (line in Coconut source)
def sum(p: Producer[T.Any, T.Any]) -> T.Any:  #602 (line in Coconut source)
    """
    sum :: (Monad m, Num a) => Producer a m () -> m a
    """  #605 (line in Coconut source)
    return _coconut_tail_call_of(fold)((_coconut.operator.add), 0, ident, p)  #606 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sum)  #602 (line in Coconut source)


@_coconut_tco  #609 (line in Coconut source)
def product(p: Producer[T.Any, T.Any]) -> T.Any:  #609 (line in Coconut source)
    """
    product :: (Monad m, Num a) => Producer a m () -> m a
    """  #612 (line in Coconut source)
    return _coconut_tail_call_of(fold)((_coconut.operator.mul), 1, ident, p)  #613 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(product)  #609 (line in Coconut source)


@_coconut_tco  #616 (line in Coconut source)
def maximum(p: Producer[T.Any, T.Any]) -> T.Any:  #616 (line in Coconut source)
    """
    maximum :: (Monad m, Ord a) => Producer a m () -> m (Maybe a)
    """  #619 (line in Coconut source)
    return _coconut_tail_call_of(fold)(_coconut_partial(_pick, max), nothing, ident, p)  #620 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maximum)  #616 (line in Coconut source)


@_coconut_tco  #623 (line in Coconut source)
def minimum(p: Producer[T.Any, T.Any]) -> T.Any:  #623 (line in Coconut source)
    """
    minimum :: (Monad m, Ord a) => Producer a m () -> m (Maybe a)
    """  #626 (line in Coconut source)
    return _coconut_tail_call_of(fold)(_coconut_partial(_pick, min), nothing, ident, p)  #627 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(minimum)  #623 (line in Coconut source)


if TYPE_CHECKING:  #630 (line in Coconut source)
    @_coconut_tco  #630 (line in Coconut source)
    def _pick(choose: _coconut.typing.Callable[[T.Any, T.Any], T.Any], acc: Maybe[T.Any], x: T.Any) -> Maybe[T.Any]:  #630 (line in Coconut source)

        _coconut_case_fields_3 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #632 (line in Coconut source)
        if _coconut.isinstance(acc, Just):  #632 (line in Coconut source)
            best = _coconut.data_fields_tuple(_coconut.fields_of(Just)(acc))[0]  #632 (line in Coconut source)
            return Just(choose(best, x))  #632 (line in Coconut source)
        return Just(x)  #633 (line in Coconut source)


else:  #630 (line in Coconut source)
    @_coconut_tco  #630 (line in Coconut source)
    @_coconut_match_params('2 choose, acc, x', {"choose": '_coconut.typing.Callable[[T.Any, T.Any], T.Any]', "acc": 'Maybe[T.Any]', "x": 'T.Any', "return": 'Maybe[T.Any]'})  #630 (line in Coconut source)
    def _pick(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #630 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #630 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #630 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #630 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #630 (line in Coconut source)
        if not _coconut_match_check_2:  #632 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #632 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("choose" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #632 (line in Coconut source)
                _coconut_match_set_name_choose = _coconut_match_args[0]  #632 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[1]  #632 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #632 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_21, Just):  #632 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_fields(_coconut_match_temp_21, Just, 'Just', 1)  # type: _coconut_matched_fields  #632 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_22  #632 (line in Coconut source)
                    if _coconut_match_temp_23 is not None:  #632 (line in Coconut source)
                        _coconut_match_set_name_best = _coconut_match_temp_23[0]  #632 (line in Coconut source)
                        if not _coconut_match_kwargs:  #632 (line in Coconut source)
                            _coconut_match_check_2 = True  #632 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_23 is None:  #632 (line in Coconut source)
                        _coconut_match_check_2 = None  #632 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_21, Just, 'Just', 1, ())  #632 (line in Coconut source)
            if _coconut_match_check_2:  #632 (line in Coconut source)
                choose = _coconut_match_set_name_choose  #632 (line in Coconut source)
                best = _coconut_match_set_name_best  #632 (line in Coconut source)
                x = _coconut_match_set_name_x  #632 (line in Coconut source)

                return _coconut_tail_call_of(Just)(choose(best, x))  #632 (line in Coconut source)

        if not _coconut_match_check_2:  #633 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #633 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #633 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #633 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_24  #633 (line in Coconut source)
                if not _coconut_match_kwargs:  #633 (line in Coconut source)
                    _coconut_match_check_2 = True  #633 (line in Coconut source)
            if _coconut_match_check_2:  #633 (line in Coconut source)
                x = _coconut_match_set_name_x  #633 (line in Coconut source)

                return _coconut_tail_call_of(Just)(x)  #633 (line in Coconut source)



        if not _coconut_match_check_2:  #630 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _pick', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_1)  #630 (line in Coconut source)




__all__ = [  #636 (line in Coconut source)
    "repeatM",  #637 (line in Coconut source)
    "replicateM",  #638 (line in Coconut source)
    "unfoldr",  #639 (line in Coconut source)
    "fromHandle",  #640 (line in Coconut source)
    "stdinLn",  #641 (line in Coconut source)
    "readLn",  #642 (line in Coconut source)
    "mapM_",  #643 (line in Coconut source)
    "toHandle",  #644 (line in Coconut source)
    "stdoutLn",  #645 (line in Coconut source)
    "print",  #646 (line in Coconut source)
    "drain",  #647 (line in Coconut source)
    "map",  #648 (line in Coconut source)
    "mapM",  #649 (line in Coconut source)
    "sequence",  #650 (line in Coconut source)
    "wither",  #651 (line in Coconut source)
    "mapMaybe",  #652 (line in Coconut source)
    "mapFoldable",  #653 (line in Coconut source)
    "concat",  #654 (line in Coconut source)
    "filter",  #655 (line in Coconut source)
    "filterM",  #656 (line in Coconut source)
    "take",  #657 (line in Coconut source)
    "takewhile",  #658 (line in Coconut source)
    "takeWhile",  #659 (line in Coconut source)
    "takeWhile_",  #660 (line in Coconut source)
    "drop",  #661 (line in Coconut source)
    "dropwhile",  #662 (line in Coconut source)
    "dropWhile",  #663 (line in Coconut source)
    "scan",  #664 (line in Coconut source)
    "scanM",  #665 (line in Coconut source)
    "findIndices",  #666 (line in Coconut source)
    "elemIndices",  #667 (line in Coconut source)
    "chain",  #668 (line in Coconut source)
    "read",  #669 (line in Coconut source)
    "show",  #670 (line in Coconut source)
    "tee",  #671 (line in Coconut source)
    "zipWith",  #672 (line in Coconut source)
    "zip",  #673 (line in Coconut source)
    "fold_",  #674 (line in Coconut source)
    "fold",  #675 (line in Coconut source)
    "foldM_",  #676 (line in Coconut source)
    "foldM",  #677 (line in Coconut source)
    "toListM",  #678 (line in Coconut source)
    "toListM_",  #679 (line in Coconut source)
    "toList",  #680 (line in Coconut source)
    "head",  #681 (line in Coconut source)
    "last",  #682 (line in Coconut source)
    "find",  #683 (line in Coconut source)
    "findIndex",  #684 (line in Coconut source)
    "index",  #685 (line in Coconut source)
    "null",  #686 (line in Coconut source)
    "any",  #687 (line in Coconut source)
    "all",  #688 (line in Coconut source)
    "and_",  #689 (line in Coconut source)
    "or_",  #690 (line in Coconut source)
    "elem",  #691 (line in Coconut source)
    "notElem",  #692 (line in Coconut source)
    "length",  #693 (line in Coconut source)
    "sum",  #694 (line in Coconut source)
    "product",  #695 (line in Coconut source)
    "maximum",  #696 (line in Coconut source)
    "minimum",  #697 (line in Coconut source)
    "loop",  #698 (line in Coconut source)
    "seq",  #699 (line in Coconut source)
    "generalize",  #700 (line in Coconut source)
    "stdoutLn_"]  #701 (line in Coconut source)
