#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x8bee956a

# Compiled with Coconut version 3.4.0-post_dev34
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
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev34', '39', True)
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
        _coconut_module_name = _coconut_os.path.splitext(_coconut_os.path.basename(_coconut_file_dir))[0]
        if _coconut_module_name and _coconut_module_name[0].isalpha() and all(c.isalpha() or c.isdigit() for c in _coconut_module_name) and _coconut_os.path.exists(_coconut_os.path.join(_coconut_file_dir, "__init__.py")):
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
if _coconut_pop_path:
    _coconut_sys.path.pop(0)
    _coconut_loaded_header = _coconut_sys.modules.get('__coconut__')
    if _coconut_loaded_header is not None:
        _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
        _coconut_headers.setdefault(getattr(_coconut_loaded_header, "_coconut_header_info", None), _coconut_loaded_header)
        _coconut_headers.setdefault(_coconut_os.path.dirname(getattr(_coconut_loaded_header, "__file__", None) or ""), _coconut_loaded_header)
if _coconut_other_header is not None:
    _coconut_sys.modules['__coconut__'] = _coconut_other_header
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
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #13 (line in Coconut source)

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
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case Right((x, new_s)):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #83 (line in Coconut source)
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
                _coconut_exhaustiveness_field_0 = _coconut.fields_of(Right)(_coconut_case_match_to_0)[0]  #80 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.tuple) and _coconut.len(_coconut_exhaustiveness_field_0) == 2:  #80 (line in Coconut source)
                    _coconut.match_already_handled()  #80 (line in Coconut source)
                else:  #80 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut.tuple_leftover(_coconut_exhaustiveness_field_0, _coconut_exhaustiveness_field_0 if not _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #80 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_exhaustiveness_field_0)  #80 (line in Coconut source)
            else:  #80 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #80 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #80 (line in Coconut source)
            try: assert not _coconut.isinstance(res, _coconut.unhandled_data_type(Left, 1)[0] or Left)  #80 (line in Coconut source)
            finally: pass  #80 (line in Coconut source)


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

@_coconut_tco  #144 (line in Coconut source)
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

@_coconut_tco  #169 (line in Coconut source)
def mapMaybe(func: _coconut.typing.Callable[[_coconut_typevar_A_1], Maybe[_coconut_typevar_B_1]]) -> Pipe[_coconut_typevar_A_1, _coconut_typevar_B_1, T.Never]:  #169 (line in Coconut source)
    """
    mapMaybe :: Functor m => (a -> Maybe b) -> Pipe a b m r
    """  #172 (line in Coconut source)
    return _coconut_tail_call_of(_forEach)(_coconut_base_compose(func, (each, 0, False)))  #173 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapMaybe)  #169 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #176 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #176 (line in Coconut source)

@_coconut_tco  #176 (line in Coconut source)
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

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #209 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_0(x: T.Any, stepped: Stepped[T.Any, T.Any, T.Any]) -> None:  #209 (line in Coconut source)
        if _coconut.isinstance(stepped, _coconut.unhandled_data_type(Finished, 1)[0] or Finished) or _coconut.isinstance(stepped, _coconut.unhandled_data_type(Awaited, 2)[0] or Awaited) or _coconut.isinstance(stepped, _coconut.unhandled_data_type(Yielded, 2)[0] or Yielded):  #209 (line in Coconut source)
            pass  #209 (line in Coconut source)
        else:  #209 (line in Coconut source)
            _coconut.match_must_be_total(stepped)  #209 (line in Coconut source)

else:  #209 (line in Coconut source)
    @_coconut_tco  #209 (line in Coconut source)
    @_coconut_match_params('2 x, stepped', {"x": 'T.Any', "stepped": 'Stepped[T.Any, T.Any, T.Any]', "return": 'Proxy[T.Any, T.Any, T.Any]'})  #210 (line in Coconut source)
    def _generalize(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #209 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #209 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #209 (line in Coconut source)

        if TYPE_CHECKING:  #209 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #209 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #209 (line in Coconut source)
        if not _coconut_match_check_0:  #211 (line in Coconut source)
            if TYPE_CHECKING:  #211 (line in Coconut source)
                _coconut_match_set_name_result = _coconut_sentinel  #211 (line in Coconut source)
                result = _coconut_sentinel  #211 (line in Coconut source)
            if _coconut_match_args_len == 2:  #211 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1]  #211 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_3, Finished):  #211 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_fields(_coconut_match_temp_3, Finished, 'Finished', 1)  # type: _coconut_matched_fields  #211 (line in Coconut source)
                    if _coconut_match_temp_4 is not None:  #211 (line in Coconut source)
                        _coconut_match_set_name_result = _coconut_match_temp_4[0]  #211 (line in Coconut source)
                        if not _coconut_match_kwargs:  #211 (line in Coconut source)
                            _coconut_match_check_0 = True  #211 (line in Coconut source)
            if _coconut_match_check_0:  #211 (line in Coconut source)
                result = _coconut_match_set_name_result  #211 (line in Coconut source)

                return _coconut_tail_call_of(_Return)(result)  #211 (line in Coconut source)

        if not _coconut_match_check_0:  #212 (line in Coconut source)
            if TYPE_CHECKING:  #212 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #212 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #212 (line in Coconut source)
                _coconut_match_set_name_resume = _coconut_sentinel  #212 (line in Coconut source)
                x = _coconut_sentinel  #212 (line in Coconut source)
                resume = _coconut_sentinel  #212 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  #212 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_args[0]  #212 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1]  #212 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_5, Awaited):  #212 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_fields(_coconut_match_temp_5, Awaited, 'Awaited', 2)  # type: _coconut_matched_fields  #212 (line in Coconut source)
                    if _coconut_match_temp_6 is not None:  #212 (line in Coconut source)
                        _coconut_match_set_name_resume = _coconut_match_temp_6[1]  #212 (line in Coconut source)
                        if not _coconut_match_kwargs:  #212 (line in Coconut source)
                            _coconut_match_check_0 = True  #212 (line in Coconut source)
            if _coconut_match_check_0:  #212 (line in Coconut source)
                x = _coconut_match_set_name_x  #212 (line in Coconut source)
                resume = _coconut_match_set_name_resume  #212 (line in Coconut source)

                return _coconut_tail_call_of((bind))(request(x), (lambda y: generalize(resume(y), x)))  #212 (line in Coconut source)

        if not _coconut_match_check_0:  #213 (line in Coconut source)
            if TYPE_CHECKING:  #213 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #213 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #213 (line in Coconut source)
                _coconut_match_set_name_resume = _coconut_sentinel  #213 (line in Coconut source)
                y = _coconut_sentinel  #213 (line in Coconut source)
                resume = _coconut_sentinel  #213 (line in Coconut source)
            if _coconut_match_args_len == 2:  #213 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1]  #213 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_7, Yielded):  #213 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_fields(_coconut_match_temp_7, Yielded, 'Yielded', 2)  # type: _coconut_matched_fields  #213 (line in Coconut source)
                    if _coconut_match_temp_8 is not None:  #213 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_8[0]  #213 (line in Coconut source)
                        _coconut_match_set_name_resume = _coconut_match_temp_8[1]  #213 (line in Coconut source)
                        if not _coconut_match_kwargs:  #213 (line in Coconut source)
                            _coconut_match_check_0 = True  #213 (line in Coconut source)
            if _coconut_match_check_0:  #213 (line in Coconut source)
                y = _coconut_match_set_name_y  #213 (line in Coconut source)
                resume = _coconut_match_set_name_resume  #213 (line in Coconut source)

                return _coconut_tail_call_of((bind))(respond(y), (lambda x: generalize(resume(()), x)))  #213 (line in Coconut source)



        if _coconut_match_check_0 is False:  #209 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _generalize:', _coconut_match_args, _coconut_match_kwargs)  #209 (line in Coconut source)




_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #216 (line in Coconut source)

@_coconut_tco  #216 (line in Coconut source)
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


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #237 (line in Coconut source)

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


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #252 (line in Coconut source)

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


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #272 (line in Coconut source)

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


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #287 (line in Coconut source)
_coconut_typevar_X_0 = _coconut.typing.TypeVar("_coconut_typevar_X_0", infer_variance=True)  #287 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #287 (line in Coconut source)

@do  #287 (line in Coconut source)
async def scan(func: _coconut.typing.Callable[[_coconut_typevar_X_0, _coconut_typevar_A_7], _coconut_typevar_X_0], begin: _coconut_typevar_X_0, done: _coconut.typing.Callable[[_coconut_typevar_X_0], _coconut_typevar_B_3]) -> Pipe[_coconut_typevar_A_7, _coconut_typevar_B_3, T.Never]:  #288 (line in Coconut source)
    """
    scan :: Functor m => (x -> a -> x) -> x -> (x -> b) -> Pipe a b m r
    -- yields done(begin), and then the new state after each element
    """  #292 (line in Coconut source)
    await yield_(done(begin))  #293 (line in Coconut source)
    x = await await_  #294 (line in Coconut source)
    return scan(func, func(begin, x), done)  #295 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(scan)  #287 (line in Coconut source)


@do  #298 (line in Coconut source)
async def scanM(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], begin: T.Any, done: _coconut.typing.Callable[[T.Any], T.Any]) -> Pipe[T.Any, T.Any, T.Never]:  #299 (line in Coconut source)
    """
    scanM :: Monad m => (x -> a -> m x) -> m x -> (x -> m b) -> Pipe a b m r
    """  #302 (line in Coconut source)
    acc = await _Action(begin)  #303 (line in Coconut source)
    await yield_(await _Action(done(acc)))  #304 (line in Coconut source)
    x = await await_  #305 (line in Coconut source)
    return scanM(func, func(acc, x), done)  #306 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(scanM)  #298 (line in Coconut source)


@_coconut_tco  #309 (line in Coconut source)
def findIndices(pred: _coconut.typing.Callable[[T.Any], T.Any]) -> Pipe[T.Any, int, T.Never]:  #309 (line in Coconut source)
    """
    findIndices :: Functor m => (a -> Bool) -> Pipe a Int m r
    """  #312 (line in Coconut source)
    return _coconut_tail_call_of(_findIndices)(pred, 0)  #313 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(findIndices)  #309 (line in Coconut source)


@do  #316 (line in Coconut source)
async def _findIndices(pred: _coconut.typing.Callable[[T.Any], T.Any], i: int) -> Pipe[T.Any, int, T.Never]:  #317 (line in Coconut source)
    if pred(await await_):  #318 (line in Coconut source)
        await yield_(i)  #319 (line in Coconut source)
    return _findIndices(pred, i + 1)  #320 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_findIndices)  #316 (line in Coconut source)


@_coconut_tco  #323 (line in Coconut source)
def elemIndices(x: T.Any) -> Pipe[T.Any, int, T.Never]:  #323 (line in Coconut source)
    """
    elemIndices :: (Functor m, Eq a) => a -> Pipe a Int m r
    """  #326 (line in Coconut source)
    return _coconut_tail_call_of(findIndices)((_coconut_complex_partial(_coconut.operator.eq, {1: x}, 2, ())))  #327 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(elemIndices)  #323 (line in Coconut source)


@_coconut_tco  #330 (line in Coconut source)
def chain(func: _coconut.typing.Callable[[T.Any], T.Any]) -> Pipe[T.Any, T.Any, T.Never]:  #330 (line in Coconut source)
    """
    chain :: Monad m => (a -> m ()) -> Pipe a a m r
    -- runs func on each element as it passes through
    """  #334 (line in Coconut source)
    return _coconut_tail_call_of(_forEach)(lambda x: (bind)(_Action(func(x)), (lambda _: yield_(x))))  #335 (line in Coconut source)


#: read :: (Functor m, Read a) => Pipe String a m r
#: (skips what doesn't parse)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(chain)  #330 (line in Coconut source)


read: Pipe[str, T.Any, T.Never] = mapMaybe(lambda s: readMaybe(s))  #340 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #340 (line in Coconut source)


#: show :: (Functor m, Show a) => Pipe a String m r
show: Pipe[T.Any, str, T.Never] = map(_show)  #344 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #344 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #347 (line in Coconut source)
_coconut_typevar_R_0 = _coconut.typing.TypeVar("_coconut_typevar_R_0", infer_variance=True)  #347 (line in Coconut source)

@_coconut_tco  #347 (line in Coconut source)
def tee(p: Consumer[_coconut_typevar_A_8, _coconut_typevar_R_0]) -> Pipe[_coconut_typevar_A_8, _coconut_typevar_A_8, _coconut_typevar_R_0]:  #347 (line in Coconut source)
    """
    tee :: Monad m => Consumer a m r -> Pipe a a m r
    -- passes on each element once p has dealt with it
    """  #351 (line in Coconut source)
    return _coconut_tail_call_of(_tee)(nothing, p)  #352 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tee)  #347 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #355 (line in Coconut source)
_coconut_typevar_R_1 = _coconut.typing.TypeVar("_coconut_typevar_R_1", infer_variance=True)  #355 (line in Coconut source)

@do  #355 (line in Coconut source)
async def _tee(pending: Maybe[_coconut_typevar_A_9], p: Consumer[_coconut_typevar_A_9, _coconut_typevar_R_1]) -> Pipe[_coconut_typevar_A_9, _coconut_typevar_A_9, _coconut_typevar_R_1]:  #356 (line in Coconut source)
    stepped = await step(p)  #357 (line in Coconut source)
    await each(pending)  #358 (line in Coconut source)
    _coconut_case_match_to_1 = stepped  #359 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #360 (line in Coconut source)
    if TYPE_CHECKING:  #360 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #360 (line in Coconut source)
        _coconut_match_set_name_r = _coconut_sentinel  #360 (line in Coconut source)
        r = _coconut_sentinel  #360 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Finished):  #360 (line in Coconut source)
        _coconut_match_temp_9 = _coconut_match_fields(_coconut_case_match_to_1, Finished, 'Finished', 1)  # type: _coconut_matched_fields  #360 (line in Coconut source)
        if _coconut_match_temp_9 is not None:  #360 (line in Coconut source)
            _coconut_match_set_name_r = _coconut_match_temp_9[0]  #360 (line in Coconut source)
            _coconut_case_match_check_1 = True  #360 (line in Coconut source)
    if _coconut_case_match_check_1:  #360 (line in Coconut source)
        r = _coconut_match_set_name_r  #360 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #360 (line in Coconut source)
        return _Return(r)  #361 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #362 (line in Coconut source)
        if TYPE_CHECKING:  #362 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #362 (line in Coconut source)
            _coconut_match_set_name_resume = _coconut_sentinel  #362 (line in Coconut source)
            resume = _coconut_sentinel  #362 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Awaited):  #362 (line in Coconut source)
            _coconut_match_temp_10 = _coconut_match_fields(_coconut_case_match_to_1, Awaited, 'Awaited', 2)  # type: _coconut_matched_fields  #362 (line in Coconut source)
            if _coconut_match_temp_10 is not None:  #362 (line in Coconut source)
                _coconut_match_set_name_resume = _coconut_match_temp_10[1]  #362 (line in Coconut source)
                _coconut_case_match_check_1 = True  #362 (line in Coconut source)
        if _coconut_case_match_check_1:  #362 (line in Coconut source)
            resume = _coconut_match_set_name_resume  #362 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #362 (line in Coconut source)
            x = await await_  #363 (line in Coconut source)
            return _tee(Just(x), resume(x))  #364 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #365 (line in Coconut source)
        if TYPE_CHECKING:  #365 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #365 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Yielded):  #365 (line in Coconut source)
            _coconut_match_temp_11 = _coconut_match_fields(_coconut_case_match_to_1, Yielded, 'Yielded', 0, star=True)  #365 (line in Coconut source)
            if _coconut_match_temp_11 is not None:  #365 (line in Coconut source)
                _coconut_case_match_check_1 = True  #365 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #365 (line in Coconut source)
            raise TypeError("Pipes.Prelude.tee: the consumer yields")  #366 (line in Coconut source)


# Zips:


    if _coconut_case_match_check_1 is False:  #359 (line in Coconut source)
        if TYPE_CHECKING:  #359 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #359 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Finished, 1)[0] or Finished) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Awaited, 2)[0] or Awaited) or _coconut.isinstance(_coconut_case_match_to_1, Yielded):  #359 (line in Coconut source)
                _coconut.match_already_handled()  #359 (line in Coconut source)
            else:  #359 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_1)  #359 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #359 (line in Coconut source)
            try: assert not _coconut.isinstance(stepped, (_coconut.unhandled_data_type(Finished, 1)[0] or Finished, _coconut.unhandled_data_type(Awaited, 2)[0] or Awaited, Yielded))  #359 (line in Coconut source)
            finally: pass  #359 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_tee)  #355 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #372 (line in Coconut source)
_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #372 (line in Coconut source)
_coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", infer_variance=True)  #372 (line in Coconut source)
_coconut_typevar_R_2 = _coconut.typing.TypeVar("_coconut_typevar_R_2", infer_variance=True)  #372 (line in Coconut source)

@do  #372 (line in Coconut source)
async def zipWith(func: _coconut.typing.Callable[[_coconut_typevar_A_10, _coconut_typevar_B_4], _coconut_typevar_C_0], xs: Producer[_coconut_typevar_A_10, _coconut_typevar_R_2], ys: Producer[_coconut_typevar_B_4, _coconut_typevar_R_2]) -> Producer[_coconut_typevar_C_0, _coconut_typevar_R_2]:  #373 (line in Coconut source)
    """
    zipWith :: Monad m => (a -> b -> c) -> Producer a m r -> Producer b m r -> Producer c m r
    """  #376 (line in Coconut source)
    _coconut_case_match_to_2 = await _next(xs)  #377 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #378 (line in Coconut source)
    if TYPE_CHECKING:  #378 (line in Coconut source)
        _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #378 (line in Coconut source)
        _coconut_match_set_name_r = _coconut_sentinel  #378 (line in Coconut source)
        r = _coconut_sentinel  #378 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_2, Left):  #378 (line in Coconut source)
        _coconut_match_temp_12 = _coconut_match_fields(_coconut_case_match_to_2, Left, 'Left', 1)  # type: _coconut_matched_fields  #378 (line in Coconut source)
        if _coconut_match_temp_12 is not None:  #378 (line in Coconut source)
            _coconut_match_set_name_r = _coconut_match_temp_12[0]  #378 (line in Coconut source)
            _coconut_case_match_check_2 = True  #378 (line in Coconut source)
    if _coconut_case_match_check_2:  #378 (line in Coconut source)
        r = _coconut_match_set_name_r  #378 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #378 (line in Coconut source)
        return _Return(r)  #379 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #380 (line in Coconut source)
        if TYPE_CHECKING:  #380 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #380 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #380 (line in Coconut source)
            _coconut_match_set_name_more_xs = _coconut_sentinel  #380 (line in Coconut source)
            x = _coconut_sentinel  #380 (line in Coconut source)
            more_xs = _coconut_sentinel  #380 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, Right):  #380 (line in Coconut source)
            _coconut_match_temp_13 = _coconut_match_fields(_coconut_case_match_to_2, Right, 'Right', 1)  # type: _coconut_matched_fields  #380 (line in Coconut source)
            if _coconut_match_temp_13 is not None:  #380 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_temp_13[0]  #380 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_14, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_14, _coconut.list) or _coconut.isinstance(_coconut_match_temp_14, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_14) == 2):  #380 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_14[0]  #380 (line in Coconut source)
                    _coconut_match_set_name_more_xs = _coconut_match_temp_14[1]  #380 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #380 (line in Coconut source)
        if _coconut_case_match_check_2:  #380 (line in Coconut source)
            x = _coconut_match_set_name_x  #380 (line in Coconut source)
            more_xs = _coconut_match_set_name_more_xs  #380 (line in Coconut source)
        if _coconut_case_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_14, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_14, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_14, _coconut.str_like_types)):  #380 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case Right((x, more_xs)):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #380 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #380 (line in Coconut source)
            _coconut_case_match_to_3 = await _next(ys)  #381 (line in Coconut source)
            _coconut_case_match_check_3 = False  # type: _coconut.bool  #382 (line in Coconut source)
            if TYPE_CHECKING:  #382 (line in Coconut source)
                _coconut_case_match_to_3_orig = _coconut_case_match_to_3  #382 (line in Coconut source)
                _coconut_match_set_name_r2 = _coconut_sentinel  #382 (line in Coconut source)
                r2 = _coconut_sentinel  #382 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_3, Left):  #382 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_fields(_coconut_case_match_to_3, Left, 'Left', 1)  # type: _coconut_matched_fields  #382 (line in Coconut source)
                if _coconut_match_temp_15 is not None:  #382 (line in Coconut source)
                    _coconut_match_set_name_r2 = _coconut_match_temp_15[0]  #382 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #382 (line in Coconut source)
            if _coconut_case_match_check_3:  #382 (line in Coconut source)
                r2 = _coconut_match_set_name_r2  #382 (line in Coconut source)
            if _coconut_case_match_check_3 is True:  #382 (line in Coconut source)
                return _Return(r2)  #383 (line in Coconut source)
            if _coconut_case_match_check_3 is False:  #384 (line in Coconut source)
                if TYPE_CHECKING:  #384 (line in Coconut source)
                    _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #384 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_sentinel  #384 (line in Coconut source)
                    _coconut_match_set_name_more_ys = _coconut_sentinel  #384 (line in Coconut source)
                    y = _coconut_sentinel  #384 (line in Coconut source)
                    more_ys = _coconut_sentinel  #384 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_3, Right):  #384 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_fields(_coconut_case_match_to_3, Right, 'Right', 1)  # type: _coconut_matched_fields  #384 (line in Coconut source)
                    if _coconut_match_temp_16 is not None:  #384 (line in Coconut source)
                        _coconut_match_temp_17 = _coconut_match_temp_16[0]  #384 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_17, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_17, _coconut.list) or _coconut.isinstance(_coconut_match_temp_17, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_17) == 2):  #384 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_17[0]  #384 (line in Coconut source)
                            _coconut_match_set_name_more_ys = _coconut_match_temp_17[1]  #384 (line in Coconut source)
                            _coconut_case_match_check_3 = True  #384 (line in Coconut source)
                if _coconut_case_match_check_3:  #384 (line in Coconut source)
                    y = _coconut_match_set_name_y  #384 (line in Coconut source)
                    more_ys = _coconut_match_set_name_more_ys  #384 (line in Coconut source)
                if _coconut_case_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_17, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_17, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_17, _coconut.str_like_types)):  #384 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case Right((y, more_ys)):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #384 (line in Coconut source)
                if _coconut_case_match_check_3 is True:  #384 (line in Coconut source)
                    await yield_(func(x, y))  #385 (line in Coconut source)
                    return zipWith(func, more_xs, more_ys)  #386 (line in Coconut source)


            if _coconut_case_match_check_3 is False:  #381 (line in Coconut source)
                if TYPE_CHECKING:  #381 (line in Coconut source)
                    _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #381 (line in Coconut source)
                    if _coconut.isinstance(_coconut_case_match_to_3, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #381 (line in Coconut source)
                        _coconut.match_already_handled()  #381 (line in Coconut source)
                    elif _coconut.isinstance(_coconut_case_match_to_3, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #381 (line in Coconut source)
                        _coconut.match_unhandled(_coconut_case_match_to_3)  #381 (line in Coconut source)
                        _coconut_exhaustiveness_field_1 = _coconut.fields_of(Right)(_coconut_case_match_to_3)[0]  #381 (line in Coconut source)
                        if _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.tuple) and _coconut.len(_coconut_exhaustiveness_field_1) == 2:  #381 (line in Coconut source)
                            _coconut.match_already_handled()  #381 (line in Coconut source)
                        else:  #381 (line in Coconut source)
                            _coconut.match_must_be_total(_coconut.tuple_leftover(_coconut_exhaustiveness_field_1, _coconut_exhaustiveness_field_1 if not _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #381 (line in Coconut source)
                            _coconut.match_unhandled(_coconut_exhaustiveness_field_1)  #381 (line in Coconut source)
                    else:  #381 (line in Coconut source)
                        _coconut.match_must_be_total(_coconut_case_match_to_3)  #381 (line in Coconut source)
                        _coconut.match_unhandled(_coconut_case_match_to_3)  #381 (line in Coconut source)

        else:  #377 (line in Coconut source)
            if TYPE_CHECKING:  #377 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #377 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #377 (line in Coconut source)
                    _coconut.match_already_handled()  #377 (line in Coconut source)
                elif _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #377 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_2)  #377 (line in Coconut source)
                    _coconut_exhaustiveness_field_2 = _coconut.fields_of(Right)(_coconut_case_match_to_2)[0]  #377 (line in Coconut source)
                    if _coconut.isinstance(_coconut_exhaustiveness_field_2, _coconut.tuple) and _coconut.len(_coconut_exhaustiveness_field_2) == 2:  #377 (line in Coconut source)
                        _coconut.match_already_handled()  #377 (line in Coconut source)
                    else:  #377 (line in Coconut source)
                        _coconut.match_must_be_total(_coconut.tuple_leftover(_coconut_exhaustiveness_field_2, _coconut_exhaustiveness_field_2 if not _coconut.isinstance(_coconut_exhaustiveness_field_2, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #377 (line in Coconut source)
                        _coconut.match_unhandled(_coconut_exhaustiveness_field_2)  #377 (line in Coconut source)
                else:  #377 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_2)  #377 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_2)  #377 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zipWith)  #372 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #389 (line in Coconut source)
_coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #389 (line in Coconut source)
_coconut_typevar_R_3 = _coconut.typing.TypeVar("_coconut_typevar_R_3", infer_variance=True)  #389 (line in Coconut source)

@_coconut_tco  #389 (line in Coconut source)
def zip(xs: Producer[_coconut_typevar_A_11, _coconut_typevar_R_3], ys: Producer[_coconut_typevar_B_5, _coconut_typevar_R_3]) -> Producer[(_coconut.typing.Tuple[_coconut_typevar_A_11, _coconut_typevar_B_5]), _coconut_typevar_R_3]:  #389 (line in Coconut source)
    """
    zip :: Monad m => Producer a m r -> Producer b m r -> Producer (a, b) m r
    """  #392 (line in Coconut source)
    return _coconut_tail_call_of(zipWith)((_coconut_comma_op), xs, ys)  #393 (line in Coconut source)


# Folds:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zip)  #389 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #399 (line in Coconut source)
_coconut_typevar_X_1 = _coconut.typing.TypeVar("_coconut_typevar_X_1", infer_variance=True)  #399 (line in Coconut source)
_coconut_typevar_B_6 = _coconut.typing.TypeVar("_coconut_typevar_B_6", infer_variance=True)  #399 (line in Coconut source)

@_coconut_tco  #399 (line in Coconut source)
def fold_(func: _coconut.typing.Callable[[_coconut_typevar_X_1, _coconut_typevar_A_12], _coconut_typevar_X_1], begin: _coconut_typevar_X_1, done: _coconut.typing.Callable[[_coconut_typevar_X_1], _coconut_typevar_B_6], p: Producer[_coconut_typevar_A_12, T.Any]) -> T.Any:  #399 (line in Coconut source)
    """
    fold' :: Monad m => (x -> a -> x) -> x -> (x -> b) -> Producer a m r -> m (b, r)
    """  #402 (line in Coconut source)
    @_coconut_tco  #403 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #403 (line in Coconut source)
    def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #403 (line in Coconut source)
        _coconut_match_check_1 = False  #403 (line in Coconut source)
        if TYPE_CHECKING:  #403 (line in Coconut source)
            _coconut_match_set_name_acc = _coconut_sentinel  #403 (line in Coconut source)
            _coconut_match_set_name_r = _coconut_sentinel  #403 (line in Coconut source)
            acc = _coconut_sentinel  #403 (line in Coconut source)
            r = _coconut_sentinel  #403 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #403 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #403 (line in Coconut source)
        if _coconut_match_args_len == 1:  #403 (line in Coconut source)
            _coconut_match_temp_18 = _coconut_match_args[0]  #403 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_18, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_18, _coconut.list) or _coconut.isinstance(_coconut_match_temp_18, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_18) == 2):  #403 (line in Coconut source)
                _coconut_match_set_name_acc = _coconut_match_temp_18[0]  #403 (line in Coconut source)
                _coconut_match_set_name_r = _coconut_match_temp_18[1]  #403 (line in Coconut source)
                if not _coconut_match_kwargs:  #403 (line in Coconut source)
                    _coconut_match_check_1 = True  #403 (line in Coconut source)
        if _coconut_match_check_1:  #403 (line in Coconut source)
            acc = _coconut_match_set_name_acc  #403 (line in Coconut source)
            r = _coconut_match_set_name_r  #403 (line in Coconut source)
        if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_18, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_18, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_18, _coconut.str_like_types)):  #403 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'runEffect(_Under(p, _Fold(func, begin)) `bind` (def ((acc, r)) => pure((done(acc), r))))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #403 (line in Coconut source)
        if _coconut_match_check_1 is False:  #403 (line in Coconut source)
            raise _coconut_FunctionMatchError('runEffect(_Under(p, _Fold(func, begin)) `bind` (def ((acc, r)) => pure((done(acc), r))))', _coconut_match_args, _coconut_match_kwargs)  #403 (line in Coconut source)
        return _coconut_tail_call_of(pure)((done(acc), r))  #403 (line in Coconut source)

    return _coconut_tail_call_of(runEffect)((bind)(_Under(p, _Fold(func, begin)), (_coconut_lambda_0)))  #403 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fold_)  #399 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #406 (line in Coconut source)
_coconut_typevar_X_2 = _coconut.typing.TypeVar("_coconut_typevar_X_2", infer_variance=True)  #406 (line in Coconut source)
_coconut_typevar_B_7 = _coconut.typing.TypeVar("_coconut_typevar_B_7", infer_variance=True)  #406 (line in Coconut source)

@_coconut_tco  #406 (line in Coconut source)
def fold(func: _coconut.typing.Callable[[_coconut_typevar_X_2, _coconut_typevar_A_13], _coconut_typevar_X_2], begin: _coconut_typevar_X_2, done: _coconut.typing.Callable[[_coconut_typevar_X_2], _coconut_typevar_B_7], p: Producer[_coconut_typevar_A_13, T.Any]) -> T.Any:  #406 (line in Coconut source)
    """
    fold :: Monad m => (x -> a -> x) -> x -> (x -> b) -> Producer a m () -> m b
    """  #409 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(_coconut.operator.itemgetter((0)), fold_(func, begin, done, p))  #410 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fold)  #406 (line in Coconut source)


@_coconut_tco  #413 (line in Coconut source)
def foldM_(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], begin: T.Any, done: _coconut.typing.Callable[[T.Any], T.Any], p: Producer[T.Any, T.Any]) -> T.Any:  #413 (line in Coconut source)
    """
    foldM' :: Monad m => (x -> a -> m x) -> m x -> (x -> m b) -> Producer a m r -> m (b, r)
    """  #416 (line in Coconut source)
    @_coconut_tco  #417 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #417 (line in Coconut source)
    def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #417 (line in Coconut source)
        _coconut_match_check_2 = False  #417 (line in Coconut source)
        if TYPE_CHECKING:  #417 (line in Coconut source)
            _coconut_match_set_name_acc = _coconut_sentinel  #417 (line in Coconut source)
            _coconut_match_set_name_r = _coconut_sentinel  #417 (line in Coconut source)
            acc = _coconut_sentinel  #417 (line in Coconut source)
            r = _coconut_sentinel  #417 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #420 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #417 (line in Coconut source)
        if _coconut_match_args_len == 1:  #417 (line in Coconut source)
            _coconut_match_temp_19 = _coconut_match_args[0]  #417 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_19, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_19, _coconut.list) or _coconut.isinstance(_coconut_match_temp_19, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_19) == 2):  #417 (line in Coconut source)
                _coconut_match_set_name_acc = _coconut_match_temp_19[0]  #417 (line in Coconut source)
                _coconut_match_set_name_r = _coconut_match_temp_19[1]  #417 (line in Coconut source)
                if not _coconut_match_kwargs:  #417 (line in Coconut source)
                    _coconut_match_check_2 = True  #417 (line in Coconut source)
        if _coconut_match_check_2:  #417 (line in Coconut source)
            acc = _coconut_match_set_name_acc  #417 (line in Coconut source)
            r = _coconut_match_set_name_r  #417 (line in Coconut source)
        if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_19, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_19, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_19, _coconut.str_like_types)):  #417 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'`bind` (def ((acc, r)) => _Action(done(acc)) `bind` (b => pure((b, r)))),\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #417 (line in Coconut source)
        if _coconut_match_check_2 is False:  #417 (line in Coconut source)
            raise _coconut_FunctionMatchError('`bind` (def ((acc, r)) => _Action(done(acc)) `bind` (b => pure((b, r)))),', _coconut_match_args, _coconut_match_kwargs)  #417 (line in Coconut source)
        return _coconut_tail_call_of((bind))(_Action(done(acc)), (lambda b: pure((b, r))))  #420 (line in Coconut source)

    return _coconut_tail_call_of(runEffect)((bind)((bind)(  #417 (line in Coconut source)
        _Action(begin),  #418 (line in Coconut source)
        (lambda acc: _Under(p, _FoldM(func, acc)))), (_coconut_lambda_1)))  #419 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldM_)  #413 (line in Coconut source)


@_coconut_tco  #424 (line in Coconut source)
def foldM(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], begin: T.Any, done: _coconut.typing.Callable[[T.Any], T.Any], p: Producer[T.Any, T.Any]) -> T.Any:  #424 (line in Coconut source)
    """
    foldM :: Monad m => (x -> a -> m x) -> m x -> (x -> m b) -> Producer a m () -> m b
    """  #427 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(_coconut.operator.itemgetter((0)), foldM_(func, begin, done, p))  #428 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldM)  #424 (line in Coconut source)


@_coconut_tco  #431 (line in Coconut source)
def toListM(p: Producer[T.Any, T.Any]) -> T.Any:  #431 (line in Coconut source)
    """
    toListM :: Monad m => Producer a m () -> m [a]
    """  #434 (line in Coconut source)
    return _coconut_tail_call_of(fold)(_cons, None, _reversed, p)  #435 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toListM)  #431 (line in Coconut source)


@_coconut_tco  #438 (line in Coconut source)
def toListM_(p: Producer[T.Any, T.Any]) -> T.Any:  #438 (line in Coconut source)
    """
    toListM' :: Monad m => Producer a m r -> m ([a], r)
    """  #441 (line in Coconut source)
    return _coconut_tail_call_of(fold_)(_cons, None, _reversed, p)  #442 (line in Coconut source)


# toListM accumulates (last, (second to last, ... None)), so that it takes
#  linear time without mutating anything


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toListM_)  #438 (line in Coconut source)


def _cons(acc: T.Any, x: T.Any) -> T.Any:  #449 (line in Coconut source)
    return (x, acc)  #449 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_cons)  #449 (line in Coconut source)


def _reversed(acc: T.Any) -> T.List[T.Any]:  #452 (line in Coconut source)
    return ((list)((unfold)(lambda cell: cell, acc)))[::-1]  #453 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_reversed)  #452 (line in Coconut source)


_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #456 (line in Coconut source)

@_coconut_tco  #456 (line in Coconut source)
def toList(p: Producer[_coconut_typevar_A_14, T.Any]) -> _coconut.typing.Iterable[_coconut_typevar_A_14]:  #456 (line in Coconut source)
    """
    toList :: Producer a Identity () -> [a]
    -- the values of a producer without effects, lazily, so
    --  toList(p)$[:n] works for an infinite p
    """  #461 (line in Coconut source)
    return _coconut_tail_call_of(unfold)(_uncons, p)  #462 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toList)  #456 (line in Coconut source)


def _uncons(p: T.Any) -> _coconut.typing.Optional[(_coconut.typing.Tuple[T.Any, T.Any])]:  #465 (line in Coconut source)
    _coconut_match_to_0 = runEffect(step(p))  #466 (line in Coconut source)
    _coconut_match_check_3 = False  #466 (line in Coconut source)
    if TYPE_CHECKING:  #466 (line in Coconut source)
        _coconut_match_set_name_stepped = _coconut_sentinel  #466 (line in Coconut source)
        stepped = _coconut_sentinel  #466 (line in Coconut source)
    if _coconut.isinstance(_coconut_match_to_0, Pure):  #466 (line in Coconut source)
        _coconut_match_temp_20 = _coconut_match_fields(_coconut_match_to_0, Pure, 'Pure', 1)  # type: _coconut_matched_fields  #466 (line in Coconut source)
        if _coconut_match_temp_20 is not None:  #466 (line in Coconut source)
            _coconut_match_set_name_stepped = _coconut_match_temp_20[0]  #466 (line in Coconut source)
            _coconut_match_check_3 = True  #466 (line in Coconut source)
    if _coconut_match_check_3:  #466 (line in Coconut source)
        stepped = _coconut_match_set_name_stepped  #466 (line in Coconut source)
    if _coconut_match_check_3:  #466 (line in Coconut source)
        return (stepped.x, stepped.resume(())) if (isinstance)(stepped, Yielded) else None  #467 (line in Coconut source)
    raise TypeError("Pipes.Prelude.toList: the producer has effects (use toListM)")  #468 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_uncons)  #465 (line in Coconut source)


@_coconut_tco  #471 (line in Coconut source)
def head(p: Producer[T.Any, T.Any]) -> T.Any:  #471 (line in Coconut source)
    """
    head :: Monad m => Producer a m () -> m (Maybe a)
    """  #474 (line in Coconut source)
    return _coconut_tail_call_of(runEffect)((bind)(step(p), (lambda stepped: pure(Just(stepped.x) if (isinstance)(stepped, Yielded) else nothing))))  #475 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(head)  #471 (line in Coconut source)


@_coconut_tco  #478 (line in Coconut source)
def last(p: Producer[T.Any, T.Any]) -> T.Any:  #478 (line in Coconut source)
    """
    last :: Monad m => Producer a m () -> m (Maybe a)
    """  #481 (line in Coconut source)
    return _coconut_tail_call_of(fold)(_coconut_lambda_partial(_pick, lambda _, x: x), nothing, ident, p)  #482 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(last)  #478 (line in Coconut source)


@_coconut_tco  #485 (line in Coconut source)
def find(pred: _coconut.typing.Callable[[T.Any], T.Any], p: Producer[T.Any, T.Any]) -> T.Any:  #485 (line in Coconut source)
    """
    find :: Monad m => (a -> Bool) -> Producer a m () -> m (Maybe a)
    -- stops at the first match, as do findIndex, any, all, elem, and null
    """  #489 (line in Coconut source)
    return _coconut_tail_call_of(head)(connect(p, filter(pred)))  #490 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(find)  #485 (line in Coconut source)


@_coconut_tco  #493 (line in Coconut source)
def findIndex(pred: _coconut.typing.Callable[[T.Any], T.Any], p: Producer[T.Any, T.Any]) -> T.Any:  #493 (line in Coconut source)
    """
    findIndex :: Monad m => (a -> Bool) -> Producer a m () -> m (Maybe Int)
    """  #496 (line in Coconut source)
    return _coconut_tail_call_of(head)(connect(p, findIndices(pred)))  #497 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(findIndex)  #493 (line in Coconut source)


@_coconut_tco  #500 (line in Coconut source)
def index(n: int, p: Producer[T.Any, T.Any]) -> T.Any:  #500 (line in Coconut source)
    """
    index :: Monad m => Int -> Producer a m () -> m (Maybe a)
    """  #503 (line in Coconut source)
    return _coconut_tail_call_of(head)(connect(p, drop(n)))  #504 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(index)  #500 (line in Coconut source)


@_coconut_tco  #507 (line in Coconut source)
def null(p: Producer[T.Any, T.Any]) -> T.Any:  #507 (line in Coconut source)
    """
    null :: Monad m => Producer a m () -> m Bool
    """  #510 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(lambda m: m == nothing, head(p))  #511 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(null)  #507 (line in Coconut source)


@_coconut_tco  #514 (line in Coconut source)
def any(pred: _coconut.typing.Callable[[T.Any], T.Any], p: Producer[T.Any, T.Any]) -> T.Any:  #514 (line in Coconut source)
    """
    any :: Monad m => (a -> Bool) -> Producer a m () -> m Bool
    """  #517 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(lambda m: (isinstance)(m, Just), find(pred, p))  #518 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(any)  #514 (line in Coconut source)


@_coconut_tco  #521 (line in Coconut source)
def all(pred: _coconut.typing.Callable[[T.Any], T.Any], p: Producer[T.Any, T.Any]) -> T.Any:  #521 (line in Coconut source)
    """
    all :: Monad m => (a -> Bool) -> Producer a m () -> m Bool
    """  #524 (line in Coconut source)
    return _coconut_tail_call_of(null)(connect(p, filter(lambda x: not pred(x))))  #525 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(all)  #521 (line in Coconut source)


@_coconut_tco  #528 (line in Coconut source)
def and_(p: Producer[T.Any, T.Any]) -> T.Any:  #528 (line in Coconut source)
    """
    and :: Monad m => Producer Bool m () -> m Bool
    """  #531 (line in Coconut source)
    return _coconut_tail_call_of(all)(ident, p)  #532 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(and_)  #528 (line in Coconut source)


@_coconut_tco  #535 (line in Coconut source)
def or_(p: Producer[T.Any, T.Any]) -> T.Any:  #535 (line in Coconut source)
    """
    or :: Monad m => Producer Bool m () -> m Bool
    """  #538 (line in Coconut source)
    return _coconut_tail_call_of(any)(ident, p)  #539 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(or_)  #535 (line in Coconut source)


@_coconut_tco  #542 (line in Coconut source)
def elem(x: T.Any, p: Producer[T.Any, T.Any]) -> T.Any:  #542 (line in Coconut source)
    """
    elem :: (Monad m, Eq a) => a -> Producer a m () -> m Bool
    """  #545 (line in Coconut source)
    return _coconut_tail_call_of(any)((_coconut_complex_partial(_coconut.operator.eq, {1: x}, 2, ())), p)  #546 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(elem)  #542 (line in Coconut source)


@_coconut_tco  #549 (line in Coconut source)
def notElem(x: T.Any, p: Producer[T.Any, T.Any]) -> T.Any:  #549 (line in Coconut source)
    """
    notElem :: (Monad m, Eq a) => a -> Producer a m () -> m Bool
    """  #552 (line in Coconut source)
    return _coconut_tail_call_of(all)((_coconut_complex_partial(_coconut.operator.ne, {1: x}, 2, ())), p)  #553 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(notElem)  #549 (line in Coconut source)


@_coconut_tco  #556 (line in Coconut source)
def length(p: Producer[T.Any, T.Any]) -> T.Any:  #556 (line in Coconut source)
    """
    length :: Monad m => Producer a m () -> m Int
    """  #559 (line in Coconut source)
    return _coconut_tail_call_of(fold)(lambda n, _: n + 1, 0, ident, p)  #560 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(length)  #556 (line in Coconut source)


@_coconut_tco  #563 (line in Coconut source)
def sum(p: Producer[T.Any, T.Any]) -> T.Any:  #563 (line in Coconut source)
    """
    sum :: (Monad m, Num a) => Producer a m () -> m a
    """  #566 (line in Coconut source)
    return _coconut_tail_call_of(fold)((_coconut.operator.add), 0, ident, p)  #567 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sum)  #563 (line in Coconut source)


@_coconut_tco  #570 (line in Coconut source)
def product(p: Producer[T.Any, T.Any]) -> T.Any:  #570 (line in Coconut source)
    """
    product :: (Monad m, Num a) => Producer a m () -> m a
    """  #573 (line in Coconut source)
    return _coconut_tail_call_of(fold)((_coconut.operator.mul), 1, ident, p)  #574 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(product)  #570 (line in Coconut source)


@_coconut_tco  #577 (line in Coconut source)
def maximum(p: Producer[T.Any, T.Any]) -> T.Any:  #577 (line in Coconut source)
    """
    maximum :: (Monad m, Ord a) => Producer a m () -> m (Maybe a)
    """  #580 (line in Coconut source)
    return _coconut_tail_call_of(fold)(_coconut_partial(_pick, max), nothing, ident, p)  #581 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maximum)  #577 (line in Coconut source)


@_coconut_tco  #584 (line in Coconut source)
def minimum(p: Producer[T.Any, T.Any]) -> T.Any:  #584 (line in Coconut source)
    """
    minimum :: (Monad m, Ord a) => Producer a m () -> m (Maybe a)
    """  #587 (line in Coconut source)
    return _coconut_tail_call_of(fold)(_coconut_partial(_pick, min), nothing, ident, p)  #588 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(minimum)  #584 (line in Coconut source)


if TYPE_CHECKING:  #591 (line in Coconut source)
    @_coconut_tco  #591 (line in Coconut source)
    def _pick(choose: _coconut.typing.Callable[[T.Any, T.Any], T.Any], acc: Maybe[T.Any], x: T.Any) -> Maybe[T.Any]:  #591 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #591 (line in Coconut source)
else:  #591 (line in Coconut source)
    @_coconut_tco  #591 (line in Coconut source)
    @_coconut_match_params('2 choose, acc, x', {"choose": '_coconut.typing.Callable[[T.Any, T.Any], T.Any]', "acc": 'Maybe[T.Any]', "x": 'T.Any', "return": 'Maybe[T.Any]'})  #592 (line in Coconut source)
    def _pick(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #591 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #591 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #591 (line in Coconut source)

        if TYPE_CHECKING:  #591 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #591 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #591 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #591 (line in Coconut source)
        if not _coconut_match_check_4:  #593 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #593 (line in Coconut source)
            if TYPE_CHECKING:  #593 (line in Coconut source)
                _coconut_match_set_name_choose = _coconut_sentinel  #593 (line in Coconut source)
                _coconut_match_set_name_best = _coconut_sentinel  #593 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #593 (line in Coconut source)
                choose = _coconut_sentinel  #593 (line in Coconut source)
                best = _coconut_sentinel  #593 (line in Coconut source)
                x = _coconut_sentinel  #593 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("choose" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #593 (line in Coconut source)
                _coconut_match_set_name_choose = _coconut_match_args[0]  #593 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[1]  #593 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #593 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_21, Just):  #593 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_fields(_coconut_match_temp_21, Just, 'Just', 1)  # type: _coconut_matched_fields  #593 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_22  #593 (line in Coconut source)
                    if _coconut_match_temp_23 is not None:  #593 (line in Coconut source)
                        _coconut_match_set_name_best = _coconut_match_temp_23[0]  #593 (line in Coconut source)
                        if not _coconut_match_kwargs:  #593 (line in Coconut source)
                            _coconut_match_check_4 = True  #593 (line in Coconut source)
            if _coconut_match_check_4:  #593 (line in Coconut source)
                choose = _coconut_match_set_name_choose  #593 (line in Coconut source)
                best = _coconut_match_set_name_best  #593 (line in Coconut source)
                x = _coconut_match_set_name_x  #593 (line in Coconut source)

                return _coconut_tail_call_of(Just)(choose(best, x))  #593 (line in Coconut source)

        if not _coconut_match_check_4:  #594 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #594 (line in Coconut source)
            if TYPE_CHECKING:  #594 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #594 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #594 (line in Coconut source)
                x = _coconut_sentinel  #594 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #594 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #594 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_24  #594 (line in Coconut source)
                if not _coconut_match_kwargs:  #594 (line in Coconut source)
                    _coconut_match_check_4 = True  #594 (line in Coconut source)
            if _coconut_match_check_4:  #594 (line in Coconut source)
                x = _coconut_match_set_name_x  #594 (line in Coconut source)

                return _coconut_tail_call_of(Just)(x)  #594 (line in Coconut source)



        if _coconut_match_check_4 is False:  #591 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _pick:', _coconut_match_args, _coconut_match_kwargs)  #591 (line in Coconut source)




__all__ = [  #597 (line in Coconut source)
    "repeatM",  #598 (line in Coconut source)
    "replicateM",  #599 (line in Coconut source)
    "unfoldr",  #600 (line in Coconut source)
    "fromHandle",  #601 (line in Coconut source)
    "stdinLn",  #602 (line in Coconut source)
    "readLn",  #603 (line in Coconut source)
    "mapM_",  #604 (line in Coconut source)
    "toHandle",  #605 (line in Coconut source)
    "stdoutLn",  #606 (line in Coconut source)
    "print",  #607 (line in Coconut source)
    "drain",  #608 (line in Coconut source)
    "map",  #609 (line in Coconut source)
    "mapM",  #610 (line in Coconut source)
    "sequence",  #611 (line in Coconut source)
    "wither",  #612 (line in Coconut source)
    "mapMaybe",  #613 (line in Coconut source)
    "mapFoldable",  #614 (line in Coconut source)
    "concat",  #615 (line in Coconut source)
    "filter",  #616 (line in Coconut source)
    "filterM",  #617 (line in Coconut source)
    "take",  #618 (line in Coconut source)
    "takewhile",  #619 (line in Coconut source)
    "takeWhile",  #620 (line in Coconut source)
    "takeWhile_",  #621 (line in Coconut source)
    "drop",  #622 (line in Coconut source)
    "dropwhile",  #623 (line in Coconut source)
    "dropWhile",  #624 (line in Coconut source)
    "scan",  #625 (line in Coconut source)
    "scanM",  #626 (line in Coconut source)
    "findIndices",  #627 (line in Coconut source)
    "elemIndices",  #628 (line in Coconut source)
    "chain",  #629 (line in Coconut source)
    "read",  #630 (line in Coconut source)
    "show",  #631 (line in Coconut source)
    "tee",  #632 (line in Coconut source)
    "zipWith",  #633 (line in Coconut source)
    "zip",  #634 (line in Coconut source)
    "fold_",  #635 (line in Coconut source)
    "fold",  #636 (line in Coconut source)
    "foldM_",  #637 (line in Coconut source)
    "foldM",  #638 (line in Coconut source)
    "toListM",  #639 (line in Coconut source)
    "toListM_",  #640 (line in Coconut source)
    "toList",  #641 (line in Coconut source)
    "head",  #642 (line in Coconut source)
    "last",  #643 (line in Coconut source)
    "find",  #644 (line in Coconut source)
    "findIndex",  #645 (line in Coconut source)
    "index",  #646 (line in Coconut source)
    "null",  #647 (line in Coconut source)
    "any",  #648 (line in Coconut source)
    "all",  #649 (line in Coconut source)
    "and_",  #650 (line in Coconut source)
    "or_",  #651 (line in Coconut source)
    "elem",  #652 (line in Coconut source)
    "notElem",  #653 (line in Coconut source)
    "length",  #654 (line in Coconut source)
    "sum",  #655 (line in Coconut source)
    "product",  #656 (line in Coconut source)
    "maximum",  #657 (line in Coconut source)
    "minimum",  #658 (line in Coconut source)
    "loop",  #659 (line in Coconut source)
    "seq",  #660 (line in Coconut source)
    "generalize",  #661 (line in Coconut source)
    "stdoutLn_"]  #662 (line in Coconut source)
