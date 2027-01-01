#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xbce65137

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../prelude-source/System/Mem/Weak.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
System.Mem.Weak: weak pointers, whose value is only there for as long as
something else is using their key, and finalizers.

    ptr = unIO(mkWeakPtr(obj, Just(putStrLn("obj is gone"))))
    unIO(deRefWeak(ptr)) == Just(obj)   # until the last reference to obj goes away

The key has to be an object that Python can refer to weakly, so not an
int, str, list, or tuple (nor a data value, which is a tuple).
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



if TYPE_CHECKING:  #12 (line in Coconut source)
    import typing as T  #12 (line in Coconut source)
else:  #12 (line in Coconut source)
    try:  #12 (line in Coconut source)
        T = _coconut.typing  #12 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #12 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #12 (line in Coconut source)
import weakref as _weakref  #13 (line in Coconut source)

from prelude.base.types import Maybe  #15 (line in Coconut source)
from prelude.base.types import Unit  #15 (line in Coconut source)
from prelude.base.types import Just  #15 (line in Coconut source)
from prelude.base.types import nothing  #15 (line in Coconut source)
from prelude.base.io import IO  #16 (line in Coconut source)
from prelude.base.io import unIO  #16 (line in Coconut source)
from prelude.base.io import _write  #16 (line in Coconut source)


class _Handler():  #19 (line in Coconut source)
    """What to do with an exception that a finalizer raises; by default, raise it (Python prints it to stderr)."""  #20 (line in Coconut source)

    def __init__(self, x: T.Any) -> None:  #22 (line in Coconut source)
        self.x = x  #23 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #23 (line in Coconut source)

def _raise(err: BaseException) -> IO[T.Any]:  #26 (line in Coconut source)
    raise err  #27 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_raise)  #26 (line in Coconut source)


_handler = _Handler(_raise)  #30 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #33 (line in Coconut source)
class Weak(_coconut.typing.Generic[_coconut_typevar_A_0]):  #33 (line in Coconut source)
    """
    data Weak v
    -- a weak pointer to a value of type v
    """  #37 (line in Coconut source)
    __slots__ = ("_finalizer",)  #38 (line in Coconut source)

    def __init__(  #40 (line in Coconut source)
        self,  #41 (line in Coconut source)
        key: T.Any,  #42 (line in Coconut source)
        value: _coconut.typing.Callable[[T.Any], _coconut_typevar_A_0],  #43 (line in Coconut source)
        finalizer: Maybe[IO[T.Any]]  #44 (line in Coconut source)
        ) -> None:  #45 (line in Coconut source)
        self._finalizer = _weakref.finalize(key, _finalize, value, finalizer)  # NOQA (initialization)  #46 (line in Coconut source)
        self._finalizer.atexit = False  # NOQA (initialization)  #47 (line in Coconut source)


    def __repr__(self) -> str:  #49 (line in Coconut source)
        return "<Weak>"  #49 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #49 (line in Coconut source)

def _run_finalizer(io: IO[T.Any]) -> None:  #52 (line in Coconut source)
    try:  #53 (line in Coconut source)
        unIO(io)  #54 (line in Coconut source)
    except Exception as err:  #55 (line in Coconut source)
        unIO(_handler.x(err))  #56 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run_finalizer)  #52 (line in Coconut source)


if TYPE_CHECKING:  #59 (line in Coconut source)
    @_coconut_tco  #59 (line in Coconut source)
    def _finalize(value: _coconut.typing.Callable[[T.Any], T.Any], finalizer: Maybe[IO[T.Any]]) -> None:  #59 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #61 (line in Coconut source)
        if _coconut.isinstance(finalizer, Just):  #61 (line in Coconut source)
            io = _coconut.data_fields_tuple(_coconut.fields_of(Just)(finalizer))[0]  #61 (line in Coconut source)
            return _run_finalizer(io)  #61 (line in Coconut source)
        return None  #62 (line in Coconut source)


else:  #59 (line in Coconut source)
    @_coconut_tco  #59 (line in Coconut source)
    @_coconut_match_params('2 value, finalizer', {"value": '_coconut.typing.Callable[[T.Any], T.Any]', "finalizer": 'Maybe[IO[T.Any]]', "return": 'None'})  #59 (line in Coconut source)
    def _finalize(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #59 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #59 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #59 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #59 (line in Coconut source)
        if not _coconut_match_check_0:  #61 (line in Coconut source)
            if _coconut_match_args_len == 2:  #61 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[1]  #61 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #61 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #61 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #61 (line in Coconut source)
                        _coconut_match_set_name_io = _coconut_match_temp_1[0]  #61 (line in Coconut source)
                        if not _coconut_match_kwargs:  #61 (line in Coconut source)
                            _coconut_match_check_0 = True  #61 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #61 (line in Coconut source)
                        _coconut_match_check_0 = None  #61 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, Just, 'Just', 1, ())  #61 (line in Coconut source)
            if _coconut_match_check_0:  #61 (line in Coconut source)
                io = _coconut_match_set_name_io  #61 (line in Coconut source)

                return _coconut_tail_call_of(_run_finalizer)(io)  #61 (line in Coconut source)

        if not _coconut_match_check_0:  #62 (line in Coconut source)
            if _coconut_match_args_len == 2:  #62 (line in Coconut source)
                if not _coconut_match_kwargs:  #62 (line in Coconut source)
                    _coconut_match_check_0 = True  #62 (line in Coconut source)
            if _coconut_match_check_0:  #62 (line in Coconut source)

                return None  #62 (line in Coconut source)



        if not _coconut_match_check_0:  #59 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _finalize', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #59 (line in Coconut source)




_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #65 (line in Coconut source)

@_coconut_tco  #75 (line in Coconut source)
def mkWeak(  #65 (line in Coconut source)
    key: T.Any,  #66 (line in Coconut source)
    value: _coconut_typevar_A_1,  #67 (line in Coconut source)
    finalizer: Maybe[IO[T.Any]]=nothing  #68 (line in Coconut source)
    ) -> IO[Weak[_coconut_typevar_A_1]]:  #69 (line in Coconut source)
    """
    mkWeak :: k -> v -> Maybe (IO ()) -> IO (Weak v)
    -- a weak pointer to value, which it keeps alive for as long as key is;
    --  finalizer runs when key goes away. If value refers to key, then key
    --  never does (which GHC avoids), unless value is key
    """  #75 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: Weak(key, ident if value is key else const(value), finalizer))  #76 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkWeak)  #65 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #79 (line in Coconut source)

@_coconut_tco  #82 (line in Coconut source)
def mkWeakPtr(key: _coconut_typevar_A_2, finalizer: Maybe[IO[T.Any]]=nothing) -> IO[Weak[_coconut_typevar_A_2]]:  #79 (line in Coconut source)
    """
    mkWeakPtr :: k -> Maybe (IO ()) -> IO (Weak k)
    """  #82 (line in Coconut source)
    return _coconut_tail_call_of(mkWeak)(key, key, finalizer)  #83 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkWeakPtr)  #79 (line in Coconut source)


_coconut_typevar_K_0 = _coconut.typing.TypeVar("_coconut_typevar_K_0", infer_variance=True)  #86 (line in Coconut source)
_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #86 (line in Coconut source)

@_coconut_tco  #93 (line in Coconut source)
def mkWeakPair(  #86 (line in Coconut source)
    key: _coconut_typevar_K_0,  #87 (line in Coconut source)
    value: _coconut_typevar_A_3,  #88 (line in Coconut source)
    finalizer: Maybe[IO[T.Any]]=nothing  #89 (line in Coconut source)
    ) -> IO[Weak[(_coconut.typing.Tuple[_coconut_typevar_K_0, _coconut_typevar_A_3])]]:  #90 (line in Coconut source)
    """
    mkWeakPair :: k -> v -> Maybe (IO ()) -> IO (Weak (k, v))
    """  #93 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: Weak(key, (lambda k: (k, value)), finalizer))  #94 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkWeakPair)  #86 (line in Coconut source)


@_coconut_tco  #97 (line in Coconut source)
def addFinalizer(key: T.Any, finalizer: IO[T.Any]) -> IO[Unit]:  #97 (line in Coconut source)
    """
    addFinalizer :: key -> IO () -> IO ()
    """  #100 (line in Coconut source)
    return _coconut_tail_call_of(mkWeakPtr(key, Just(finalizer)).__fmap__)(lambda _: ())  #101 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addFinalizer)  #97 (line in Coconut source)


@_coconut_tco  #104 (line in Coconut source)
def _deref(ptr: Weak[T.Any]) -> Maybe[T.Any]:  #104 (line in Coconut source)
    _coconut_case_match_to_0 = ptr._finalizer.peek()  #105 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #106 (line in Coconut source)
    if TYPE_CHECKING:  #106 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #106 (line in Coconut source)
        _coconut_match_set_name_key = _coconut.unmatched  #106 (line in Coconut source)
        _coconut_match_set_name_value = _coconut.unmatched  #106 (line in Coconut source)
        key = _coconut.unmatched  #106 (line in Coconut source)
        value = _coconut.unmatched  #106 (line in Coconut source)
    if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 4):  #106 (line in Coconut source)
        _coconut_match_set_name_key = _coconut_case_match_to_0[0]  #106 (line in Coconut source)
        _coconut_match_temp_2 = _coconut_case_match_to_0[2]  #106 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_2, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_2) == 2):  #106 (line in Coconut source)
            _coconut_match_set_name_value = _coconut_match_temp_2[0]  #106 (line in Coconut source)
            _coconut_case_match_check_0 = True  #106 (line in Coconut source)
    if _coconut_case_match_check_0:  #106 (line in Coconut source)
        key = _coconut_match_set_name_key  #106 (line in Coconut source)
        value = _coconut_match_set_name_value  #106 (line in Coconut source)
    if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types)):  #106 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (key, _, (value, _), _)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #106 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #106 (line in Coconut source)
        return _coconut_tail_call_of(Just)(value(key))  #106 (line in Coconut source)
    return nothing  #107 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_deref)  #104 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #110 (line in Coconut source)

@_coconut_tco  #114 (line in Coconut source)
def deRefWeak(ptr: Weak[_coconut_typevar_A_4]) -> IO[Maybe[_coconut_typevar_A_4]]:  #110 (line in Coconut source)
    """
    deRefWeak :: Weak v -> IO (Maybe v)
    -- the value, or Nothing if the key is gone (or finalize was called)
    """  #114 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _deref(ptr))  #115 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deRefWeak)  #110 (line in Coconut source)


@_coconut_tco  #118 (line in Coconut source)
def finalize(ptr: Weak[T.Any]) -> IO[Unit]:  #118 (line in Coconut source)
    """
    finalize :: Weak v -> IO ()
    -- runs ptr's finalizer now, unless it has already run
    """  #122 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: (() if (__coconut_none_coalesce_0__ := ptr._finalizer()) is None else __coconut_none_coalesce_0__))  #123 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(finalize)  #118 (line in Coconut source)


def _set_handler(func: T.Any) -> Unit:  #126 (line in Coconut source)
    _handler.x = func  # NOQA (setting the handler)  #127 (line in Coconut source)
    return ()  #128 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_set_handler)  #126 (line in Coconut source)


@_coconut_tco  #131 (line in Coconut source)
def setFinalizerExceptionHandler(func: _coconut.typing.Callable[[BaseException], IO[T.Any]]) -> IO[Unit]:  #131 (line in Coconut source)
    """
    setFinalizerExceptionHandler :: (SomeException -> IO ()) -> IO ()
    -- what to do with an exception that a finalizer raises
    """  #135 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _set_handler(func))  #136 (line in Coconut source)


#: getFinalizerExceptionHandler :: IO (SomeException -> IO ())
if not TYPE_CHECKING: _coconut_lazy_annotate_def(setFinalizerExceptionHandler)  #131 (line in Coconut source)


getFinalizerExceptionHandler: IO[_coconut.typing.Callable[[BaseException], IO[T.Any]]] = IO(lambda: _handler.x)  #140 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #140 (line in Coconut source)


def printToHandleFinalizerExceptionHandler(  #143 (line in Coconut source)
    handle: T.Any) -> (  #144 (line in Coconut source)
    _coconut.typing.Callable[[BaseException], IO[Unit]]):  #145 (line in Coconut source)
    """
    printToHandleFinalizerExceptionHandler :: Handle -> SomeException -> IO ()
    """  #148 (line in Coconut source)
    return (lambda err: IO(lambda: _write(  #149 (line in Coconut source)
        handle,  #150 (line in Coconut source)
        f"Exception during weak pointer finalization (ignored): {err}\n",  #151 (line in Coconut source)
        "hPutStrLn")))  #152 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(printToHandleFinalizerExceptionHandler)  #143 (line in Coconut source)


__all__ = [  #156 (line in Coconut source)
    "Weak",  #157 (line in Coconut source)
    "mkWeak",  #158 (line in Coconut source)
    "mkWeakPtr",  #159 (line in Coconut source)
    "mkWeakPair",  #160 (line in Coconut source)
    "addFinalizer",  #161 (line in Coconut source)
    "deRefWeak",  #162 (line in Coconut source)
    "finalize",  #163 (line in Coconut source)
    "setFinalizerExceptionHandler",  #164 (line in Coconut source)
    "getFinalizerExceptionHandler",  #165 (line in Coconut source)
    "printToHandleFinalizerExceptionHandler"]  #166 (line in Coconut source)
