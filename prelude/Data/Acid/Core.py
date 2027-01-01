#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x4807fe0c

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../prelude-source/Data/Acid/Core.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Acid.Core: a state that's changed by one thread at a time, and the
events that are known to change it.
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

from prelude.base.io import IO  #8 (line in Coconut source)
from prelude.base.types import Just  #9 (line in Coconut source)
from prelude.base.types import Maybe  #9 (line in Coconut source)
from prelude.base.types import Unit  #9 (line in Coconut source)
from prelude.base.types import error  #9 (line in Coconut source)
from prelude.base.types import nothing  #9 (line in Coconut source)
from prelude.Control.Concurrent.MVar import MVar  #10 (line in Coconut source)
from prelude.Control.Concurrent.MVar import modifyMVar  #10 (line in Coconut source)
from prelude.Control.Concurrent.MVar import newMVar  #10 (line in Coconut source)
from prelude.Data.Acid.Common import MethodMap  #11 (line in Coconut source)


_coconut_typevar_S_0 = _coconut.typing.TypeVar("_coconut_typevar_S_0", infer_variance=True)  #14 (line in Coconut source)
if TYPE_CHECKING:  #14 (line in Coconut source)
    class _coconut_data_fields_Core(_coconut.typing.Tuple['MVar[Maybe[_coconut_typevar_S_0]]', 'MethodMap'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_S_0]):  #14 (line in Coconut source)
        __match_args__ = ('coreState', 'coreMethods')  #14 (line in Coconut source)
        def __new__(cls, coreState: 'MVar[Maybe[_coconut_typevar_S_0]]', coreMethods: 'MethodMap'):  #14 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #14 (line in Coconut source)
        @_coconut.property  #14 (line in Coconut source)
        def coreState(self) -> 'MVar[Maybe[_coconut_typevar_S_0]]':  #14 (line in Coconut source)
            raise _coconut.NotImplementedError()  #14 (line in Coconut source)
        @_coconut.property  #14 (line in Coconut source)
        def coreMethods(self) -> 'MethodMap':  #14 (line in Coconut source)
            raise _coconut.NotImplementedError()  #14 (line in Coconut source)
else:  #14 (line in Coconut source)
    class _coconut_data_fields_Core(_coconut.NamedTuple("Core", [("coreState", 'MVar[Maybe[_coconut_typevar_S_0]]'), ("coreMethods", 'MethodMap')]), _coconut.typing.Generic[_coconut_typevar_S_0]):  #14 (line in Coconut source)
        __slots__ = ()  #14 (line in Coconut source)
class Core(_coconut_data_fields_Core[_coconut_typevar_S_0], _coconut.typing.Generic[_coconut_typevar_S_0]):  #14 (line in Coconut source)
    """
    data Core st = Core {coreState :: MVar st, coreMethods :: MethodMap st}
    -- with nothing inside once it's closed
    """  #18 (line in Coconut source)


    __slots__ = ()  #14 (line in Coconut source)
    _coconut_is_data = True  #14 (line in Coconut source)
    __match_args__ = ('coreState', 'coreMethods')  #14 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #14 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #14 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #14 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #14 (line in Coconut source)
    def __eq__(self, other):  #14 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #14 (line in Coconut source)
    def __hash__(self):  #14 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #14 (line in Coconut source)
    if not TYPE_CHECKING:  #14 (line in Coconut source)
        coreState: MVar[Maybe[_coconut_typevar_S_0]]  #14 (line in Coconut source)
        coreMethods: MethodMap  #14 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #14 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #14 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #14 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #14 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #14 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #14 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (coreState, coreMethods,) = _coconut.data_field_getters(2)  #14 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #14 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('coreState', 'coreMethods'))  #14 (line in Coconut source)

_coconut_typevar_S_1 = _coconut.typing.TypeVar("_coconut_typevar_S_1", infer_variance=True)  #21 (line in Coconut source)

@_coconut_tco  #24 (line in Coconut source)
def mkCore(methods: MethodMap, initial: _coconut_typevar_S_1) -> IO[Core[_coconut_typevar_S_1]]:  #21 (line in Coconut source)
    """
    mkCore :: [MethodContainer st] -> st -> IO (Core st)
    """  #24 (line in Coconut source)
    return _coconut_tail_call_of(newMVar(T.cast(Maybe[_coconut_typevar_S_1], Just(initial))).__fmap__)(_coconut_complex_partial(Core, {1: methods}, 2, ()))  #25 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkCore)  #21 (line in Coconut source)


_coconut_typevar_S_2 = _coconut.typing.TypeVar("_coconut_typevar_S_2", infer_variance=True)  #28 (line in Coconut source)

@_coconut_tco  #28 (line in Coconut source)
def _open(found: Maybe[_coconut_typevar_S_2]) -> _coconut_typevar_S_2:  #28 (line in Coconut source)
    if (isinstance)(found, Just):  #30 (line in Coconut source)
        return found.x  #29 (line in Coconut source)
    return _coconut_tail_call_of(error)("Data.Acid.Core: Access failure: Core closed.")  #31 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_open)  #28 (line in Coconut source)


_coconut_typevar_S_3 = _coconut.typing.TypeVar("_coconut_typevar_S_3", infer_variance=True)  #35 (line in Coconut source)
_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #35 (line in Coconut source)

@_coconut_tco  #39 (line in Coconut source)
def modifyCoreState(core: Core[_coconut_typevar_S_3], func: _coconut.typing.Callable[[_coconut_typevar_S_3], IO[(_coconut.typing.Tuple[_coconut_typevar_S_3, _coconut_typevar_A_0])]]) -> IO[_coconut_typevar_A_0]:  #35 (line in Coconut source)
    """
    modifyCoreState :: Core st -> (st -> IO (st, a)) -> IO a
    -- the state stays as it was if this fails
    """  #39 (line in Coconut source)
    def _coconut_lambda_builder_0(_coconut_lambda_locals_0, _coconut_lambda_refs_0):  #40 (line in Coconut source)
        if TYPE_CHECKING:  #40 (line in Coconut source)
            found = _coconut.typing.cast(_coconut.typing.Any, None)  #42 (line in Coconut source)
        else:  #40 (line in Coconut source)
            try: found = _coconut_lambda_locals_0['found'] if 'found' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #40 (line in Coconut source)
            except _coconut.NameError: pass  #40 (line in Coconut source)
        if TYPE_CHECKING:  #40 (line in Coconut source)
            _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([((Just(s), x)) for [s, x] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #42 (line in Coconut source)
        else:  #40 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #40 (line in Coconut source)
            def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #40 (line in Coconut source)
                if TYPE_CHECKING:  #40 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut.unmatched  #40 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut.unmatched  #40 (line in Coconut source)
                    s = _coconut.unmatched  #42 (line in Coconut source)
                    x = _coconut.unmatched  #42 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #42 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #40 (line in Coconut source)
                if not (_coconut_match_args_len == 1):  #40 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((s, x))', _coconut_match_args, _coconut_match_kwargs)  #40 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #40 (line in Coconut source)
                if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #40 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((s, x))', _coconut_match_args, _coconut_match_kwargs)  #40 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_0[0]  #40 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_0[1]  #40 (line in Coconut source)
                if _coconut_match_kwargs:  #40 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((s, x))', _coconut_match_args, _coconut_match_kwargs)  #40 (line in Coconut source)
                s = _coconut_match_set_name_s  #40 (line in Coconut source)
                x = _coconut_match_set_name_x  #40 (line in Coconut source)
                if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #40 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((s, x))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #40 (line in Coconut source)
                return (Just(s), x)  #42 (line in Coconut source)

        return _coconut_lambda_0  #40 (line in Coconut source)
    return _coconut_tail_call_of(modifyMVar)(  #40 (line in Coconut source)
        core.coreState,  #41 (line in Coconut source)
        lambda found: func(_open(found)).__fmap__(((lambda _coconut_lambda_arg_0: ([((Just(s), x)) for [s, x] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_builder_0(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: found, ))))))  #42 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(modifyCoreState)  #35 (line in Coconut source)


_coconut_typevar_S_4 = _coconut.typing.TypeVar("_coconut_typevar_S_4", infer_variance=True)  #46 (line in Coconut source)

@_coconut_tco  #49 (line in Coconut source)
def modifyCoreState_(core: Core[_coconut_typevar_S_4], func: _coconut.typing.Callable[[_coconut_typevar_S_4], IO[_coconut_typevar_S_4]]) -> IO[Unit]:  #46 (line in Coconut source)
    """
    modifyCoreState_ :: Core st -> (st -> IO st) -> IO ()
    """  #49 (line in Coconut source)
    return _coconut_tail_call_of(modifyCoreState)(core, lambda s: func(s).__fmap__(lambda after: (after, ())))  #50 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(modifyCoreState_)  #46 (line in Coconut source)


_coconut_typevar_S_5 = _coconut.typing.TypeVar("_coconut_typevar_S_5", infer_variance=True)  #53 (line in Coconut source)
_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #53 (line in Coconut source)

@_coconut_tco  #56 (line in Coconut source)
def withCoreState(core: Core[_coconut_typevar_S_5], func: _coconut.typing.Callable[[_coconut_typevar_S_5], IO[_coconut_typevar_A_1]]) -> IO[_coconut_typevar_A_1]:  #53 (line in Coconut source)
    """
    withCoreState :: Core st -> (st -> IO a) -> IO a
    """  #56 (line in Coconut source)
    return _coconut_tail_call_of(modifyCoreState)(core, lambda s: func(s).__fmap__(lambda x: (s, x)))  #57 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withCoreState)  #53 (line in Coconut source)


_coconut_typevar_S_6 = _coconut.typing.TypeVar("_coconut_typevar_S_6", infer_variance=True)  #60 (line in Coconut source)

@_coconut_tco  #64 (line in Coconut source)
def closeCore_(core: Core[_coconut_typevar_S_6], action: _coconut.typing.Callable[[_coconut_typevar_S_6], IO[T.Any]]) -> IO[Unit]:  #60 (line in Coconut source)
    """
    closeCore' :: Core st -> (st -> IO ()) -> IO ()
    -- does something with the last state first
    """  #64 (line in Coconut source)
    return _coconut_tail_call_of(modifyMVar)(  #65 (line in Coconut source)
        core.coreState, lambda found: action(_open(found)).__fmap__(lambda _: (nothing, ())))  #66 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(closeCore_)  #60 (line in Coconut source)


@_coconut_tco  #70 (line in Coconut source)
def closeCore(core: Core[T.Any]) -> IO[Unit]:  #70 (line in Coconut source)
    """
    closeCore :: Core st -> IO ()
    """  #73 (line in Coconut source)
    return _coconut_tail_call_of(closeCore_)(core, const(IO.__pure__(())))  #74 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(closeCore)  #70 (line in Coconut source)


__all__ = [  #77 (line in Coconut source)
    "Core",  #78 (line in Coconut source)
    "mkCore",  #79 (line in Coconut source)
    "modifyCoreState",  #80 (line in Coconut source)
    "modifyCoreState_",  #81 (line in Coconut source)
    "withCoreState",  #82 (line in Coconut source)
    "closeCore_",  #83 (line in Coconut source)
    "closeCore"]  #84 (line in Coconut source)
