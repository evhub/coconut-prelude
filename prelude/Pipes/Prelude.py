#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x20b29029

# Compiled with Coconut version 3.4.0-post_dev11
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
_coconut_header_info = ('3.4.0-post_dev11', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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
from prelude.Pipes import Producer  #23 (line in Coconut source)
from prelude.Pipes import Consumer  #23 (line in Coconut source)
from prelude.Pipes import Pipe  #23 (line in Coconut source)
from prelude.Pipes import runEffect  #23 (line in Coconut source)
from prelude.Pipes import Finished  #23 (line in Coconut source)
from prelude.Pipes import Awaited  #23 (line in Coconut source)
from prelude.Pipes import Yielded  #23 (line in Coconut source)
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


@_coconut_tco  #46 (line in Coconut source)
def _forEach(body: _coconut.typing.Callable[[T.Any], T.Any]) -> Pipe[T.Any, T.Any, T.Never]:  #46 (line in Coconut source)
# for_(cat, body), but without a yield and an await in between
    return _coconut_tail_call_of(forever)((bind)(await_, body))  #48 (line in Coconut source)


# Producers:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_forEach)  #46 (line in Coconut source)


@_coconut_tco  #54 (line in Coconut source)
def repeatM(m: T.Any) -> Producer[T.Any, T.Never]:  #54 (line in Coconut source)
    """
    repeatM :: Monad m => m a -> Producer' a m r
    -- runs m again and again, yielding each result
    """  #58 (line in Coconut source)
    return _coconut_tail_call_of(forever)((bind)(_Action(m), yield_))  #59 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(repeatM)  #54 (line in Coconut source)


@_coconut_tco  #62 (line in Coconut source)
def replicateM(n: int, m: T.Any) -> Producer[T.Any, Unit]:  #62 (line in Coconut source)
    """
    replicateM :: Monad m => Int -> m a -> Producer' a m ()
    """  #65 (line in Coconut source)
    return _coconut_tail_call_of(connect)(repeatM(m), take(n))  #66 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(replicateM)  #62 (line in Coconut source)


@do  #69 (line in Coconut source)
async def unfoldr(func: _coconut.typing.Callable[[T.Any], T.Any], s: T.Any) -> Producer[T.Any, T.Any]:  #70 (line in Coconut source)
    """
    unfoldr :: Monad m => (s -> m (Either r (a, s))) -> s -> Producer a m r
    """  #73 (line in Coconut source)
    res: Either[T.Any, (_coconut.typing.Tuple[T.Any, T.Any])] = await _Action(func(s))  #74 (line in Coconut source)
    _coconut_case_match_to_0 = res  #75 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #76 (line in Coconut source)
    _coconut_match_set_name_r = _coconut_sentinel  #76 (line in Coconut source)
    if TYPE_CHECKING:  #76 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #76 (line in Coconut source)
        r = _coconut_sentinel  #76 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Left):  #76 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Left, 'Left', 1)  #76 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #76 (line in Coconut source)
            _coconut_match_set_name_r = _coconut_match_temp_0[0]  #76 (line in Coconut source)
            _coconut_case_match_check_0 = True  #76 (line in Coconut source)
    if _coconut_case_match_check_0:  #76 (line in Coconut source)
        if _coconut_match_set_name_r is not _coconut_sentinel:  #76 (line in Coconut source)
            r = _coconut_match_set_name_r  #76 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #76 (line in Coconut source)
        return _Return(r)  #77 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #78 (line in Coconut source)
        _coconut_match_temp_1 = False  #78 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_sentinel  #78 (line in Coconut source)
        _coconut_match_set_name_new_s = _coconut_sentinel  #78 (line in Coconut source)
        if TYPE_CHECKING:  #78 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #78 (line in Coconut source)
            x = _coconut_sentinel  #78 (line in Coconut source)
            new_s = _coconut_sentinel  #78 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Right):  #78 (line in Coconut source)
            _coconut_match_temp_2 = _coconut_match_fields(_coconut_case_match_to_0, Right, 'Right', 1)  #78 (line in Coconut source)
            if _coconut_match_temp_2 is not None:  #78 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_temp_2[0]  #78 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_3, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_3, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_3) == 2):  #78 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut.isinstance(_coconut_match_temp_3, _coconut.str_like_types)  #78 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_3[0]  #78 (line in Coconut source)
                    _coconut_match_set_name_new_s = _coconut_match_temp_3[1]  #78 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #78 (line in Coconut source)
        if _coconut_case_match_check_0:  #78 (line in Coconut source)
            if _coconut_match_set_name_x is not _coconut_sentinel:  #78 (line in Coconut source)
                x = _coconut_match_set_name_x  #78 (line in Coconut source)
            if _coconut_match_set_name_new_s is not _coconut_sentinel:  #78 (line in Coconut source)
                new_s = _coconut_match_set_name_new_s  #78 (line in Coconut source)
        if _coconut_case_match_check_0 and (_coconut_match_temp_1):  #78 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case Right((x, new_s)):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #78 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #78 (line in Coconut source)
            await yield_(x)  #79 (line in Coconut source)
            return unfoldr(func, new_s)  #80 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #75 (line in Coconut source)
        if TYPE_CHECKING:  #75 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #75 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Left):  #75 (line in Coconut source)
                _coconut.match_already_handled()  #75 (line in Coconut source)
            elif _coconut.isinstance(_coconut_case_match_to_0, Right):  #75 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #75 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = _coconut.fields_of(Right)(_coconut_case_match_to_0)[0]  #75 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.tuple) and _coconut.len(_coconut_exhaustiveness_field_0) == 2:  #75 (line in Coconut source)
                    _coconut.match_already_handled()  #75 (line in Coconut source)
                else:  #75 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut.tuple_leftover(_coconut_exhaustiveness_field_0, _coconut_exhaustiveness_field_0 if not _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #75 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_exhaustiveness_field_0)  #75 (line in Coconut source)
            else:  #75 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #75 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #75 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unfoldr)  #69 (line in Coconut source)


@do  #83 (line in Coconut source)
async def fromHandle(handle: Handle) -> Producer[str, Unit]:  #84 (line in Coconut source)
    """
    fromHandle :: MonadIO m => Handle -> Producer' String m ()
    -- the handle's lines, without their newlines, until its end
    """  #88 (line in Coconut source)
    if await _Action(liftIO(hIsEOF(handle))):  #89 (line in Coconut source)
        return _Return(())  #90 (line in Coconut source)
    await yield_(await _Action(liftIO(hGetLine(handle))))  #91 (line in Coconut source)
    return fromHandle(handle)  #92 (line in Coconut source)


#: stdinLn :: MonadIO m => Producer' String m ()

if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromHandle)  #83 (line in Coconut source)


stdinLn: Producer[str, Unit] = (bind)(_Return(()), (lambda _: fromHandle(stdin)))  #96 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #96 (line in Coconut source)


#: readLn :: (MonadIO m, Read a) => Producer' a m ()
readLn: Producer[T.Any, Unit] = (bind)(_Return(()), (lambda _: connect(stdinLn, read)))  #100 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #100 (line in Coconut source)


# Consumers:


@_coconut_tco  #106 (line in Coconut source)
def mapM_(func: _coconut.typing.Callable[[T.Any], T.Any]) -> Consumer[T.Any, T.Never]:  #106 (line in Coconut source)
    """
    mapM_ :: Monad m => (a -> m ()) -> Consumer' a m r
    """  #109 (line in Coconut source)
    return _coconut_tail_call_of(_forEach)(lambda x: _Action(func(x)))  #110 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapM_)  #106 (line in Coconut source)


@_coconut_tco  #113 (line in Coconut source)
def toHandle(handle: Handle) -> Consumer[str, T.Never]:  #113 (line in Coconut source)
    """
    toHandle :: MonadIO m => Handle -> Consumer' String m r
    """  #116 (line in Coconut source)
    return _coconut_tail_call_of(_forEach)(lambda line: _Action(liftIO(hPutStrLn(handle, line))))  #117 (line in Coconut source)


#: stdoutLn :: MonadIO m => Consumer' String m r
if not TYPE_CHECKING: _coconut_lazy_annotate_def(toHandle)  #113 (line in Coconut source)


stdoutLn: Consumer[str, T.Never] = _forEach(lambda line: _Action(liftIO(putStrLn(line))))  #121 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #121 (line in Coconut source)


#: print :: (MonadIO m, Show a) => Consumer' a m r
print: Consumer[T.Any, T.Never] = _forEach(lambda x: _Action(liftIO(putStrLn(_show(x)))))  #125 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #125 (line in Coconut source)


#: drain :: Functor m => Consumer' a m r
drain: Consumer[T.Any, T.Never] = _forEach(lambda _: _Return(()))  #129 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #129 (line in Coconut source)


# Pipes:


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #135 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #135 (line in Coconut source)

@_coconut_tco  #135 (line in Coconut source)
def map(func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_0]) -> Pipe[_coconut_typevar_A_0, _coconut_typevar_B_0, T.Never]:  #135 (line in Coconut source)
    """
    map :: Functor m => (a -> b) -> Pipe a b m r
    """  #138 (line in Coconut source)
    return _coconut_tail_call_of(_forEach)(_coconut_base_compose(func, (yield_, 0, False)))  #139 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(map)  #135 (line in Coconut source)


@_coconut_tco  #142 (line in Coconut source)
def mapM(func: _coconut.typing.Callable[[T.Any], T.Any]) -> Pipe[T.Any, T.Any, T.Never]:  #142 (line in Coconut source)
    """
    mapM :: Monad m => (a -> m b) -> Pipe a b m r
    """  #145 (line in Coconut source)
    return _coconut_tail_call_of(_forEach)(lambda x: (bind)(_Action(func(x)), yield_))  #146 (line in Coconut source)


#: sequence :: Monad m => Pipe (m a) a m r
if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapM)  #142 (line in Coconut source)


sequence: Pipe[T.Any, T.Any, T.Never] = mapM(ident)  #150 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #150 (line in Coconut source)


@_coconut_tco  #153 (line in Coconut source)
def wither(func: _coconut.typing.Callable[[T.Any], T.Any]) -> Pipe[T.Any, T.Any, T.Never]:  #153 (line in Coconut source)
    """
    wither :: Monad m => (a -> m (Maybe b)) -> Pipe a b m r
    """  #156 (line in Coconut source)
    return _coconut_tail_call_of(_forEach)(lambda x: (bind)(_Action(func(x)), each))  #157 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(wither)  #153 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #160 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #160 (line in Coconut source)

@_coconut_tco  #160 (line in Coconut source)
def mapMaybe(func: _coconut.typing.Callable[[_coconut_typevar_A_1], Maybe[_coconut_typevar_B_1]]) -> Pipe[_coconut_typevar_A_1, _coconut_typevar_B_1, T.Never]:  #160 (line in Coconut source)
    """
    mapMaybe :: Functor m => (a -> Maybe b) -> Pipe a b m r
    """  #163 (line in Coconut source)
    return _coconut_tail_call_of(_forEach)(_coconut_base_compose(func, (each, 0, False)))  #164 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapMaybe)  #160 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #167 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #167 (line in Coconut source)

@_coconut_tco  #167 (line in Coconut source)
def mapFoldable(func: _coconut.typing.Callable[[_coconut_typevar_A_2], _coconut.typing.Iterable[_coconut_typevar_B_2]]) -> Pipe[_coconut_typevar_A_2, _coconut_typevar_B_2, T.Never]:  #167 (line in Coconut source)
    """
    mapFoldable :: (Functor m, Foldable t) => (a -> t b) -> Pipe a b m r
    """  #170 (line in Coconut source)
    return _coconut_tail_call_of(_forEach)(_coconut_base_compose(func, (each, 0, False)))  #171 (line in Coconut source)


#: concat :: (Functor m, Foldable f) => Pipe (f a) a m r
if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapFoldable)  #167 (line in Coconut source)


concat: Pipe[_coconut.typing.Iterable[T.Any], T.Any, T.Never] = _forEach(each)  #175 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #175 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #178 (line in Coconut source)

@_coconut_tco  #178 (line in Coconut source)
def filter(pred: _coconut.typing.Callable[[_coconut_typevar_A_3], T.Any]) -> Pipe[_coconut_typevar_A_3, _coconut_typevar_A_3, T.Never]:  #178 (line in Coconut source)
    """
    filter :: Functor m => (a -> Bool) -> Pipe a a m r
    """  #181 (line in Coconut source)
    return _coconut_tail_call_of(_forEach)(lambda x: yield_(x) if pred(x) else _Return(()))  #182 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(filter)  #178 (line in Coconut source)


@_coconut_tco  #185 (line in Coconut source)
def filterM(pred: _coconut.typing.Callable[[T.Any], T.Any]) -> Pipe[T.Any, T.Any, T.Never]:  #185 (line in Coconut source)
    """
    filterM :: Monad m => (a -> m Bool) -> Pipe a a m r
    """  #188 (line in Coconut source)
    return _coconut_tail_call_of(_forEach)(lambda x: (bind)(_Action(pred(x)), (lambda keep: yield_(x) if keep else pure(()))))  #189 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(filterM)  #185 (line in Coconut source)


@_coconut_tco  #192 (line in Coconut source)
def take(n: int) -> Pipe[T.Any, T.Any, Unit]:  #192 (line in Coconut source)
    """
    take :: Functor m => Int -> Pipe a a m ()
    """  #195 (line in Coconut source)
    if n <= 0:  #196 (line in Coconut source)
        return _coconut_tail_call_of(_Return)(())  #196 (line in Coconut source)
    return _coconut_tail_call_of((bind))((bind)(await_, yield_), (lambda _: take(n - 1)))  #196 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(take)  #192 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #199 (line in Coconut source)

@do  #199 (line in Coconut source)
async def takewhile(pred: _coconut.typing.Callable[[_coconut_typevar_A_4], T.Any]) -> Pipe[_coconut_typevar_A_4, _coconut_typevar_A_4, Unit]:  #200 (line in Coconut source)
    """
    takeWhile :: Functor m => (a -> Bool) -> Pipe a a m ()
    """  #203 (line in Coconut source)
    x = await await_  #204 (line in Coconut source)
    if not pred(x):  #205 (line in Coconut source)
        return _Return(())  #206 (line in Coconut source)
    await yield_(x)  #207 (line in Coconut source)
    return takewhile(pred)  #208 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(takewhile)  #199 (line in Coconut source)


takeWhile = takewhile  #211 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #214 (line in Coconut source)

@do  #214 (line in Coconut source)
async def takeWhile_(pred: _coconut.typing.Callable[[_coconut_typevar_A_5], T.Any]) -> Pipe[_coconut_typevar_A_5, _coconut_typevar_A_5, _coconut_typevar_A_5]:  #215 (line in Coconut source)
    """
    takeWhile' :: Functor m => (a -> Bool) -> Pipe a a m a
    -- also returns the first element that fails pred
    """  #219 (line in Coconut source)
    x = await await_  #220 (line in Coconut source)
    if not pred(x):  #221 (line in Coconut source)
        return _Return(x)  #222 (line in Coconut source)
    await yield_(x)  #223 (line in Coconut source)
    return takeWhile_(pred)  #224 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(takeWhile_)  #214 (line in Coconut source)


@_coconut_tco  #227 (line in Coconut source)
def drop(n: int) -> Pipe[T.Any, T.Any, T.Never]:  #227 (line in Coconut source)
    """
    drop :: Functor m => Int -> Pipe a a m r
    """  #230 (line in Coconut source)
    if n <= 0:  #231 (line in Coconut source)
        return cat  #231 (line in Coconut source)
    return _coconut_tail_call_of((bind))(await_, (lambda _: drop(n - 1)))  #231 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(drop)  #227 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #234 (line in Coconut source)

@do  #234 (line in Coconut source)
async def dropwhile(pred: _coconut.typing.Callable[[_coconut_typevar_A_6], T.Any]) -> Pipe[_coconut_typevar_A_6, _coconut_typevar_A_6, T.Never]:  #235 (line in Coconut source)
    """
    dropWhile :: Functor m => (a -> Bool) -> Pipe a a m r
    """  #238 (line in Coconut source)
    x = await await_  #239 (line in Coconut source)
    if pred(x):  #240 (line in Coconut source)
        return dropwhile(pred)  #241 (line in Coconut source)
    await yield_(x)  #242 (line in Coconut source)
    return cat  #243 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(dropwhile)  #234 (line in Coconut source)


dropWhile = dropwhile  #246 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #249 (line in Coconut source)
_coconut_typevar_X_0 = _coconut.typing.TypeVar("_coconut_typevar_X_0", infer_variance=True)  #249 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #249 (line in Coconut source)

@do  #249 (line in Coconut source)
async def scan(func: _coconut.typing.Callable[[_coconut_typevar_X_0, _coconut_typevar_A_7], _coconut_typevar_X_0], begin: _coconut_typevar_X_0, done: _coconut.typing.Callable[[_coconut_typevar_X_0], _coconut_typevar_B_3]) -> Pipe[_coconut_typevar_A_7, _coconut_typevar_B_3, T.Never]:  #250 (line in Coconut source)
    """
    scan :: Functor m => (x -> a -> x) -> x -> (x -> b) -> Pipe a b m r
    -- yields done(begin), and then the new state after each element
    """  #254 (line in Coconut source)
    await yield_(done(begin))  #255 (line in Coconut source)
    x = await await_  #256 (line in Coconut source)
    return scan(func, func(begin, x), done)  #257 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(scan)  #249 (line in Coconut source)


@do  #260 (line in Coconut source)
async def scanM(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], begin: T.Any, done: _coconut.typing.Callable[[T.Any], T.Any]) -> Pipe[T.Any, T.Any, T.Never]:  #261 (line in Coconut source)
    """
    scanM :: Monad m => (x -> a -> m x) -> m x -> (x -> m b) -> Pipe a b m r
    """  #264 (line in Coconut source)
    acc = await _Action(begin)  #265 (line in Coconut source)
    await yield_(await _Action(done(acc)))  #266 (line in Coconut source)
    x = await await_  #267 (line in Coconut source)
    return scanM(func, func(acc, x), done)  #268 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(scanM)  #260 (line in Coconut source)


@_coconut_tco  #271 (line in Coconut source)
def findIndices(pred: _coconut.typing.Callable[[T.Any], T.Any]) -> Pipe[T.Any, int, T.Never]:  #271 (line in Coconut source)
    """
    findIndices :: Functor m => (a -> Bool) -> Pipe a Int m r
    """  #274 (line in Coconut source)
    return _coconut_tail_call_of(_findIndices)(pred, 0)  #275 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(findIndices)  #271 (line in Coconut source)


@do  #278 (line in Coconut source)
async def _findIndices(pred: _coconut.typing.Callable[[T.Any], T.Any], i: int) -> Pipe[T.Any, int, T.Never]:  #279 (line in Coconut source)
    if pred(await await_):  #280 (line in Coconut source)
        await yield_(i)  #281 (line in Coconut source)
    return _findIndices(pred, i + 1)  #282 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_findIndices)  #278 (line in Coconut source)


@_coconut_tco  #285 (line in Coconut source)
def elemIndices(x: T.Any) -> Pipe[T.Any, int, T.Never]:  #285 (line in Coconut source)
    """
    elemIndices :: (Functor m, Eq a) => a -> Pipe a Int m r
    """  #288 (line in Coconut source)
    return _coconut_tail_call_of(findIndices)((_coconut_complex_partial(_coconut.operator.eq, {1: x}, 2, ())))  #289 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(elemIndices)  #285 (line in Coconut source)


@_coconut_tco  #292 (line in Coconut source)
def chain(func: _coconut.typing.Callable[[T.Any], T.Any]) -> Pipe[T.Any, T.Any, T.Never]:  #292 (line in Coconut source)
    """
    chain :: Monad m => (a -> m ()) -> Pipe a a m r
    -- runs func on each element as it passes through
    """  #296 (line in Coconut source)
    return _coconut_tail_call_of(_forEach)(lambda x: (bind)(_Action(func(x)), (lambda _: yield_(x))))  #297 (line in Coconut source)


#: read :: (Functor m, Read a) => Pipe String a m r
#: (skips what doesn't parse)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(chain)  #292 (line in Coconut source)


read: Pipe[str, T.Any, T.Never] = mapMaybe(lambda s: readMaybe(s))  #302 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #302 (line in Coconut source)


#: show :: (Functor m, Show a) => Pipe a String m r
show: Pipe[T.Any, str, T.Never] = map(_show)  #306 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #306 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #309 (line in Coconut source)
_coconut_typevar_R_0 = _coconut.typing.TypeVar("_coconut_typevar_R_0", infer_variance=True)  #309 (line in Coconut source)

@_coconut_tco  #309 (line in Coconut source)
def tee(p: Consumer[_coconut_typevar_A_8, _coconut_typevar_R_0]) -> Pipe[_coconut_typevar_A_8, _coconut_typevar_A_8, _coconut_typevar_R_0]:  #309 (line in Coconut source)
    """
    tee :: Monad m => Consumer a m r -> Pipe a a m r
    -- passes on each element once p has dealt with it
    """  #313 (line in Coconut source)
    return _coconut_tail_call_of(_tee)(nothing, p)  #314 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tee)  #309 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #317 (line in Coconut source)
_coconut_typevar_R_1 = _coconut.typing.TypeVar("_coconut_typevar_R_1", infer_variance=True)  #317 (line in Coconut source)

@do  #317 (line in Coconut source)
async def _tee(pending: Maybe[_coconut_typevar_A_9], p: Consumer[_coconut_typevar_A_9, _coconut_typevar_R_1]) -> Pipe[_coconut_typevar_A_9, _coconut_typevar_A_9, _coconut_typevar_R_1]:  #318 (line in Coconut source)
    stepped = await step(p)  #319 (line in Coconut source)
    await each(pending)  #320 (line in Coconut source)
    _coconut_case_match_to_1 = stepped  #321 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #322 (line in Coconut source)
    _coconut_match_set_name_r = _coconut_sentinel  #322 (line in Coconut source)
    if TYPE_CHECKING:  #322 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #322 (line in Coconut source)
        r = _coconut_sentinel  #322 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Finished):  #322 (line in Coconut source)
        _coconut_match_temp_4 = _coconut_match_fields(_coconut_case_match_to_1, Finished, 'Finished', 1)  #322 (line in Coconut source)
        if _coconut_match_temp_4 is not None:  #322 (line in Coconut source)
            _coconut_match_set_name_r = _coconut_match_temp_4[0]  #322 (line in Coconut source)
            _coconut_case_match_check_1 = True  #322 (line in Coconut source)
    if _coconut_case_match_check_1:  #322 (line in Coconut source)
        if _coconut_match_set_name_r is not _coconut_sentinel:  #322 (line in Coconut source)
            r = _coconut_match_set_name_r  #322 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #322 (line in Coconut source)
        return _Return(r)  #323 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #324 (line in Coconut source)
        _coconut_match_set_name_resume = _coconut_sentinel  #324 (line in Coconut source)
        if TYPE_CHECKING:  #324 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #324 (line in Coconut source)
            resume = _coconut_sentinel  #324 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Awaited):  #324 (line in Coconut source)
            _coconut_match_temp_5 = _coconut_match_fields(_coconut_case_match_to_1, Awaited, 'Awaited', 2)  #324 (line in Coconut source)
            if _coconut_match_temp_5 is not None:  #324 (line in Coconut source)
                _coconut_match_set_name_resume = _coconut_match_temp_5[1]  #324 (line in Coconut source)
                _coconut_case_match_check_1 = True  #324 (line in Coconut source)
        if _coconut_case_match_check_1:  #324 (line in Coconut source)
            if _coconut_match_set_name_resume is not _coconut_sentinel:  #324 (line in Coconut source)
                resume = _coconut_match_set_name_resume  #324 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #324 (line in Coconut source)
            x = await await_  #325 (line in Coconut source)
            return _tee(Just(x), resume(x))  #326 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #327 (line in Coconut source)
        if TYPE_CHECKING:  #327 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #327 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Yielded):  #327 (line in Coconut source)
            _coconut_match_temp_6 = _coconut_match_fields(_coconut_case_match_to_1, Yielded, 'Yielded', 0, star=True)  #327 (line in Coconut source)
            if _coconut_match_temp_6 is not None:  #327 (line in Coconut source)
                _coconut_case_match_check_1 = True  #327 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #327 (line in Coconut source)
            raise TypeError("Pipes.Prelude.tee: the consumer yields")  #328 (line in Coconut source)


# Zips:


    if _coconut_case_match_check_1 is False:  #321 (line in Coconut source)
        if TYPE_CHECKING:  #321 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #321 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, Finished) or _coconut.isinstance(_coconut_case_match_to_1, Awaited) or _coconut.isinstance(_coconut_case_match_to_1, Yielded):  #321 (line in Coconut source)
                _coconut.match_already_handled()  #321 (line in Coconut source)
            else:  #321 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_1)  #321 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #321 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_tee)  #317 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #334 (line in Coconut source)
_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #334 (line in Coconut source)
_coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", infer_variance=True)  #334 (line in Coconut source)
_coconut_typevar_R_2 = _coconut.typing.TypeVar("_coconut_typevar_R_2", infer_variance=True)  #334 (line in Coconut source)

@do  #334 (line in Coconut source)
async def zipWith(func: _coconut.typing.Callable[[_coconut_typevar_A_10, _coconut_typevar_B_4], _coconut_typevar_C_0], xs: Producer[_coconut_typevar_A_10, _coconut_typevar_R_2], ys: Producer[_coconut_typevar_B_4, _coconut_typevar_R_2]) -> Producer[_coconut_typevar_C_0, _coconut_typevar_R_2]:  #335 (line in Coconut source)
    """
    zipWith :: Monad m => (a -> b -> c) -> Producer a m r -> Producer b m r -> Producer c m r
    """  #338 (line in Coconut source)
    _coconut_case_match_to_2 = await _next(xs)  #339 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #340 (line in Coconut source)
    _coconut_match_set_name_r = _coconut_sentinel  #340 (line in Coconut source)
    if TYPE_CHECKING:  #340 (line in Coconut source)
        _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #340 (line in Coconut source)
        r = _coconut_sentinel  #340 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_2, Left):  #340 (line in Coconut source)
        _coconut_match_temp_7 = _coconut_match_fields(_coconut_case_match_to_2, Left, 'Left', 1)  #340 (line in Coconut source)
        if _coconut_match_temp_7 is not None:  #340 (line in Coconut source)
            _coconut_match_set_name_r = _coconut_match_temp_7[0]  #340 (line in Coconut source)
            _coconut_case_match_check_2 = True  #340 (line in Coconut source)
    if _coconut_case_match_check_2:  #340 (line in Coconut source)
        if _coconut_match_set_name_r is not _coconut_sentinel:  #340 (line in Coconut source)
            r = _coconut_match_set_name_r  #340 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #340 (line in Coconut source)
        return _Return(r)  #341 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #342 (line in Coconut source)
        _coconut_match_temp_8 = False  #342 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_sentinel  #342 (line in Coconut source)
        _coconut_match_set_name_more_xs = _coconut_sentinel  #342 (line in Coconut source)
        if TYPE_CHECKING:  #342 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #342 (line in Coconut source)
            x = _coconut_sentinel  #342 (line in Coconut source)
            more_xs = _coconut_sentinel  #342 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, Right):  #342 (line in Coconut source)
            _coconut_match_temp_9 = _coconut_match_fields(_coconut_case_match_to_2, Right, 'Right', 1)  #342 (line in Coconut source)
            if _coconut_match_temp_9 is not None:  #342 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_temp_9[0]  #342 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_10, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_10, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_10) == 2):  #342 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut.isinstance(_coconut_match_temp_10, _coconut.str_like_types)  #342 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_10[0]  #342 (line in Coconut source)
                    _coconut_match_set_name_more_xs = _coconut_match_temp_10[1]  #342 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #342 (line in Coconut source)
        if _coconut_case_match_check_2:  #342 (line in Coconut source)
            if _coconut_match_set_name_x is not _coconut_sentinel:  #342 (line in Coconut source)
                x = _coconut_match_set_name_x  #342 (line in Coconut source)
            if _coconut_match_set_name_more_xs is not _coconut_sentinel:  #342 (line in Coconut source)
                more_xs = _coconut_match_set_name_more_xs  #342 (line in Coconut source)
        if _coconut_case_match_check_2 and (_coconut_match_temp_8):  #342 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case Right((x, more_xs)):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #342 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #342 (line in Coconut source)
            _coconut_case_match_to_3 = await _next(ys)  #343 (line in Coconut source)
            _coconut_case_match_check_3 = False  # type: _coconut.bool  #344 (line in Coconut source)
            _coconut_match_set_name_r2 = _coconut_sentinel  #344 (line in Coconut source)
            if TYPE_CHECKING:  #344 (line in Coconut source)
                _coconut_case_match_to_3_orig = _coconut_case_match_to_3  #344 (line in Coconut source)
                r2 = _coconut_sentinel  #344 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_3, Left):  #344 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_fields(_coconut_case_match_to_3, Left, 'Left', 1)  #344 (line in Coconut source)
                if _coconut_match_temp_11 is not None:  #344 (line in Coconut source)
                    _coconut_match_set_name_r2 = _coconut_match_temp_11[0]  #344 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #344 (line in Coconut source)
            if _coconut_case_match_check_3:  #344 (line in Coconut source)
                if _coconut_match_set_name_r2 is not _coconut_sentinel:  #344 (line in Coconut source)
                    r2 = _coconut_match_set_name_r2  #344 (line in Coconut source)
            if _coconut_case_match_check_3 is True:  #344 (line in Coconut source)
                return _Return(r2)  #345 (line in Coconut source)
            if _coconut_case_match_check_3 is False:  #346 (line in Coconut source)
                _coconut_match_temp_12 = False  #346 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #346 (line in Coconut source)
                _coconut_match_set_name_more_ys = _coconut_sentinel  #346 (line in Coconut source)
                if TYPE_CHECKING:  #346 (line in Coconut source)
                    _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #346 (line in Coconut source)
                    y = _coconut_sentinel  #346 (line in Coconut source)
                    more_ys = _coconut_sentinel  #346 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_3, Right):  #346 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_fields(_coconut_case_match_to_3, Right, 'Right', 1)  #346 (line in Coconut source)
                    if _coconut_match_temp_13 is not None:  #346 (line in Coconut source)
                        _coconut_match_temp_14 = _coconut_match_temp_13[0]  #346 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_14, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_14, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_14) == 2):  #346 (line in Coconut source)
                            _coconut_match_temp_12 = _coconut.isinstance(_coconut_match_temp_14, _coconut.str_like_types)  #346 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_14[0]  #346 (line in Coconut source)
                            _coconut_match_set_name_more_ys = _coconut_match_temp_14[1]  #346 (line in Coconut source)
                            _coconut_case_match_check_3 = True  #346 (line in Coconut source)
                if _coconut_case_match_check_3:  #346 (line in Coconut source)
                    if _coconut_match_set_name_y is not _coconut_sentinel:  #346 (line in Coconut source)
                        y = _coconut_match_set_name_y  #346 (line in Coconut source)
                    if _coconut_match_set_name_more_ys is not _coconut_sentinel:  #346 (line in Coconut source)
                        more_ys = _coconut_match_set_name_more_ys  #346 (line in Coconut source)
                if _coconut_case_match_check_3 and (_coconut_match_temp_12):  #346 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case Right((y, more_ys)):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #346 (line in Coconut source)
                if _coconut_case_match_check_3 is True:  #346 (line in Coconut source)
                    await yield_(func(x, y))  #347 (line in Coconut source)
                    return zipWith(func, more_xs, more_ys)  #348 (line in Coconut source)


            if _coconut_case_match_check_3 is False:  #343 (line in Coconut source)
                if TYPE_CHECKING:  #343 (line in Coconut source)
                    _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #343 (line in Coconut source)
                    if _coconut.isinstance(_coconut_case_match_to_3, Left):  #343 (line in Coconut source)
                        _coconut.match_already_handled()  #343 (line in Coconut source)
                    elif _coconut.isinstance(_coconut_case_match_to_3, Right):  #343 (line in Coconut source)
                        _coconut.match_unhandled(_coconut_case_match_to_3)  #343 (line in Coconut source)
                        _coconut_exhaustiveness_field_1 = _coconut.fields_of(Right)(_coconut_case_match_to_3)[0]  #343 (line in Coconut source)
                        if _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.tuple) and _coconut.len(_coconut_exhaustiveness_field_1) == 2:  #343 (line in Coconut source)
                            _coconut.match_already_handled()  #343 (line in Coconut source)
                        else:  #343 (line in Coconut source)
                            _coconut.match_must_be_total(_coconut.tuple_leftover(_coconut_exhaustiveness_field_1, _coconut_exhaustiveness_field_1 if not _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #343 (line in Coconut source)
                            _coconut.match_unhandled(_coconut_exhaustiveness_field_1)  #343 (line in Coconut source)
                    else:  #343 (line in Coconut source)
                        _coconut.match_must_be_total(_coconut_case_match_to_3)  #343 (line in Coconut source)
                        _coconut.match_unhandled(_coconut_case_match_to_3)  #343 (line in Coconut source)

    if _coconut_case_match_check_2 is False:  #339 (line in Coconut source)
        if TYPE_CHECKING:  #339 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #339 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, Left):  #339 (line in Coconut source)
                _coconut.match_already_handled()  #339 (line in Coconut source)
            elif _coconut.isinstance(_coconut_case_match_to_2, Right):  #339 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_2)  #339 (line in Coconut source)
                _coconut_exhaustiveness_field_2 = _coconut.fields_of(Right)(_coconut_case_match_to_2)[0]  #339 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_2, _coconut.tuple) and _coconut.len(_coconut_exhaustiveness_field_2) == 2:  #339 (line in Coconut source)
                    _coconut.match_already_handled()  #339 (line in Coconut source)
                else:  #339 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut.tuple_leftover(_coconut_exhaustiveness_field_2, _coconut_exhaustiveness_field_2 if not _coconut.isinstance(_coconut_exhaustiveness_field_2, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #339 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_exhaustiveness_field_2)  #339 (line in Coconut source)
            else:  #339 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_2)  #339 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_2)  #339 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zipWith)  #334 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #351 (line in Coconut source)
_coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #351 (line in Coconut source)
_coconut_typevar_R_3 = _coconut.typing.TypeVar("_coconut_typevar_R_3", infer_variance=True)  #351 (line in Coconut source)

@_coconut_tco  #351 (line in Coconut source)
def zip(xs: Producer[_coconut_typevar_A_11, _coconut_typevar_R_3], ys: Producer[_coconut_typevar_B_5, _coconut_typevar_R_3]) -> Producer[(_coconut.typing.Tuple[_coconut_typevar_A_11, _coconut_typevar_B_5]), _coconut_typevar_R_3]:  #351 (line in Coconut source)
    """
    zip :: Monad m => Producer a m r -> Producer b m r -> Producer (a, b) m r
    """  #354 (line in Coconut source)
    return _coconut_tail_call_of(zipWith)((_coconut_comma_op), xs, ys)  #355 (line in Coconut source)


# Folds:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zip)  #351 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #361 (line in Coconut source)
_coconut_typevar_X_1 = _coconut.typing.TypeVar("_coconut_typevar_X_1", infer_variance=True)  #361 (line in Coconut source)
_coconut_typevar_B_6 = _coconut.typing.TypeVar("_coconut_typevar_B_6", infer_variance=True)  #361 (line in Coconut source)

@_coconut_tco  #361 (line in Coconut source)
def fold_(func: _coconut.typing.Callable[[_coconut_typevar_X_1, _coconut_typevar_A_12], _coconut_typevar_X_1], begin: _coconut_typevar_X_1, done: _coconut.typing.Callable[[_coconut_typevar_X_1], _coconut_typevar_B_6], p: Producer[_coconut_typevar_A_12, T.Any]) -> T.Any:  #361 (line in Coconut source)
    """
    fold' :: Monad m => (x -> a -> x) -> x -> (x -> b) -> Producer a m r -> m (b, r)
    """  #364 (line in Coconut source)
    @_coconut_tco  #365 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #365 (line in Coconut source)
    def _coconut_lambda_0(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #365 (line in Coconut source)
        _coconut_match_check_0 = False  #365 (line in Coconut source)
        _coconut_match_temp_15 = False  #365 (line in Coconut source)
        _coconut_match_set_name_acc = _coconut_sentinel  #365 (line in Coconut source)
        _coconut_match_set_name_r = _coconut_sentinel  #365 (line in Coconut source)
        if TYPE_CHECKING:  #365 (line in Coconut source)
            acc = _coconut_sentinel  #365 (line in Coconut source)
            r = _coconut_sentinel  #365 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #365 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #365 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #365 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #365 (line in Coconut source)
        if _coconut_match_args_len == 1:  #365 (line in Coconut source)
            _coconut_match_temp_16 = _coconut_match_args[0]  #365 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_16, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_16, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_16) == 2):  #365 (line in Coconut source)
                _coconut_match_temp_15 = _coconut.isinstance(_coconut_match_temp_16, _coconut.str_like_types)  #365 (line in Coconut source)
                _coconut_match_set_name_acc = _coconut_match_temp_16[0]  #365 (line in Coconut source)
                _coconut_match_set_name_r = _coconut_match_temp_16[1]  #365 (line in Coconut source)
                if not _coconut_match_kwargs:  #365 (line in Coconut source)
                    _coconut_match_check_0 = True  #365 (line in Coconut source)
        if _coconut_match_check_0:  #365 (line in Coconut source)
            if _coconut_match_set_name_acc is not _coconut_sentinel:  #365 (line in Coconut source)
                acc = _coconut_match_set_name_acc  #365 (line in Coconut source)
            if _coconut_match_set_name_r is not _coconut_sentinel:  #365 (line in Coconut source)
                r = _coconut_match_set_name_r  #365 (line in Coconut source)
        if _coconut_match_check_0 and (_coconut_match_temp_15):  #365 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'runEffect(_Under(p, _Fold(func, begin)) `bind` (def ((acc, r)) => pure((done(acc), r))))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #365 (line in Coconut source)
        if _coconut_match_check_0 is False:  #365 (line in Coconut source)
            raise _coconut_FunctionMatchError('runEffect(_Under(p, _Fold(func, begin)) `bind` (def ((acc, r)) => pure((done(acc), r))))', _coconut_match_args)  #365 (line in Coconut source)
        return _coconut_tail_call_of(pure)((done(acc), r))  #365 (line in Coconut source)

    return _coconut_tail_call_of(runEffect)((bind)(_Under(p, _Fold(func, begin)), (_coconut_lambda_0)))  #365 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fold_)  #361 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #368 (line in Coconut source)
_coconut_typevar_X_2 = _coconut.typing.TypeVar("_coconut_typevar_X_2", infer_variance=True)  #368 (line in Coconut source)
_coconut_typevar_B_7 = _coconut.typing.TypeVar("_coconut_typevar_B_7", infer_variance=True)  #368 (line in Coconut source)

@_coconut_tco  #368 (line in Coconut source)
def fold(func: _coconut.typing.Callable[[_coconut_typevar_X_2, _coconut_typevar_A_13], _coconut_typevar_X_2], begin: _coconut_typevar_X_2, done: _coconut.typing.Callable[[_coconut_typevar_X_2], _coconut_typevar_B_7], p: Producer[_coconut_typevar_A_13, T.Any]) -> T.Any:  #368 (line in Coconut source)
    """
    fold :: Monad m => (x -> a -> x) -> x -> (x -> b) -> Producer a m () -> m b
    """  #371 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(_coconut.operator.itemgetter((0)), fold_(func, begin, done, p))  #372 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fold)  #368 (line in Coconut source)


@_coconut_tco  #375 (line in Coconut source)
def foldM_(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], begin: T.Any, done: _coconut.typing.Callable[[T.Any], T.Any], p: Producer[T.Any, T.Any]) -> T.Any:  #375 (line in Coconut source)
    """
    foldM' :: Monad m => (x -> a -> m x) -> m x -> (x -> m b) -> Producer a m r -> m (b, r)
    """  #378 (line in Coconut source)
    @_coconut_tco  #379 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #379 (line in Coconut source)
    def _coconut_lambda_1(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #379 (line in Coconut source)
        _coconut_match_check_1 = False  #379 (line in Coconut source)
        _coconut_match_temp_17 = False  #379 (line in Coconut source)
        _coconut_match_set_name_acc = _coconut_sentinel  #379 (line in Coconut source)
        _coconut_match_set_name_r = _coconut_sentinel  #379 (line in Coconut source)
        if TYPE_CHECKING:  #379 (line in Coconut source)
            acc = _coconut_sentinel  #379 (line in Coconut source)
            r = _coconut_sentinel  #379 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #379 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #379 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #379 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #379 (line in Coconut source)
        if _coconut_match_args_len == 1:  #379 (line in Coconut source)
            _coconut_match_temp_18 = _coconut_match_args[0]  #379 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_18, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_18, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_18) == 2):  #379 (line in Coconut source)
                _coconut_match_temp_17 = _coconut.isinstance(_coconut_match_temp_18, _coconut.str_like_types)  #379 (line in Coconut source)
                _coconut_match_set_name_acc = _coconut_match_temp_18[0]  #379 (line in Coconut source)
                _coconut_match_set_name_r = _coconut_match_temp_18[1]  #379 (line in Coconut source)
                if not _coconut_match_kwargs:  #379 (line in Coconut source)
                    _coconut_match_check_1 = True  #379 (line in Coconut source)
        if _coconut_match_check_1:  #379 (line in Coconut source)
            if _coconut_match_set_name_acc is not _coconut_sentinel:  #379 (line in Coconut source)
                acc = _coconut_match_set_name_acc  #379 (line in Coconut source)
            if _coconut_match_set_name_r is not _coconut_sentinel:  #379 (line in Coconut source)
                r = _coconut_match_set_name_r  #379 (line in Coconut source)
        if _coconut_match_check_1 and (_coconut_match_temp_17):  #379 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'`bind` (def ((acc, r)) => _Action(done(acc)) `bind` (b => pure((b, r)))),\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #379 (line in Coconut source)
        if _coconut_match_check_1 is False:  #379 (line in Coconut source)
            raise _coconut_FunctionMatchError('`bind` (def ((acc, r)) => _Action(done(acc)) `bind` (b => pure((b, r)))),', _coconut_match_args)  #379 (line in Coconut source)
        return _coconut_tail_call_of((bind))(_Action(done(acc)), (lambda b: pure((b, r))))  #379 (line in Coconut source)

    return _coconut_tail_call_of(runEffect)((bind)((bind)(_Action(begin), (lambda acc: _Under(p, _FoldM(func, acc)))), (_coconut_lambda_1)))  #379 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldM_)  #375 (line in Coconut source)


@_coconut_tco  #386 (line in Coconut source)
def foldM(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], begin: T.Any, done: _coconut.typing.Callable[[T.Any], T.Any], p: Producer[T.Any, T.Any]) -> T.Any:  #386 (line in Coconut source)
    """
    foldM :: Monad m => (x -> a -> m x) -> m x -> (x -> m b) -> Producer a m () -> m b
    """  #389 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(_coconut.operator.itemgetter((0)), foldM_(func, begin, done, p))  #390 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldM)  #386 (line in Coconut source)


@_coconut_tco  #393 (line in Coconut source)
def toListM(p: Producer[T.Any, T.Any]) -> T.Any:  #393 (line in Coconut source)
    """
    toListM :: Monad m => Producer a m () -> m [a]
    """  #396 (line in Coconut source)
    return _coconut_tail_call_of(fold)(_cons, None, _reversed, p)  #397 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toListM)  #393 (line in Coconut source)


@_coconut_tco  #400 (line in Coconut source)
def toListM_(p: Producer[T.Any, T.Any]) -> T.Any:  #400 (line in Coconut source)
    """
    toListM' :: Monad m => Producer a m r -> m ([a], r)
    """  #403 (line in Coconut source)
    return _coconut_tail_call_of(fold_)(_cons, None, _reversed, p)  #404 (line in Coconut source)


# toListM accumulates (last, (second to last, ... None)), so that it takes
#  linear time without mutating anything


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toListM_)  #400 (line in Coconut source)


def _cons(acc: T.Any, x: T.Any) -> T.Any:  #411 (line in Coconut source)
    return (x, acc)  #411 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_cons)  #411 (line in Coconut source)


def _reversed(acc: T.Any) -> T.List[T.Any]:  #414 (line in Coconut source)
    return ((list)((unfold)(lambda cell: cell, acc)))[::-1]  #415 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_reversed)  #414 (line in Coconut source)


_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #418 (line in Coconut source)

@_coconut_tco  #418 (line in Coconut source)
def toList(p: Producer[_coconut_typevar_A_14, T.Any]) -> _coconut.typing.Iterable[_coconut_typevar_A_14]:  #418 (line in Coconut source)
    """
    toList :: Producer a Identity () -> [a]
    -- the values of a producer without effects, lazily, so
    --  toList(p)$[:n] works for an infinite p
    """  #423 (line in Coconut source)
    return _coconut_tail_call_of(unfold)(_uncons, p)  #424 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toList)  #418 (line in Coconut source)


def _uncons(p: T.Any) -> _coconut.typing.Optional[(_coconut.typing.Tuple[T.Any, T.Any])]:  #427 (line in Coconut source)
    _coconut_match_to_0 = runEffect(step(p))  #428 (line in Coconut source)
    _coconut_match_check_2 = False  #428 (line in Coconut source)
    _coconut_match_set_name_stepped = _coconut_sentinel  #428 (line in Coconut source)
    if TYPE_CHECKING:  #428 (line in Coconut source)
        stepped = _coconut_sentinel  #428 (line in Coconut source)
    if _coconut.isinstance(_coconut_match_to_0, Pure):  #428 (line in Coconut source)
        _coconut_match_temp_19 = _coconut_match_fields(_coconut_match_to_0, Pure, 'Pure', 1)  #428 (line in Coconut source)
        if _coconut_match_temp_19 is not None:  #428 (line in Coconut source)
            _coconut_match_set_name_stepped = _coconut_match_temp_19[0]  #428 (line in Coconut source)
            _coconut_match_check_2 = True  #428 (line in Coconut source)
    if _coconut_match_check_2:  #428 (line in Coconut source)
        if _coconut_match_set_name_stepped is not _coconut_sentinel:  #428 (line in Coconut source)
            stepped = _coconut_match_set_name_stepped  #428 (line in Coconut source)
    if _coconut_match_check_2:  #428 (line in Coconut source)
        return (stepped.x, stepped.resume(())) if (isinstance)(stepped, Yielded) else None  #429 (line in Coconut source)
    raise TypeError("Pipes.Prelude.toList: the producer has effects (use toListM)")  #430 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_uncons)  #427 (line in Coconut source)


@_coconut_tco  #433 (line in Coconut source)
def head(p: Producer[T.Any, T.Any]) -> T.Any:  #433 (line in Coconut source)
    """
    head :: Monad m => Producer a m () -> m (Maybe a)
    """  #436 (line in Coconut source)
    return _coconut_tail_call_of(runEffect)((bind)(step(p), (lambda stepped: pure(Just(stepped.x) if (isinstance)(stepped, Yielded) else nothing))))  #437 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(head)  #433 (line in Coconut source)


@_coconut_tco  #440 (line in Coconut source)
def last(p: Producer[T.Any, T.Any]) -> T.Any:  #440 (line in Coconut source)
    """
    last :: Monad m => Producer a m () -> m (Maybe a)
    """  #443 (line in Coconut source)
    return _coconut_tail_call_of(fold)(_coconut_lambda_partial(_pick, lambda _, x: x), nothing, ident, p)  #444 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(last)  #440 (line in Coconut source)


@_coconut_tco  #447 (line in Coconut source)
def find(pred: _coconut.typing.Callable[[T.Any], T.Any], p: Producer[T.Any, T.Any]) -> T.Any:  #447 (line in Coconut source)
    """
    find :: Monad m => (a -> Bool) -> Producer a m () -> m (Maybe a)
    -- stops at the first match, as do findIndex, any, all, elem, and null
    """  #451 (line in Coconut source)
    return _coconut_tail_call_of(head)(connect(p, filter(pred)))  #452 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(find)  #447 (line in Coconut source)


@_coconut_tco  #455 (line in Coconut source)
def findIndex(pred: _coconut.typing.Callable[[T.Any], T.Any], p: Producer[T.Any, T.Any]) -> T.Any:  #455 (line in Coconut source)
    """
    findIndex :: Monad m => (a -> Bool) -> Producer a m () -> m (Maybe Int)
    """  #458 (line in Coconut source)
    return _coconut_tail_call_of(head)(connect(p, findIndices(pred)))  #459 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(findIndex)  #455 (line in Coconut source)


@_coconut_tco  #462 (line in Coconut source)
def index(n: int, p: Producer[T.Any, T.Any]) -> T.Any:  #462 (line in Coconut source)
    """
    index :: Monad m => Int -> Producer a m () -> m (Maybe a)
    """  #465 (line in Coconut source)
    return _coconut_tail_call_of(head)(connect(p, drop(n)))  #466 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(index)  #462 (line in Coconut source)


@_coconut_tco  #469 (line in Coconut source)
def null(p: Producer[T.Any, T.Any]) -> T.Any:  #469 (line in Coconut source)
    """
    null :: Monad m => Producer a m () -> m Bool
    """  #472 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(lambda m: m == nothing, head(p))  #473 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(null)  #469 (line in Coconut source)


@_coconut_tco  #476 (line in Coconut source)
def any(pred: _coconut.typing.Callable[[T.Any], T.Any], p: Producer[T.Any, T.Any]) -> T.Any:  #476 (line in Coconut source)
    """
    any :: Monad m => (a -> Bool) -> Producer a m () -> m Bool
    """  #479 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(lambda m: (isinstance)(m, Just), find(pred, p))  #480 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(any)  #476 (line in Coconut source)


@_coconut_tco  #483 (line in Coconut source)
def all(pred: _coconut.typing.Callable[[T.Any], T.Any], p: Producer[T.Any, T.Any]) -> T.Any:  #483 (line in Coconut source)
    """
    all :: Monad m => (a -> Bool) -> Producer a m () -> m Bool
    """  #486 (line in Coconut source)
    return _coconut_tail_call_of(null)(connect(p, filter(lambda x: not pred(x))))  #487 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(all)  #483 (line in Coconut source)


@_coconut_tco  #490 (line in Coconut source)
def and_(p: Producer[T.Any, T.Any]) -> T.Any:  #490 (line in Coconut source)
    """
    and :: Monad m => Producer Bool m () -> m Bool
    """  #493 (line in Coconut source)
    return _coconut_tail_call_of(all)(ident, p)  #494 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(and_)  #490 (line in Coconut source)


@_coconut_tco  #497 (line in Coconut source)
def or_(p: Producer[T.Any, T.Any]) -> T.Any:  #497 (line in Coconut source)
    """
    or :: Monad m => Producer Bool m () -> m Bool
    """  #500 (line in Coconut source)
    return _coconut_tail_call_of(any)(ident, p)  #501 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(or_)  #497 (line in Coconut source)


@_coconut_tco  #504 (line in Coconut source)
def elem(x: T.Any, p: Producer[T.Any, T.Any]) -> T.Any:  #504 (line in Coconut source)
    """
    elem :: (Monad m, Eq a) => a -> Producer a m () -> m Bool
    """  #507 (line in Coconut source)
    return _coconut_tail_call_of(any)((_coconut_complex_partial(_coconut.operator.eq, {1: x}, 2, ())), p)  #508 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(elem)  #504 (line in Coconut source)


@_coconut_tco  #511 (line in Coconut source)
def notElem(x: T.Any, p: Producer[T.Any, T.Any]) -> T.Any:  #511 (line in Coconut source)
    """
    notElem :: (Monad m, Eq a) => a -> Producer a m () -> m Bool
    """  #514 (line in Coconut source)
    return _coconut_tail_call_of(all)((_coconut_complex_partial(_coconut.operator.ne, {1: x}, 2, ())), p)  #515 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(notElem)  #511 (line in Coconut source)


@_coconut_tco  #518 (line in Coconut source)
def length(p: Producer[T.Any, T.Any]) -> T.Any:  #518 (line in Coconut source)
    """
    length :: Monad m => Producer a m () -> m Int
    """  #521 (line in Coconut source)
    return _coconut_tail_call_of(fold)(lambda n, _: n + 1, 0, ident, p)  #522 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(length)  #518 (line in Coconut source)


@_coconut_tco  #525 (line in Coconut source)
def sum(p: Producer[T.Any, T.Any]) -> T.Any:  #525 (line in Coconut source)
    """
    sum :: (Monad m, Num a) => Producer a m () -> m a
    """  #528 (line in Coconut source)
    return _coconut_tail_call_of(fold)((_coconut.operator.add), 0, ident, p)  #529 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sum)  #525 (line in Coconut source)


@_coconut_tco  #532 (line in Coconut source)
def product(p: Producer[T.Any, T.Any]) -> T.Any:  #532 (line in Coconut source)
    """
    product :: (Monad m, Num a) => Producer a m () -> m a
    """  #535 (line in Coconut source)
    return _coconut_tail_call_of(fold)((_coconut.operator.mul), 1, ident, p)  #536 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(product)  #532 (line in Coconut source)


@_coconut_tco  #539 (line in Coconut source)
def maximum(p: Producer[T.Any, T.Any]) -> T.Any:  #539 (line in Coconut source)
    """
    maximum :: (Monad m, Ord a) => Producer a m () -> m (Maybe a)
    """  #542 (line in Coconut source)
    return _coconut_tail_call_of(fold)(_coconut_partial(_pick, max), nothing, ident, p)  #543 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maximum)  #539 (line in Coconut source)


@_coconut_tco  #546 (line in Coconut source)
def minimum(p: Producer[T.Any, T.Any]) -> T.Any:  #546 (line in Coconut source)
    """
    minimum :: (Monad m, Ord a) => Producer a m () -> m (Maybe a)
    """  #549 (line in Coconut source)
    return _coconut_tail_call_of(fold)(_coconut_partial(_pick, min), nothing, ident, p)  #550 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(minimum)  #546 (line in Coconut source)


if TYPE_CHECKING:  #553 (line in Coconut source)
    @_coconut_tco  #553 (line in Coconut source)
    def _pick(choose: _coconut.typing.Callable[[T.Any, T.Any], T.Any], acc: Maybe[T.Any], x: T.Any) -> Maybe[T.Any]:  #553 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #553 (line in Coconut source)
else:  #553 (line in Coconut source)
    @_coconut_tco  #553 (line in Coconut source)
    @_coconut_match_params('2 choose, acc, x', {"choose": '_coconut.typing.Callable[[T.Any, T.Any], T.Any]', "acc": 'Maybe[T.Any]', "x": 'T.Any', "return": 'Maybe[T.Any]'})  #554 (line in Coconut source)
    def _pick(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #553 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #553 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #553 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #553 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #553 (line in Coconut source)
        if TYPE_CHECKING:  #553 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #553 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #553 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #553 (line in Coconut source)
        if not _coconut_match_check_3:  #555 (line in Coconut source)
            if TYPE_CHECKING or ((2 <= _coconut_match_args_len <= 3)) and (_coconut.isinstance(_coconut_match_args[1], Just)):  #555 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #555 (line in Coconut source)
                _coconut_match_set_name_choose = _coconut_sentinel  #555 (line in Coconut source)
                _coconut_match_set_name_best = _coconut_sentinel  #555 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #555 (line in Coconut source)
                if TYPE_CHECKING:  #555 (line in Coconut source)
                    choose = _coconut_sentinel  #555 (line in Coconut source)
                    best = _coconut_sentinel  #555 (line in Coconut source)
                    x = _coconut_sentinel  #555 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("choose" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #555 (line in Coconut source)
                    _coconut_match_set_name_choose = _coconut_match_args[0]  #555 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_args[1]  #555 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #555 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_20, Just):  #555 (line in Coconut source)
                        _coconut_match_temp_22 = _coconut_match_fields(_coconut_match_temp_20, Just, 'Just', 1)  #555 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_21  #555 (line in Coconut source)
                        if _coconut_match_temp_22 is not None:  #555 (line in Coconut source)
                            _coconut_match_set_name_best = _coconut_match_temp_22[0]  #555 (line in Coconut source)
                            if not _coconut_match_kwargs:  #555 (line in Coconut source)
                                _coconut_match_check_3 = True  #555 (line in Coconut source)
                if _coconut_match_check_3:  #555 (line in Coconut source)
                    if _coconut_match_set_name_choose is not _coconut_sentinel:  #555 (line in Coconut source)
                        choose = _coconut_match_set_name_choose  #555 (line in Coconut source)
                    if _coconut_match_set_name_best is not _coconut_sentinel:  #555 (line in Coconut source)
                        best = _coconut_match_set_name_best  #555 (line in Coconut source)
                    if _coconut_match_set_name_x is not _coconut_sentinel:  #555 (line in Coconut source)
                        x = _coconut_match_set_name_x  #555 (line in Coconut source)

            if _coconut_match_check_3:  #555 (line in Coconut source)

                    return _coconut_tail_call_of(Just)(choose(best, x))  #555 (line in Coconut source)

        if not _coconut_match_check_3:  #556 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #556 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #556 (line in Coconut source)
            if TYPE_CHECKING:  #556 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #556 (line in Coconut source)
                x = _coconut_sentinel  #556 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #556 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #556 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_23  #556 (line in Coconut source)
                if not _coconut_match_kwargs:  #556 (line in Coconut source)
                    _coconut_match_check_3 = True  #556 (line in Coconut source)
            if _coconut_match_check_3:  #556 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #556 (line in Coconut source)
                    x = _coconut_match_set_name_x  #556 (line in Coconut source)

            if _coconut_match_check_3:  #556 (line in Coconut source)

                    return _coconut_tail_call_of(Just)(x)  #556 (line in Coconut source)



        if _coconut_match_check_3 is False:  #553 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _pick:', _coconut_match_args)  #553 (line in Coconut source)




__all__ = ["repeatM", "replicateM", "unfoldr", "fromHandle", "stdinLn", "readLn", "mapM_", "toHandle", "stdoutLn", "print", "drain", "map", "mapM", "sequence", "wither", "mapMaybe", "mapFoldable", "concat", "filter", "filterM", "take", "takewhile", "takeWhile", "takeWhile_", "drop", "dropwhile", "dropWhile", "scan", "scanM", "findIndices", "elemIndices", "chain", "read", "show", "tee", "zipWith", "zip", "fold_", "fold", "foldM_", "foldM", "toListM", "toListM_", "toList", "head", "last", "find", "findIndex", "index", "null", "any", "all", "and_", "or_", "elem", "notElem", "length", "sum", "product", "maximum", "minimum"]  #559 (line in Coconut source)
