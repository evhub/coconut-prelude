#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x2710bf41

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../prelude-source/Control/Concurrent/RLock.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Concurrent.RLock (the concurrent-extra package): locks that the thread
that has one can take again, and then has to release as many times. Import it
qualified.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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



from prelude.base.do_notation import do  #7 (line in Coconut source)
from prelude.base.io import IO  #8 (line in Coconut source)
from prelude.base.types import Just  #9 (line in Coconut source)
from prelude.base.types import Maybe  #9 (line in Coconut source)
from prelude.base.types import maybe  #9 (line in Coconut source)
from prelude.base.types import nothing  #9 (line in Coconut source)
from prelude.base.types import Unit  #9 (line in Coconut source)
from prelude.Control.Concurrent import myThreadId  #10 (line in Coconut source)
from prelude.Control.Concurrent import ThreadId  #10 (line in Coconut source)
from prelude.Control.Concurrent.Lock import _trying  # NOQA (private)  #11 (line in Coconut source)
import prelude.Control.Concurrent.Lock as Lock  #12 (line in Coconut source)
from prelude.Control.Exception import bracket_  #13 (line in Coconut source)
from prelude.Control.Exception import ErrorCall  #13 (line in Coconut source)
from prelude.Control.Exception import mask_  #13 (line in Coconut source)
from prelude.Control.Exception import throwIO  #13 (line in Coconut source)
from prelude.Data.IORef import IORef  #14 (line in Coconut source)
from prelude.Data.IORef import newIORef  #14 (line in Coconut source)
from prelude.Data.IORef import readIORef  #14 (line in Coconut source)
from prelude.Data.IORef import writeIORef  #14 (line in Coconut source)

#: type State = Maybe (ThreadId, Integer)
#: -- whose it is, and how many times it was taken
if TYPE_CHECKING:  #18 (line in Coconut source)
    State = _coconut.TypeAliasType("State", 'Maybe[(_coconut.typing.Tuple[ThreadId, int])]')  # type: _coconut.typing.TypeAlias  #18 (line in Coconut source)
else:  #18 (line in Coconut source)
    State = _coconut_type_alias('State', 'Maybe[(_coconut.typing.Tuple[ThreadId, int])]', _coconut.globals())  #18 (line in Coconut source)



class RLock(_coconut.NamedTuple("RLock", [("owner", 'IORef[State]'), ("un", 'Lock.Lock')])):  #21 (line in Coconut source)
    """
    data RLock
    -- only the thread that has the Lock writes who the owner is, so a thread
    --  sees itself there just when it's true
    """  #26 (line in Coconut source)
    __slots__ = ()  #21 (line in Coconut source)
    _coconut_is_data = True  #21 (line in Coconut source)
    __match_args__ = ('owner', 'un')  #21 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #21 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #21 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #21 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #21 (line in Coconut source)
    def __eq__(self, other):  #21 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #21 (line in Coconut source)
    def __hash__(self):  #21 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #21 (line in Coconut source)
    if not TYPE_CHECKING:  #21 (line in Coconut source)
        owner: IORef[State]  #21 (line in Coconut source)
        un: Lock.Lock  #21 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #21 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #21 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #21 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #21 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (owner, un,) = _coconut.data_field_getters(2)  #21 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #21 (line in Coconut source)

    def __repr__(self) -> str:  #27 (line in Coconut source)
        return "<RLock>"  #27 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('owner', 'un'))  #27 (line in Coconut source)

@do  #30 (line in Coconut source)
@_coconut_lazy_annotated  #31 (line in Coconut source)
async def _new() -> IO[RLock]:  #31 (line in Coconut source)
    lock = await Lock.new  #32 (line in Coconut source)
    owner = await newIORef(nothing)  #33 (line in Coconut source)
    return IO.__pure__(RLock(owner, lock))  #34 (line in Coconut source)



@do  #37 (line in Coconut source)
@_coconut_lazy_annotated  #38 (line in Coconut source)
async def _new_acquired() -> IO[RLock]:  #38 (line in Coconut source)
    lock = await _new()  #39 (line in Coconut source)
    await acquire(lock)  #40 (line in Coconut source)
    return IO.__pure__(lock)  #41 (line in Coconut source)


#: new :: IO RLock

new: IO[RLock] = _new()  #45 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #45 (line in Coconut source)

#: newAcquired :: IO RLock -- one that this thread has already
newAcquired: IO[RLock] = _new_acquired()  #48 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #48 (line in Coconut source)


@_coconut_tco  #51 (line in Coconut source)
def _times_mine(lock: RLock) -> IO[int]:  #51 (line in Coconut source)
    """How many times this thread has the lock."""  #52 (line in Coconut source)
    def _coconut_lambda_builder_0(_coconut_lambda_locals_0, _coconut_lambda_refs_0):  #53 (line in Coconut source)
        if TYPE_CHECKING:  #53 (line in Coconut source)
            me = _coconut.typing.cast(_coconut.typing.Any, None)  #53 (line in Coconut source)
        else:  #53 (line in Coconut source)
            try: me = _coconut_lambda_locals_0['me'] if 'me' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #53 (line in Coconut source)
            except _coconut.NameError: pass  #53 (line in Coconut source)
        if TYPE_CHECKING:  #53 (line in Coconut source)
            _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(times if tid == me else 0) for [tid, times] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #54 (line in Coconut source)
        else:  #53 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #53 (line in Coconut source)
            def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #53 (line in Coconut source)
                if TYPE_CHECKING:  #53 (line in Coconut source)
                    _coconut_match_set_name_tid = _coconut.unmatched  #53 (line in Coconut source)
                    _coconut_match_set_name_times = _coconut.unmatched  #53 (line in Coconut source)
                    tid = _coconut.unmatched  #54 (line in Coconut source)
                    times = _coconut.unmatched  #54 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #54 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #53 (line in Coconut source)
                if not (_coconut_match_args_len == 1):  #53 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((tid, times))', _coconut_match_args, _coconut_match_kwargs)  #53 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #53 (line in Coconut source)
                if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #53 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((tid, times))', _coconut_match_args, _coconut_match_kwargs)  #53 (line in Coconut source)
                _coconut_match_set_name_tid = _coconut_match_temp_0[0]  #53 (line in Coconut source)
                _coconut_match_set_name_times = _coconut_match_temp_0[1]  #53 (line in Coconut source)
                if _coconut_match_kwargs:  #53 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((tid, times))', _coconut_match_args, _coconut_match_kwargs)  #53 (line in Coconut source)
                tid = _coconut_match_set_name_tid  #53 (line in Coconut source)
                times = _coconut_match_set_name_times  #53 (line in Coconut source)
                if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #53 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((tid, times))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #53 (line in Coconut source)
                return times if tid == me else 0  #54 (line in Coconut source)

        return _coconut_lambda_0  #53 (line in Coconut source)
    return _coconut_tail_call_of(myThreadId.__bind__)(lambda me: readIORef(lock.owner).__fmap__(  #53 (line in Coconut source)
        _coconut_lambda_partial(maybe, 0, ((lambda _coconut_lambda_arg_0: ([(times if tid == me else 0) for [tid, times] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_builder_0(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: me, )))))))  #54 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_times_mine)  #51 (line in Coconut source)


@do  #58 (line in Coconut source)
@_coconut_lazy_annotated  #59 (line in Coconut source)
async def _write_mine(lock: RLock, times: int) -> IO[Unit]:  #59 (line in Coconut source)
    me = await myThreadId  #60 (line in Coconut source)
    return writeIORef(lock.owner, Just((me, times)))  #61 (line in Coconut source)



@do  #64 (line in Coconut source)
@_coconut_lazy_annotated  #65 (line in Coconut source)
async def _acquire(lock: RLock) -> IO[Unit]:  #65 (line in Coconut source)
    times = await _times_mine(lock)  #66 (line in Coconut source)
    if times == 0:  #67 (line in Coconut source)
        await Lock.acquire(lock.un)  #68 (line in Coconut source)
    return _write_mine(lock, times + 1)  #69 (line in Coconut source)



@_coconut_tco  #72 (line in Coconut source)
def acquire(lock: RLock) -> IO[Unit]:  #72 (line in Coconut source)
    """
    acquire :: RLock -> IO () -- waits until no other thread has it
    """  #75 (line in Coconut source)
    return _coconut_tail_call_of(mask_)(_acquire(lock))  #76 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(acquire)  #72 (line in Coconut source)


@do  #79 (line in Coconut source)
@_coconut_lazy_annotated  #80 (line in Coconut source)
async def _try_acquire(lock: RLock) -> IO[bool]:  #80 (line in Coconut source)
    times = await _times_mine(lock)  #81 (line in Coconut source)
    acquired = times > 0 or await Lock.tryAcquire(lock.un)  #82 (line in Coconut source)
    if acquired:  #83 (line in Coconut source)
        await _write_mine(lock, times + 1)  #84 (line in Coconut source)
    return IO.__pure__(acquired)  #85 (line in Coconut source)



@_coconut_tco  #88 (line in Coconut source)
def tryAcquire(lock: RLock) -> IO[bool]:  #88 (line in Coconut source)
    """
    tryAcquire :: RLock -> IO Bool
    """  #91 (line in Coconut source)
    return _coconut_tail_call_of(mask_)(_try_acquire(lock))  #92 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tryAcquire)  #88 (line in Coconut source)


@do  #95 (line in Coconut source)
@_coconut_lazy_annotated  #96 (line in Coconut source)
async def _release(lock: RLock) -> IO[Unit]:  #96 (line in Coconut source)
    times = await _times_mine(lock)  #97 (line in Coconut source)
    if times > 1:  #98 (line in Coconut source)
        return _write_mine(lock, times - 1)  #99 (line in Coconut source)
    if times == 1:  #100 (line in Coconut source)
        await writeIORef(lock.owner, nothing)  #101 (line in Coconut source)
        return Lock.release(lock.un)  #102 (line in Coconut source)
    problem = (  #103 (line in Coconut source)
        "Calling thread does not own the RLock!" if await Lock.locked(lock.un)  #104 (line in Coconut source)
        else "Can't release an unacquired RLock!")  #105 (line in Coconut source)
    return throwIO(ErrorCall(f"Control.Concurrent.RLock.release: {problem}"))  #107 (line in Coconut source)



@_coconut_tco  #110 (line in Coconut source)
def release(lock: RLock) -> IO[Unit]:  #110 (line in Coconut source)
    """
    release :: RLock -> IO () -- it's an error if this thread doesn't have it
    """  #113 (line in Coconut source)
    return _coconut_tail_call_of(mask_)(_release(lock))  #114 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(release)  #110 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #117 (line in Coconut source)

@_coconut_tco  #120 (line in Coconut source)
def with_(lock: RLock, action: IO[_coconut_typevar_A_0]) -> IO[_coconut_typevar_A_0]:  #117 (line in Coconut source)
    """
    with :: RLock -> IO a -> IO a
    """  #120 (line in Coconut source)
    return _coconut_tail_call_of(bracket_)(acquire(lock), release(lock), action)  #121 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(with_)  #117 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #124 (line in Coconut source)

@_coconut_tco  #127 (line in Coconut source)
def tryWith(lock: RLock, action: IO[_coconut_typevar_A_1]) -> IO[Maybe[_coconut_typevar_A_1]]:  #124 (line in Coconut source)
    """
    tryWith :: RLock -> IO a -> IO (Maybe a)
    """  #127 (line in Coconut source)
    return _coconut_tail_call_of(_trying)(tryAcquire(lock), release(lock), action)  #128 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tryWith)  #124 (line in Coconut source)


@_coconut_tco  #131 (line in Coconut source)
def wait(lock: RLock) -> IO[Unit]:  #131 (line in Coconut source)
    """
    wait :: RLock -> IO () -- until no other thread has it
    """  #134 (line in Coconut source)
    return _coconut_tail_call_of(_times_mine(lock).__bind__)(  #135 (line in Coconut source)
        lambda times: IO.__pure__(()) if times else Lock.wait(lock.un))  #136 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(wait)  #131 (line in Coconut source)


@_coconut_tco  #140 (line in Coconut source)
def state(lock: RLock) -> IO[State]:  #140 (line in Coconut source)
    """
    state :: RLock -> IO State -- who had it, and how many times
    """  #143 (line in Coconut source)
    return _coconut_tail_call_of(readIORef)(lock.owner)  #144 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(state)  #140 (line in Coconut source)


__all__ = [  #147 (line in Coconut source)
    "RLock",  #148 (line in Coconut source)
    "new",  #149 (line in Coconut source)
    "newAcquired",  #150 (line in Coconut source)
    "acquire",  #151 (line in Coconut source)
    "tryAcquire",  #152 (line in Coconut source)
    "release",  #153 (line in Coconut source)
    "with_",  #154 (line in Coconut source)
    "tryWith",  #155 (line in Coconut source)
    "wait",  #156 (line in Coconut source)
    "State",  #157 (line in Coconut source)
    "state"]  #158 (line in Coconut source)
