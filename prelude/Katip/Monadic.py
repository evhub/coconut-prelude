#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x93418e35

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../prelude-source/Katip/Monadic.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Katip.Monadic (from the katip package): logging in monads that remember what
to log beside every message, and the namespace that they're in.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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

from prelude.base.classes import bind  #8 (line in Coconut source)
from prelude.base.classes import mconcat  #8 (line in Coconut source)
from prelude.base.classes import pure  #8 (line in Coconut source)
from prelude.base.classes import seqM  #8 (line in Coconut source)
from prelude.base.newtype import Wrapper  #9 (line in Coconut source)
from prelude.base.types import Maybe  #10 (line in Coconut source)
from prelude.base.types import nothing  #10 (line in Coconut source)
from prelude.Control.Exception.Safe import catchAny  #11 (line in Coconut source)
from prelude.Control.Exception.Safe import throwM  #11 (line in Coconut source)
from prelude.Control.Monad.Newtype import TransNewtype  #12 (line in Coconut source)
from prelude.Control.Monad.Trans.Identity import IdentityT  #13 (line in Coconut source)
from prelude.Control.Monad.Trans.Reader import asks  #14 (line in Coconut source)
from prelude.Control.Monad.Trans.Reader import local  #14 (line in Coconut source)
from prelude.Control.Monad.Trans.Reader import ReaderT  #14 (line in Coconut source)
from prelude.Control.Monad.Trans.Reader import runReaderT  #14 (line in Coconut source)
from prelude.Data.Aeson import toJSON  #15 (line in Coconut source)
from prelude.Data.Aeson import Value  #15 (line in Coconut source)
from prelude.Katip.Core import _exception_message  #16 (line in Coconut source)
from prelude.Katip.Core import _getting  #16 (line in Coconut source)
from prelude.Katip.Core import _locally  #16 (line in Coconut source)
from prelude.Katip.Core import AllKeys  #16 (line in Coconut source)
from prelude.Katip.Core import getLoc  #16 (line in Coconut source)
from prelude.Katip.Core import getLogEnv  #16 (line in Coconut source)
from prelude.Katip.Core import initLogEnv  #16 (line in Coconut source)
from prelude.Katip.Core import Loc  #16 (line in Coconut source)
from prelude.Katip.Core import LogEnv  #16 (line in Coconut source)
from prelude.Katip.Core import logF  #16 (line in Coconut source)
from prelude.Katip.Core import logItem  #16 (line in Coconut source)
from prelude.Katip.Core import LogStr  #16 (line in Coconut source)
from prelude.Katip.Core import namespace  #16 (line in Coconut source)
from prelude.Katip.Core import Namespace  #16 (line in Coconut source)
from prelude.Katip.Core import Namespaced  #16 (line in Coconut source)
from prelude.Katip.Core import payloadKeys  #16 (line in Coconut source)
from prelude.Katip.Core import PayloadSelection  #16 (line in Coconut source)
from prelude.Katip.Core import runKatipT  #16 (line in Coconut source)
from prelude.Katip.Core import Severity  #16 (line in Coconut source)
from prelude.Katip.Core import SomeKeys  #16 (line in Coconut source)
from prelude.Katip.Core import toObject  #16 (line in Coconut source)
from prelude.Katip.Core import Verbosity  #16 (line in Coconut source)


class LogContexts(_coconut.NamedTuple("LogContexts", [("unLogContexts", 'T.Tuple[T.Any, ...]')]), Wrapper):  #42 (line in Coconut source)
    """
    newtype LogContexts = LogContexts (Seq AnyLogContext)
    -- everything that's to be logged beside a message, where later things replace earlier ones
    """  #46 (line in Coconut source)

    __slots__ = ()  #42 (line in Coconut source)
    _coconut_is_data = True  #42 (line in Coconut source)
    __match_args__ = ('unLogContexts',)  #42 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #42 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #42 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #42 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #42 (line in Coconut source)
    def __eq__(self, other):  #42 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #42 (line in Coconut source)
    def __hash__(self):  #42 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #42 (line in Coconut source)
    if not TYPE_CHECKING:  #42 (line in Coconut source)
        unLogContexts: T.Tuple[T.Any, ...]  #42 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #42 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #42 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #42 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #42 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #42 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (unLogContexts,) = _coconut.data_field_getters(1)  #42 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #42 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #42 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #42 (line in Coconut source)
        __iter_getitem__ = None  #42 (line in Coconut source)
    def __new__(cls, unLogContexts: T.Tuple[T.Any, ...]=()):  #42 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (unLogContexts,))  #42 (line in Coconut source)
    if not TYPE_CHECKING:  #42 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0]}  #42 (line in Coconut source)
        _field_defaults = {"unLogContexts": __new__.__defaults__[0]}  #42 (line in Coconut source)

    @staticmethod  #48 (line in Coconut source)
    def __mempty__() -> LogContexts:  #49 (line in Coconut source)
        return LogContexts()  #49 (line in Coconut source)


    def __mappend__(self, other: LogContexts) -> LogContexts:  #51 (line in Coconut source)
        return LogContexts(  #51 (line in Coconut source)
            self.unLogContexts + other.unLogContexts)  #52 (line in Coconut source)


    def __toObject__(self) -> T.Mapping[str, Value]:  #55 (line in Coconut source)
        return reduce(  #55 (line in Coconut source)
            (_coconut.operator.or_), map(toObject, self.unLogContexts), _coconut_frozendict())  #56 (line in Coconut source)


    @_coconut_tco  #59 (line in Coconut source)
    def __toJSON__(self) -> Value:  #59 (line in Coconut source)
        return _coconut_tail_call_of(toJSON)(self.__toObject__())  #59 (line in Coconut source)


    @_coconut_tco  #61 (line in Coconut source)
    def __payloadKeys__(self, verb: Verbosity) -> PayloadSelection:  #61 (line in Coconut source)
        return _coconut_tail_call_of(mconcat)([SomeKeys(()), *map(_coconut_partial(_keys_of, verb), self.unLogContexts)])  #62 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('unLogContexts',))  #62 (line in Coconut source)

@_coconut_tco  #65 (line in Coconut source)
def _keys_of(verb: Verbosity, x: T.Any) -> PayloadSelection:  #65 (line in Coconut source)
    """payloadKeys, by name."""  #66 (line in Coconut source)
    _coconut_case_match_to_0 = payloadKeys(verb, x)  #67 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #68 (line in Coconut source)
    if TYPE_CHECKING:  #68 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #68 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, AllKeys if TYPE_CHECKING or _coconut_type(AllKeys) is _coconut_type else _coconut_checkable(AllKeys)):  #68 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, AllKeys, 'AllKeys', 0)  # type: _coconut_matched_fields  #68 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #68 (line in Coconut source)
            _coconut_case_match_check_0 = True  #68 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #68 (line in Coconut source)
        return _coconut_tail_call_of(SomeKeys)(tuple(toObject(x)))  #69 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #70 (line in Coconut source)
        if TYPE_CHECKING:  #70 (line in Coconut source)
            selection = _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #70 (line in Coconut source)
            assert not _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(AllKeys, 0)[0] or AllKeys)  #70 (line in Coconut source)
        selection = _coconut_case_match_to_0  #70 (line in Coconut source)
        return selection  #71 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_keys_of)  #65 (line in Coconut source)


def liftPayload(x: T.Any) -> LogContexts:  #74 (line in Coconut source)
    """
    liftPayload :: LogItem a => a -> LogContexts
    """  #77 (line in Coconut source)
    return x if (_coconut.isinstance)(x, LogContexts) else LogContexts((x,))  #78 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftPayload)  #74 (line in Coconut source)


class KatipContext(T.Protocol):  #81 (line in Coconut source)
    """
    class Katip m => KatipContext m where
        getKatipContext :: m LogContexts
        localKatipContext :: (LogContexts -> LogContexts) -> m a -> m a
        getKatipNamespace :: m Namespace
        localKatipNamespace :: (Namespace -> Namespace) -> m a -> m a
    -- a transformer without the methods uses its inner monad's
    """  #89 (line in Coconut source)
    @staticmethod  #90 (line in Coconut source)
    def __getKatipContext__() -> T.Any:  #91 (line in Coconut source)
        ...  #91 (line in Coconut source)


    def __localKatipContext__(self, func: _coconut.typing.Callable[[LogContexts], LogContexts], /) -> T.Any:  #93 (line in Coconut source)
        ...  #93 (line in Coconut source)


    @staticmethod  #95 (line in Coconut source)
    def __getKatipNamespace__() -> T.Any:  #96 (line in Coconut source)
        ...  #96 (line in Coconut source)


    def __localKatipNamespace__(self, func: _coconut.typing.Callable[[Namespace], Namespace], /) -> T.Any:  #98 (line in Coconut source)
        ...  #98 (line in Coconut source)


    #: getKatipContext :: KatipContext m => m LogContexts

    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #98 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #98 (line in Coconut source)

getKatipContext: T.Any = _getting("KatipContext", "getKatipContext")  #102 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #102 (line in Coconut source)

#: getKatipNamespace :: KatipContext m => m Namespace
getKatipNamespace: T.Any = _getting("KatipContext", "getKatipNamespace")  #105 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #105 (line in Coconut source)


@_coconut_tco  #108 (line in Coconut source)
def localKatipContext(func: _coconut.typing.Callable[[LogContexts], LogContexts], m: T.Any) -> T.Any:  #108 (line in Coconut source)
    """
    localKatipContext :: KatipContext m => (LogContexts -> LogContexts) -> m a -> m a
    """  #111 (line in Coconut source)
    return _coconut_tail_call_of(_locally)("KatipContext", "localKatipContext", func, m)  #112 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(localKatipContext)  #108 (line in Coconut source)


@_coconut_tco  #115 (line in Coconut source)
def localKatipNamespace(func: _coconut.typing.Callable[[Namespace], Namespace], m: T.Any) -> T.Any:  #115 (line in Coconut source)
    """
    localKatipNamespace :: KatipContext m => (Namespace -> Namespace) -> m a -> m a
    """  #118 (line in Coconut source)
    return _coconut_tail_call_of(_locally)("KatipContext", "localKatipNamespace", func, m)  #119 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(localKatipNamespace)  #115 (line in Coconut source)


@_coconut_tco  #122 (line in Coconut source)
def katipAddNamespace(ns: Namespaced, m: T.Any) -> T.Any:  #122 (line in Coconut source)
    """
    katipAddNamespace :: KatipContext m => Namespace -> m a -> m a
    -- m, in a namespace inside of the one it's in
    """  #126 (line in Coconut source)
    return _coconut_tail_call_of(localKatipNamespace)(_coconut.operator.methodcaller("__mappend__", namespace(ns)), m)  #127 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(katipAddNamespace)  #122 (line in Coconut source)


@_coconut_tco  #130 (line in Coconut source)
def katipAddContext(payload: T.Any, m: T.Any) -> T.Any:  #130 (line in Coconut source)
    """
    katipAddContext :: (LogItem i, KatipContext m) => i -> m a -> m a
    -- m, with something more beside everything that it logs
    """  #134 (line in Coconut source)
    return _coconut_tail_call_of(localKatipContext)(_coconut.operator.methodcaller("__mappend__", liftPayload(payload)), m)  #135 (line in Coconut source)


# Logging:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(katipAddContext)  #130 (line in Coconut source)


@_coconut_tco  #141 (line in Coconut source)
def logItemM(loc: Maybe[Loc], severity: Severity, msg: LogStr) -> T.Any:  #141 (line in Coconut source)
    """
    logItemM :: (Applicative m, KatipContext m, HasCallStack) => Maybe Loc -> Severity -> LogStr -> m ()
    """  #144 (line in Coconut source)
    return _coconut_tail_call_of((bind))(getKatipContext,  #145 (line in Coconut source)
        (lambda ctx: (bind)(getKatipNamespace, (lambda ns: logItem(ctx, ns, loc, severity, msg)))))  #146 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(logItemM)  #141 (line in Coconut source)


@_coconut_tco  #150 (line in Coconut source)
def logFM(severity: Severity, msg: LogStr) -> T.Any:  #150 (line in Coconut source)
    """
    logFM :: (Applicative m, KatipContext m) => Severity -> LogStr -> m ()
    -- logs a message
    """  #154 (line in Coconut source)
    return _coconut_tail_call_of(logItemM)(nothing, severity, msg)  #155 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(logFM)  #150 (line in Coconut source)


@_coconut_tco  #158 (line in Coconut source)
def logLocM(severity: Severity, msg: LogStr) -> T.Any:  #158 (line in Coconut source)
    """
    logLocM :: (Applicative m, KatipContext m, HasCallStack) => Severity -> LogStr -> m ()
    -- logs a message, with where it was logged (as Haskell's logTM, which is Template Haskell)
    """  #162 (line in Coconut source)
    return _coconut_tail_call_of(logItemM)(getLoc(), severity, msg)  #163 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(logLocM)  #158 (line in Coconut source)


logTM = logLocM  #166 (line in Coconut source)


@_coconut_tco  #169 (line in Coconut source)
def logExceptionM(action: T.Any, severity: Severity) -> T.Any:  #169 (line in Coconut source)
    """
    logExceptionM :: (KatipContext m, MonadCatch m, Applicative m) => m a -> Severity -> m a
    -- if an action throws an exception, logs that before it goes on
    """  #173 (line in Coconut source)
    return _coconut_tail_call_of((catchAny))(action, (lambda e: (seqM)(logFM(severity, _exception_message(e)), throwM(e))))  #174 (line in Coconut source)


#: askLoggerIO :: (Applicative m, KatipContext m) => m (Severity -> LogStr -> IO ())
#: -- a function that logs as this monad does, for giving to something that only knows about IO
if not TYPE_CHECKING: _coconut_lazy_annotate_def(logExceptionM)  #169 (line in Coconut source)


askLoggerIO: T.Any = (bind)(getKatipContext, (lambda ctx: (bind)(getKatipNamespace,  #179 (line in Coconut source)
    (lambda ns: (bind)(getLogEnv,  #180 (line in Coconut source)
        (lambda env: pure(lambda severity, msg: runKatipT(env, logF(ctx, ns, severity, msg)))))))))  #181 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #179 (line in Coconut source)


# The monads:


class KatipContextTState(_coconut.NamedTuple("KatipContextTState", [("ltsLogEnv", 'LogEnv'), ("ltsContext", 'LogContexts'), ("ltsNamespace", 'Namespace')])):  #189 (line in Coconut source)
    """
    data KatipContextTState = KatipContextTState { ltsLogEnv :: LogEnv, ltsContext :: LogContexts, ltsNamespace :: Namespace }
    """  #196 (line in Coconut source)


    __slots__ = ()  #189 (line in Coconut source)
    _coconut_is_data = True  #189 (line in Coconut source)
    __match_args__ = ('ltsLogEnv', 'ltsContext', 'ltsNamespace')  #189 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #189 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #189 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #189 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #189 (line in Coconut source)
    def __eq__(self, other):  #189 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #189 (line in Coconut source)
    def __hash__(self):  #189 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #189 (line in Coconut source)
    if not TYPE_CHECKING:  #189 (line in Coconut source)
        ltsLogEnv: LogEnv  #189 (line in Coconut source)
        ltsContext: LogContexts  #189 (line in Coconut source)
        ltsNamespace: Namespace  #189 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #189 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #189 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #189 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #189 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #189 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (ltsLogEnv, ltsContext, ltsNamespace,) = _coconut.data_field_getters(3)  #189 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #189 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('ltsLogEnv', 'ltsContext', 'ltsNamespace'))  #189 (line in Coconut source)

_coconut_typevar_M_0 = _coconut.typing.TypeVar("_coconut_typevar_M_0", infer_variance=True)  #199 (line in Coconut source)
_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #199 (line in Coconut source)
if TYPE_CHECKING:  #199 (line in Coconut source)
    class _coconut_data_fields_KatipContextT(_coconut.typing.Tuple['ReaderT[KatipContextTState, _coconut_typevar_M_0, _coconut_typevar_A_0]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_M_0, _coconut_typevar_A_0]):  #199 (line in Coconut source)
        __match_args__ = ('unKatipContextT',)  #199 (line in Coconut source)
        def __new__(cls,  #199 (line in Coconut source)
            unKatipContextT: 'ReaderT[KatipContextTState, _coconut_typevar_M_0, _coconut_typevar_A_0]'):  #200 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #199 (line in Coconut source)
        @_coconut.property  #199 (line in Coconut source)
        def unKatipContextT(self) -> 'ReaderT[KatipContextTState, _coconut_typevar_M_0, _coconut_typevar_A_0]':  #199 (line in Coconut source)
            raise _coconut.NotImplementedError()  #199 (line in Coconut source)
else:  #199 (line in Coconut source)
    class _coconut_data_fields_KatipContextT(_coconut.NamedTuple("KatipContextT", [("unKatipContextT", 'ReaderT[KatipContextTState, _coconut_typevar_M_0, _coconut_typevar_A_0]')]), _coconut.typing.Generic[_coconut_typevar_M_0, _coconut_typevar_A_0]):  #199 (line in Coconut source)
        __slots__ = ()  #199 (line in Coconut source)
class KatipContextT(_coconut_data_fields_KatipContextT[_coconut_typevar_M_0, _coconut_typevar_A_0],  #199 (line in Coconut source)
    TransNewtype[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_M_0, _coconut_typevar_A_0]):  #201 (line in Coconut source)
    """
    newtype KatipContextT m a = KatipContextT { unKatipContextT :: ReaderT KatipContextTState m a }
    -- a monad that logs with a context and a namespace
    """  #205 (line in Coconut source)

    __slots__ = ()  #199 (line in Coconut source)
    _coconut_is_data = True  #199 (line in Coconut source)
    __match_args__ = ('unKatipContextT',)  #199 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #199 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #199 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #199 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #199 (line in Coconut source)
    def __eq__(self, other):  #199 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #199 (line in Coconut source)
    def __hash__(self):  #199 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #199 (line in Coconut source)
    if not TYPE_CHECKING:  #199 (line in Coconut source)
        unKatipContextT: ReaderT[KatipContextTState, _coconut_typevar_M_0, _coconut_typevar_A_0]  #199 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #199 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #199 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #199 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #199 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #199 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #199 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (unKatipContextT,) = _coconut.data_field_getters(1)  #199 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #199 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #199 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #199 (line in Coconut source)
        __iter_getitem__ = None  #199 (line in Coconut source)

    def _changed(self, **changes: _coconut.typing.Callable[[T.Any], T.Any]) -> KatipContextT[_coconut_typevar_M_0, _coconut_typevar_A_0]:  #207 (line in Coconut source)
        """With some parts of the state changed by functions."""  #208 (line in Coconut source)
        return KatipContextT(local(  #209 (line in Coconut source)
            lambda s: s._replace(  #210 (line in Coconut source)
                **{name: func(getattr(s, name)) for name, func in changes.items()}),  #211 (line in Coconut source)
            self.unKatipContextT))  #213 (line in Coconut source)


    @staticmethod  #216 (line in Coconut source)
    def __getLogEnv__() -> KatipContextT:  #217 (line in Coconut source)
        return KatipContextT(asks(((lambda _coconut_obj: _coconut_obj.ltsLogEnv) if TYPE_CHECKING else _coconut.operator.attrgetter("ltsLogEnv"))))  #217 (line in Coconut source)


    @_coconut_tco  #219 (line in Coconut source)
    def __localLogEnv__(self, func: _coconut.typing.Callable[[LogEnv], LogEnv]) -> KatipContextT[_coconut_typevar_M_0, _coconut_typevar_A_0]:  #219 (line in Coconut source)
        return _coconut_tail_call_of(self._changed)(ltsLogEnv=func)  #220 (line in Coconut source)


    @staticmethod  #222 (line in Coconut source)
    def __getKatipContext__() -> KatipContextT:  #223 (line in Coconut source)
        return KatipContextT(asks(((lambda _coconut_obj: _coconut_obj.ltsContext) if TYPE_CHECKING else _coconut.operator.attrgetter("ltsContext"))))  #223 (line in Coconut source)


    @_coconut_tco  #225 (line in Coconut source)
    def __localKatipContext__(  #225 (line in Coconut source)
        self,  #226 (line in Coconut source)
        func: _coconut.typing.Callable[[LogContexts], LogContexts]  #227 (line in Coconut source)
        ) -> KatipContextT[_coconut_typevar_M_0, _coconut_typevar_A_0]:  #228 (line in Coconut source)
        return _coconut_tail_call_of(self._changed)(ltsContext=func)  #229 (line in Coconut source)


    @staticmethod  #231 (line in Coconut source)
    def __getKatipNamespace__() -> KatipContextT:  #232 (line in Coconut source)
        return KatipContextT(asks(((lambda _coconut_obj: _coconut_obj.ltsNamespace) if TYPE_CHECKING else _coconut.operator.attrgetter("ltsNamespace"))))  #232 (line in Coconut source)


    @_coconut_tco  #234 (line in Coconut source)
    def __localKatipNamespace__(  #234 (line in Coconut source)
        self,  #235 (line in Coconut source)
        func: _coconut.typing.Callable[[Namespace], Namespace]  #236 (line in Coconut source)
        ) -> KatipContextT[_coconut_typevar_M_0, _coconut_typevar_A_0]:  #237 (line in Coconut source)
        return _coconut_tail_call_of(self._changed)(ltsNamespace=func)  #238 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('unKatipContextT',))  #238 (line in Coconut source)

@_coconut_tco  #241 (line in Coconut source)
def runKatipContextT(env: LogEnv, context: T.Any, ns: Namespaced, m: T.Any) -> T.Any:  #241 (line in Coconut source)
    """
    runKatipContextT :: LogItem c => LogEnv -> c -> Namespace -> KatipContextT m a -> m a
    -- starting with a context (such as (), or sl("version", 3)) and a namespace
    """  #245 (line in Coconut source)
    return _coconut_tail_call_of(runReaderT)(  #246 (line in Coconut source)
        KatipContextT.resolve(m).unKatipContextT,  #247 (line in Coconut source)
        KatipContextTState(env, liftPayload(context), namespace(ns)))  #248 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runKatipContextT)  #241 (line in Coconut source)


_coconut_typevar_M_1 = _coconut.typing.TypeVar("_coconut_typevar_M_1", infer_variance=True)  #252 (line in Coconut source)
_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #252 (line in Coconut source)
if TYPE_CHECKING:  #252 (line in Coconut source)
    class _coconut_data_fields_NoLoggingT(_coconut.typing.Tuple['IdentityT[_coconut_typevar_M_1, _coconut_typevar_A_1]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_M_1, _coconut_typevar_A_1]):  #252 (line in Coconut source)
        __match_args__ = ('unNoLoggingT',)  #252 (line in Coconut source)
        def __new__(cls, unNoLoggingT: 'IdentityT[_coconut_typevar_M_1, _coconut_typevar_A_1]'):  #252 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #252 (line in Coconut source)
        @_coconut.property  #252 (line in Coconut source)
        def unNoLoggingT(self) -> 'IdentityT[_coconut_typevar_M_1, _coconut_typevar_A_1]':  #252 (line in Coconut source)
            raise _coconut.NotImplementedError()  #252 (line in Coconut source)
else:  #252 (line in Coconut source)
    class _coconut_data_fields_NoLoggingT(_coconut.NamedTuple("NoLoggingT", [("unNoLoggingT", 'IdentityT[_coconut_typevar_M_1, _coconut_typevar_A_1]')]), _coconut.typing.Generic[_coconut_typevar_M_1, _coconut_typevar_A_1]):  #252 (line in Coconut source)
        __slots__ = ()  #252 (line in Coconut source)
class NoLoggingT(_coconut_data_fields_NoLoggingT[_coconut_typevar_M_1, _coconut_typevar_A_1], TransNewtype[_coconut_typevar_A_1], _coconut.typing.Generic[_coconut_typevar_M_1, _coconut_typevar_A_1]):  #252 (line in Coconut source)
    """
    newtype NoLoggingT m a = NoLoggingT { runNoLoggingT :: m a }
    -- a monad in which nothing that's logged goes anywhere
    """  #256 (line in Coconut source)

    __slots__ = ()  #252 (line in Coconut source)
    _coconut_is_data = True  #252 (line in Coconut source)
    __match_args__ = ('unNoLoggingT',)  #252 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #252 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #252 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #252 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #252 (line in Coconut source)
    def __eq__(self, other):  #252 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #252 (line in Coconut source)
    def __hash__(self):  #252 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #252 (line in Coconut source)
    if not TYPE_CHECKING:  #252 (line in Coconut source)
        unNoLoggingT: IdentityT[_coconut_typevar_M_1, _coconut_typevar_A_1]  #252 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #252 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #252 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #252 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #252 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #252 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #252 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (unNoLoggingT,) = _coconut.data_field_getters(1)  #252 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #252 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #252 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #252 (line in Coconut source)
        __iter_getitem__ = None  #252 (line in Coconut source)

    @staticmethod  #258 (line in Coconut source)
    @_coconut_tco  #259 (line in Coconut source)
    def __getLogEnv__() -> T.Any:  #259 (line in Coconut source)
        return _coconut_tail_call_of(NoLoggingT.__liftIO__)(initLogEnv("NoLoggingT", "no-logging"))  #260 (line in Coconut source)


    def __localLogEnv__(self, _: T.Any) -> NoLoggingT[_coconut_typevar_M_1, _coconut_typevar_A_1]:  #262 (line in Coconut source)
        return self  #262 (line in Coconut source)


    @staticmethod  #264 (line in Coconut source)
    @_coconut_tco  #265 (line in Coconut source)
    def __getKatipContext__() -> T.Any:  #265 (line in Coconut source)
        return _coconut_tail_call_of(NoLoggingT.__pure__)(LogContexts())  #265 (line in Coconut source)


    def __localKatipContext__(self, _: T.Any) -> NoLoggingT[_coconut_typevar_M_1, _coconut_typevar_A_1]:  #267 (line in Coconut source)
        return self  #267 (line in Coconut source)


    @staticmethod  #269 (line in Coconut source)
    @_coconut_tco  #270 (line in Coconut source)
    def __getKatipNamespace__() -> T.Any:  #270 (line in Coconut source)
        return _coconut_tail_call_of(NoLoggingT.__pure__)(Namespace())  #270 (line in Coconut source)


    def __localKatipNamespace__(self, _: T.Any) -> NoLoggingT[_coconut_typevar_M_1, _coconut_typevar_A_1]:  #272 (line in Coconut source)
        return self  #272 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('unNoLoggingT',))  #272 (line in Coconut source)

def runNoLoggingT(m: T.Any) -> T.Any:  #275 (line in Coconut source)
    """
    runNoLoggingT :: NoLoggingT m a -> m a
    """  #278 (line in Coconut source)
    return NoLoggingT.resolve(m).unNoLoggingT.runIdentityT  #279 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runNoLoggingT)  #275 (line in Coconut source)


__all__ = [  #282 (line in Coconut source)
    "getKatipContext",  #283 (line in Coconut source)
    "getKatipNamespace",  #284 (line in Coconut source)
    "logTM",  #285 (line in Coconut source)
    "askLoggerIO",  #286 (line in Coconut source)
    "LogContexts",  #287 (line in Coconut source)
    "liftPayload",  #288 (line in Coconut source)
    "KatipContext",  #289 (line in Coconut source)
    "localKatipContext",  #290 (line in Coconut source)
    "localKatipNamespace",  #291 (line in Coconut source)
    "katipAddNamespace",  #292 (line in Coconut source)
    "katipAddContext",  #293 (line in Coconut source)
    "logItemM",  #294 (line in Coconut source)
    "logFM",  #295 (line in Coconut source)
    "logLocM",  #296 (line in Coconut source)
    "logExceptionM",  #297 (line in Coconut source)
    "KatipContextTState",  #298 (line in Coconut source)
    "KatipContextT",  #299 (line in Coconut source)
    "runKatipContextT",  #300 (line in Coconut source)
    "NoLoggingT",  #301 (line in Coconut source)
    "runNoLoggingT"]  #302 (line in Coconut source)
