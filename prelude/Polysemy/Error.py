#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xd1a73e79

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../prelude-source/Polysemy/Error.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Polysemy.Error (from the polysemy package): an effect for errors, which are
values of any type.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

from prelude.base.classes import fmap  #8 (line in Coconut source)
from prelude.base.io import IO  #9 (line in Coconut source)
from prelude.base.types import Either  #10 (line in Coconut source)
from prelude.base.types import Just  #10 (line in Coconut source)
from prelude.base.types import Left  #10 (line in Coconut source)
from prelude.base.types import Maybe  #10 (line in Coconut source)
from prelude.base.types import Right  #10 (line in Coconut source)
from prelude.base.types import either  #10 (line in Coconut source)
from prelude.base.types import maybe  #10 (line in Coconut source)
from prelude.base.types import nothing  #10 (line in Coconut source)
from prelude.Control.Exception import throwIO  #11 (line in Coconut source)
from prelude.Control.Exception import try_ as _try  #12 (line in Coconut source)
from prelude.Control.Exception import tryJust as _try_just  #13 (line in Coconut source)
from prelude.Polysemy.Final import bindS  #14 (line in Coconut source)
from prelude.Polysemy.Final import getInitialStateS  #14 (line in Coconut source)
from prelude.Polysemy.Final import interpretFinal  #14 (line in Coconut source)
from prelude.Polysemy.Final import runS  #14 (line in Coconut source)
from prelude.Polysemy.Final import withStrategicToFinal  #14 (line in Coconut source)
from prelude.Polysemy.Internal import Action  #21 (line in Coconut source)
from prelude.Polysemy.Internal import Effect  #21 (line in Coconut source)
from prelude.Polysemy.Internal import Sem  #21 (line in Coconut source)
from prelude.Polysemy.Internal import Union  #21 (line in Coconut source)
from prelude.Polysemy.Internal import asSem  #21 (line in Coconut source)
from prelude.Polysemy.Internal import bindT  #21 (line in Coconut source)
from prelude.Polysemy.Internal import embed  #21 (line in Coconut source)
from prelude.Polysemy.Internal import fill  #21 (line in Coconut source)
from prelude.Polysemy.Internal import forward  #21 (line in Coconut source)
from prelude.Polysemy.Internal import getInitialStateT  #21 (line in Coconut source)
from prelude.Polysemy.Internal import interpretH  #21 (line in Coconut source)
from prelude.Polysemy.Internal import isFor  #21 (line in Coconut source)
from prelude.Polysemy.Internal import past  #21 (line in Coconut source)
from prelude.Polysemy.Internal import runT  #21 (line in Coconut source)
from prelude.Polysemy.Internal import send  #21 (line in Coconut source)
from prelude.Polysemy.Internal import stepping  #21 (line in Coconut source)
from prelude.Polysemy.Internal import weave  #21 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #42 (line in Coconut source)
class Error(Effect[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #42 (line in Coconut source)
    """
    data Error e m a where
        Throw :: e -> Error e m a
        Catch :: forall e m a. m a -> (e -> m a) -> Error e m a
    """  #47 (line in Coconut source)


class Throw(_coconut.NamedTuple("Throw", [("thrown", 'T.Any')]), Error[T.Any]):  #50 (line in Coconut source)
    __slots__ = ()  #50 (line in Coconut source)
    _coconut_is_data = True  #50 (line in Coconut source)
    __match_args__ = ('thrown',)  #50 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #50 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #50 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #50 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #50 (line in Coconut source)
    def __eq__(self, other):  #50 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #50 (line in Coconut source)
    def __hash__(self):  #50 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #50 (line in Coconut source)
    if not TYPE_CHECKING:  #50 (line in Coconut source)
        thrown: T.Any  #50 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #50 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #50 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #50 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #50 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #50 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (thrown,) = _coconut.data_field_getters(1)  #50 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #50 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #50 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #50 (line in Coconut source)
        __iter_getitem__ = None  #50 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('thrown',))  #50 (line in Coconut source)
class Catch(_coconut.NamedTuple("Catch", [("action", 'Action[T.Any]'), ("handler", '_coconut.typing.Callable[[T.Any], Action[T.Any]]')]), Error[T.Any]):  #51 (line in Coconut source)
    __slots__ = ()  #51 (line in Coconut source)
    _coconut_is_data = True  #51 (line in Coconut source)
    __match_args__ = ('action', 'handler')  #51 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #51 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #51 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #51 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #51 (line in Coconut source)
    def __eq__(self, other):  #51 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #51 (line in Coconut source)
    def __hash__(self):  #51 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #51 (line in Coconut source)
    if not TYPE_CHECKING:  #51 (line in Coconut source)
        action: Action[T.Any]  #51 (line in Coconut source)
        handler: _coconut.typing.Callable[[T.Any], Action[T.Any]]  #51 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #51 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #51 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #51 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #51 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #51 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (action, handler,) = _coconut.data_field_getters(2)  #51 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #51 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #51 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #51 (line in Coconut source)
        __iter_getitem__ = None  #51 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('action', 'handler'))  #51 (line in Coconut source)


@_coconut_tco  #54 (line in Coconut source)
def throw(err: T.Any) -> Sem[T.Any]:  #54 (line in Coconut source)
    """
    throw :: Member (Error e) r => e -> Sem r a
    """  #57 (line in Coconut source)
    return _coconut_tail_call_of(send)(Throw(err))  #58 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(throw)  #54 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #61 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #61 (line in Coconut source)

@_coconut_tco  #64 (line in Coconut source)
def catch(m: Action[_coconut_typevar_A_1], handler: _coconut.typing.Callable[[T.Any], Action[_coconut_typevar_B_0]]) -> Sem[_coconut.Union[_coconut_typevar_A_1, _coconut_typevar_B_0]]:  #61 (line in Coconut source)
    """
    catch :: Member (Error e) r => Sem r a -> (e -> Sem r a) -> Sem r a
    """  #64 (line in Coconut source)
    return _coconut_tail_call_of(send)(Catch(m, handler))  #65 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(catch)  #61 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #68 (line in Coconut source)

@_coconut_tco  #71 (line in Coconut source)
def fromEither(x: Either[T.Any, _coconut_typevar_A_2]) -> Sem[_coconut_typevar_A_2]:  #68 (line in Coconut source)
    """
    fromEither :: Member (Error e) r => Either e a -> Sem r a
    """  #71 (line in Coconut source)
    return _coconut_tail_call_of(either)(throw, Sem.__pure__, x)  #72 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromEither)  #68 (line in Coconut source)


@_coconut_tco  #75 (line in Coconut source)
def fromEitherM(m: T.Any) -> Sem[T.Any]:  #75 (line in Coconut source)
    """
    fromEitherM :: forall e m r a. (Member (Error e) r, Member (Embed m) r) => m (Either e a) -> Sem r a
    """  #78 (line in Coconut source)
    return _coconut_tail_call_of(embed(m).__bind__)(fromEither)  #79 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromEitherM)  #75 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #82 (line in Coconut source)

@_coconut_tco  #86 (line in Coconut source)
def fromException(io: IO[_coconut_typevar_A_3], exc_type: T.Any=Exception) -> Sem[_coconut_typevar_A_3]:  #82 (line in Coconut source)
    """
    fromException :: forall e r a. (Exception e, Member (Error e) r, Member (Embed IO) r) => IO a -> Sem r a
    -- throws any exception of a type (or of a tuple of them) as an error
    """  #86 (line in Coconut source)
    return _coconut_tail_call_of(fromExceptionVia)(ident, io, exc_type)  #87 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromException)  #82 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #90 (line in Coconut source)

@_coconut_tco  #97 (line in Coconut source)
def fromExceptionVia(  #90 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any], T.Any],  #91 (line in Coconut source)
    io: IO[_coconut_typevar_A_4],  #92 (line in Coconut source)
    exc_type: T.Any=Exception  #93 (line in Coconut source)
    ) -> Sem[_coconut_typevar_A_4]:  #94 (line in Coconut source)
    """
    fromExceptionVia :: (Exception exc, Member (Error err) r, Member (Embed IO) r) => (exc -> err) -> IO a -> Sem r a
    """  #97 (line in Coconut source)
    return _coconut_tail_call_of(embed(_try(io, exc_type)).__bind__)(_coconut_partial(either, _coconut_base_compose(func, (throw, 0, False)), Sem.__pure__))  #98 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromExceptionVia)  #90 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #101 (line in Coconut source)

@_coconut_tco  #104 (line in Coconut source)
def fromExceptionSem(m: Action[_coconut_typevar_A_5], exc_type: T.Any=Exception) -> Sem[_coconut_typevar_A_5]:  #101 (line in Coconut source)
    """
    fromExceptionSem :: forall e r a. (Exception e, Member (Error e) r, Member (Final IO) r) => Sem r a -> Sem r a
    """  #104 (line in Coconut source)
    return _coconut_tail_call_of(fromExceptionSemVia)(ident, m, exc_type)  #105 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromExceptionSem)  #101 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #108 (line in Coconut source)

@_coconut_tco  #115 (line in Coconut source)
def fromExceptionSemVia(  #108 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any], T.Any],  #109 (line in Coconut source)
    m: Action[_coconut_typevar_A_6],  #110 (line in Coconut source)
    exc_type: T.Any=Exception  #111 (line in Coconut source)
    ) -> Sem[_coconut_typevar_A_6]:  #112 (line in Coconut source)
    """
    fromExceptionSemVia :: (Exception exc, Member (Error err) r, Member (Final IO) r) => (exc -> err) -> Sem r a -> Sem r a
    """  #115 (line in Coconut source)
    return _coconut_tail_call_of(withStrategicToFinal(runS(m).__bind__(lambda io: getInitialStateS.__fmap__(lambda state:  #116 (line in Coconut source)
        ((fmap)(_coconut_lambda_partial(either, lambda e: fill(state, Left(e)), _coconut_partial(fmap, Right)),  #118 (line in Coconut source)
        _try(io, exc_type))  #117 (line in Coconut source)
        )))).__bind__)(_coconut_partial(either, _coconut_base_compose(func, (throw, 0, False)), Sem.__pure__))  #119 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromExceptionSemVia)  #108 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #122 (line in Coconut source)

@_coconut_tco  #125 (line in Coconut source)
def note(err: T.Any, x: Maybe[_coconut_typevar_A_7]) -> Sem[_coconut_typevar_A_7]:  #122 (line in Coconut source)
    """
    note :: Member (Error e) r => e -> Maybe a -> Sem r a
    """  #125 (line in Coconut source)
    return _coconut_tail_call_of(maybe)(throw(err), Sem.__pure__, x)  #126 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(note)  #122 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #129 (line in Coconut source)

@_coconut_tco  #132 (line in Coconut source)
def try_(m: Action[_coconut_typevar_A_8]) -> Sem[Either[T.Any, _coconut_typevar_A_8]]:  #129 (line in Coconut source)
    """
    try :: Member (Error e) r => Sem r a -> Sem r (Either e a)
    """  #132 (line in Coconut source)
    return _coconut_tail_call_of(catch)(asSem(m).__fmap__(Right), lambda e: Sem.__pure__(Left(e)))  #133 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(try_)  #129 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #136 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #136 (line in Coconut source)

@_coconut_tco  #139 (line in Coconut source)
def tryJust(pred: _coconut.typing.Callable[[T.Any], Maybe[_coconut_typevar_B_1]], m: Action[_coconut_typevar_A_9]) -> Sem[Either[_coconut_typevar_B_1, _coconut_typevar_A_9]]:  #136 (line in Coconut source)
    """
    tryJust :: Member (Error e) r => (e -> Maybe b) -> Sem r a -> Sem r (Either b a)
    """  #139 (line in Coconut source)
    return _coconut_tail_call_of(try_(m).__bind__)(_coconut_lambda_partial(either,  #140 (line in Coconut source)
        lambda e: maybe(throw(e), _coconut_base_compose(Left, (Sem.__pure__, 0, False)), pred(e)),  #141 (line in Coconut source)
        _coconut_base_compose(Right, (Sem.__pure__, 0, False))))  #142 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tryJust)  #136 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #146 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #146 (line in Coconut source)

@_coconut_tco  #153 (line in Coconut source)
def catchJust(  #146 (line in Coconut source)
    pred: _coconut.typing.Callable[[T.Any], Maybe[T.Any]],  #147 (line in Coconut source)
    m: Action[_coconut_typevar_A_10],  #148 (line in Coconut source)
    handler: _coconut.typing.Callable[[T.Any], Action[_coconut_typevar_B_2]]  #149 (line in Coconut source)
    ) -> Sem[_coconut.Union[_coconut_typevar_A_10, _coconut_typevar_B_2]]:  #150 (line in Coconut source)
    """
    catchJust :: Member (Error e) r => (e -> Maybe b) -> Sem r a -> (b -> Sem r a) -> Sem r a
    """  #153 (line in Coconut source)
    return _coconut_tail_call_of(catch)(m, lambda e: maybe(throw(e), handler, pred(e)))  #154 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(catchJust)  #146 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #157 (line in Coconut source)

@_coconut_tco  #160 (line in Coconut source)
def runError(m: Action[_coconut_typevar_A_11]) -> Sem[Either[T.Any, _coconut_typevar_A_11]]:  #157 (line in Coconut source)
    """
    runError :: Sem (Error e ': r) a -> Sem r (Either e a)
    """  #160 (line in Coconut source)
    @_coconut_tco  #161 (line in Coconut source)
    def _coconut_where_step_0(op: Union, rest: _coconut.typing.Callable[[T.Any], Sem[T.Any]]) -> Sem[T.Any]:  #162 (line in Coconut source)
        goes_on = _coconut_lambda_partial(either, lambda e: Sem.__pure__(Left(e)), _coconut_base_compose(rest, (runError, 0, False)))  #163 (line in Coconut source)
        if not isFor(Error, op):  #164 (line in Coconut source)
            return _coconut_tail_call_of(forward(weave(  #165 (line in Coconut source)
                Right(()),  #166 (line in Coconut source)
                _coconut_lambda_partial(either, lambda e: Sem.__pure__(Left(e)), runError),  #167 (line in Coconut source)
                _coconut_partial(either, const(nothing), Just),  #168 (line in Coconut source)
                past(Error, op)  #169 (line in Coconut source)
                )).__bind__)(goes_on)  #170 (line in Coconut source)
        weaving = op.weaving  #171 (line in Coconut source)
        operation: _coconut.typing.Union[Throw, Catch] = weaving.weaveEffect  #172 (line in Coconut source)

        @_coconut_tco  #174 (line in Coconut source)
        def inside(action: Action[T.Any]) -> Sem[T.Any]:  #174 (line in Coconut source)
            return _coconut_tail_call_of(runError)(weaving.weaveDistrib(fill(weaving.weaveState, action)))  #175 (line in Coconut source)

        if not TYPE_CHECKING: _coconut_lazy_annotate_def(inside, None, lambda: {"Action": lambda: Action, "T": lambda: T, "Sem": lambda: Sem})  #174 (line in Coconut source)


        finished = _coconut_base_compose(_coconut_partial(fmap, weaving.weaveResult), (goes_on, 0, False))  #177 (line in Coconut source)
        _coconut_case_match_to_0 = operation  #178 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #179 (line in Coconut source)
        if TYPE_CHECKING:  #179 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #179 (line in Coconut source)
            _coconut_match_set_name_err = _coconut.unmatched  #179 (line in Coconut source)
            err = _coconut.unmatched  #179 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Throw):  #179 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_data_fields(_coconut_case_match_to_0, Throw, 'Throw', 1)  #179 (line in Coconut source)
            if _coconut_match_temp_0 is not None:  #179 (line in Coconut source)
                _coconut_match_set_name_err = _coconut_match_temp_0[0]  #179 (line in Coconut source)
                _coconut_case_match_check_0 = True  #179 (line in Coconut source)
        if _coconut_case_match_check_0:  #179 (line in Coconut source)
            err = _coconut_match_set_name_err  #179 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #179 (line in Coconut source)
            return _coconut_tail_call_of(Sem.__pure__)(Left(err))  #180 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #181 (line in Coconut source)
            if TYPE_CHECKING:  #181 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #181 (line in Coconut source)
                _coconut_match_set_name_action = _coconut.unmatched  #181 (line in Coconut source)
                _coconut_match_set_name_handler = _coconut.unmatched  #181 (line in Coconut source)
                action = _coconut.unmatched  #181 (line in Coconut source)
                handler = _coconut.unmatched  #181 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Catch):  #181 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_data_fields(_coconut_case_match_to_0, Catch, 'Catch', 2)  #181 (line in Coconut source)
                if _coconut_match_temp_1 is not None:  #181 (line in Coconut source)
                    _coconut_match_set_name_action = _coconut_match_temp_1[0]  #181 (line in Coconut source)
                    _coconut_match_set_name_handler = _coconut_match_temp_1[1]  #181 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #181 (line in Coconut source)
            if _coconut_case_match_check_0:  #181 (line in Coconut source)
                action = _coconut_match_set_name_action  #181 (line in Coconut source)
                handler = _coconut_match_set_name_handler  #181 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #181 (line in Coconut source)
                return _coconut_tail_call_of(inside(action).__bind__)(_coconut_lambda_partial(either,  #182 (line in Coconut source)
                    lambda e: inside(handler(e)).__bind__(finished),  #183 (line in Coconut source)
                    _coconut_base_compose(Right, (finished, 0, False))))  #184 (line in Coconut source)


        if _coconut_case_match_check_0 is False:  #178 (line in Coconut source)
            if TYPE_CHECKING:  #178 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #178 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_0, Throw) or _coconut.isinstance(_coconut_case_match_to_0, Catch):  #178 (line in Coconut source)
                    _coconut.match_already_handled()  #178 (line in Coconut source)
                else:  #178 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_0)  #178 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_0)  #178 (line in Coconut source)
                assert not _coconut.isinstance(operation, (Throw, Catch))  #178 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_step_0, None, lambda: {"Union": lambda: Union, "_coconut": lambda: _coconut, "T": lambda: T, "Sem": lambda: Sem})  #162 (line in Coconut source)


    return _coconut_tail_call_of(stepping)(lambda x: Sem.__pure__(Right(x)), _coconut_where_step_0, m)  #161 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(runError)  #157 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #188 (line in Coconut source)

@_coconut_tco  #191 (line in Coconut source)
def mapError(func: _coconut.typing.Callable[[T.Any], T.Any], m: Action[_coconut_typevar_A_12]) -> Sem[_coconut_typevar_A_12]:  #188 (line in Coconut source)
    """
    mapError :: forall e1 e2 r a. Member (Error e2) r => (e1 -> e2) -> Sem (Error e1 ': r) a -> Sem r a
    """  #191 (line in Coconut source)
    if TYPE_CHECKING:  #193 (line in Coconut source)
        @_coconut_tco  #193 (line in Coconut source)
        def _coconut_where_handler_0(op: _coconut.typing.Union[Throw, Catch]) -> Sem[T.Any]:  #193 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #193 (line in Coconut source)
                if _coconut.isinstance(op, Throw) or _coconut.isinstance(op, Catch):  #193 (line in Coconut source)
                    pass  #193 (line in Coconut source)
                else:  #193 (line in Coconut source)
                    _coconut.match_must_be_total(op)  #193 (line in Coconut source)
            if _coconut.isinstance(op, Throw):  #195 (line in Coconut source)
                err = op.thrown  #195 (line in Coconut source)
                return throw(func(err))  #195 (line in Coconut source)
            if _coconut.isinstance(op, Catch):  #196 (line in Coconut source)
                action = op.action  #196 (line in Coconut source)
                on_error = op.handler  #196 (line in Coconut source)
                return runT(action).__bind__(lambda first: bindT(on_error).__bind__(lambda second: (  #197 (line in Coconut source)
                    runError(first).__bind__(_coconut_lambda_partial(either,  #198 (line in Coconut source)
                        lambda e: getInitialStateT  #199 (line in Coconut source)
                        .__bind__(lambda state: runError(second(fill(state, e))))  #200 (line in Coconut source)
                        .__bind__(_coconut_partial(either, _coconut_base_compose(func, (throw, 0, False)), Sem.__pure__)),  #201 (line in Coconut source)
                        Sem.__pure__)))))  #202 (line in Coconut source)


            raise _coconut.NotImplementedError  #193 (line in Coconut source)
    else:  #193 (line in Coconut source)
        @_coconut_tco  #193 (line in Coconut source)
        @_coconut_match_params('1 op', {"op": '_coconut.typing.Union[Throw, Catch]', "return": 'Sem[T.Any]'}, closure={"_coconut": lambda: _coconut, "Throw": lambda: Throw, "Catch": lambda: Catch, "Sem": lambda: Sem, "T": lambda: T})  #193 (line in Coconut source)
        def _coconut_where_handler_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #193 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #193 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #193 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #193 (line in Coconut source)
            if not _coconut_match_check_0:  #195 (line in Coconut source)
                if _coconut_match_args_len == 1:  #195 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0]  #195 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_2, Throw):  #195 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_data_fields(_coconut_match_temp_2, Throw, 'Throw', 1)  #195 (line in Coconut source)
                        if _coconut_match_temp_3 is not None:  #195 (line in Coconut source)
                            _coconut_match_set_name_err = _coconut_match_temp_3[0]  #195 (line in Coconut source)
                            if not _coconut_match_kwargs:  #195 (line in Coconut source)
                                _coconut_match_check_0 = True  #195 (line in Coconut source)
                if _coconut_match_check_0:  #195 (line in Coconut source)
                    err = _coconut_match_set_name_err  #195 (line in Coconut source)

                    return _coconut_tail_call_of(throw)(func(err))  #195 (line in Coconut source)

            if not _coconut_match_check_0:  #196 (line in Coconut source)
                if _coconut_match_args_len == 1:  #196 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0]  #196 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_4, Catch):  #196 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_data_fields(_coconut_match_temp_4, Catch, 'Catch', 2)  #196 (line in Coconut source)
                        if _coconut_match_temp_5 is not None:  #196 (line in Coconut source)
                            _coconut_match_set_name_action = _coconut_match_temp_5[0]  #196 (line in Coconut source)
                            _coconut_match_set_name_on_error = _coconut_match_temp_5[1]  #196 (line in Coconut source)
                            if not _coconut_match_kwargs:  #196 (line in Coconut source)
                                _coconut_match_check_0 = True  #196 (line in Coconut source)
                if _coconut_match_check_0:  #196 (line in Coconut source)
                    action = _coconut_match_set_name_action  #196 (line in Coconut source)
                    on_error = _coconut_match_set_name_on_error  #196 (line in Coconut source)

                    return _coconut_tail_call_of(runT(action).__bind__)(lambda first: bindT(on_error).__bind__(lambda second: (  #197 (line in Coconut source)
                        runError(first).__bind__(_coconut_lambda_partial(either,  #198 (line in Coconut source)
                            lambda e: getInitialStateT  #199 (line in Coconut source)
                            .__bind__(lambda state: runError(second(fill(state, e))))  #200 (line in Coconut source)
                            .__bind__(_coconut_partial(either, _coconut_base_compose(func, (throw, 0, False)), Sem.__pure__)),  #201 (line in Coconut source)
                            Sem.__pure__)))))  #202 (line in Coconut source)



            if _coconut_match_check_0 is False:  #193 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def handler', _coconut_match_args, _coconut_match_kwargs)  #193 (line in Coconut source)




    return _coconut_tail_call_of(interpretH)(Error, _coconut_where_handler_0, m)  #192 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapError)  #188 (line in Coconut source)


class _Thrown(Exception):  #207 (line in Coconut source)
    """An error from inside an errorToIOFinal, on its way out of it."""  #208 (line in Coconut source)

    def __init__(self, uid: object, err: T.Any) -> None:  #210 (line in Coconut source)
        super().__init__(  #211 (line in Coconut source)
            "errorToIOFinal: Escaped opaque exception. This should only happen if the "  #212 (line in Coconut source)
            + "computation that threw the exception was somehow invoked outside of the "  #213 (line in Coconut source)
            + "argument of errorToIOFinal; for example, if you async_ an exceptional "  #214 (line in Coconut source)
            + "computation inside of the argument provided to errorToIOFinal, and then "  #215 (line in Coconut source)
            + f"await_ it outside of that argument. The error was: {err!r}")  #216 (line in Coconut source)
        self.uid = uid  # NOQA (an exception's own fields)  #218 (line in Coconut source)
        self.err = err  # NOQA (an exception's own fields)  #219 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  # NOQA (an exception's own fields)  #219 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  # NOQA (an exception's own fields)  #219 (line in Coconut source)

@_coconut_tco  #222 (line in Coconut source)
def _catching(uid: object, io: IO[T.Any], handler: _coconut.typing.Callable[[T.Any], IO[T.Any]]) -> IO[T.Any]:  #222 (line in Coconut source)
    _coconut_where_caught_0 = lambda e: (  #224 (line in Coconut source)
        Just(e.err) if (_coconut.isinstance)(e, _Thrown) and e.uid is uid else nothing)  #225 (line in Coconut source)


    return _coconut_tail_call_of(_try_just(_coconut_where_caught_0, io).__bind__)(_coconut_partial(either, handler, IO.__pure__))  #223 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_catching)  #222 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #229 (line in Coconut source)

@_coconut_tco  #234 (line in Coconut source)
def errorToIOFinal(m: Action[_coconut_typevar_A_13]) -> Sem[Either[T.Any, _coconut_typevar_A_13]]:  #229 (line in Coconut source)
    """
    errorToIOFinal :: forall e r a. Member (Final IO) r => Sem (Error e ': r) a -> Sem r (Either e a)
    -- throws errors as exceptions in IO, so that interpreters in IO, such as
    --  asyncToIOFinal, see them, and state that's kept there outlives them
    """  #234 (line in Coconut source)
    return _coconut_tail_call_of(withStrategicToFinal)(bindS(lambda uid: _as_exceptions(uid, m)).__bind__(lambda func: (  #235 (line in Coconut source)
        getInitialStateS.__fmap__(lambda state: IO(object).__bind__(lambda uid: _catching(  #236 (line in Coconut source)
            uid,  #237 (line in Coconut source)
            fmap(_coconut_partial(fmap, Right), func(fill(state, uid))),  #238 (line in Coconut source)
            lambda err: IO.__pure__(fill(state, Left(err)))))))))  #239 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(errorToIOFinal)  #229 (line in Coconut source)


_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #244 (line in Coconut source)

@_coconut_tco  #245 (line in Coconut source)
def _as_exceptions(uid: object, m: Action[_coconut_typevar_A_14]) -> Sem[_coconut_typevar_A_14]:  #244 (line in Coconut source)
    if TYPE_CHECKING:  #246 (line in Coconut source)
        @_coconut_tco  #246 (line in Coconut source)
        def _coconut_where_handler_1(op: _coconut.typing.Union[Throw, Catch]) -> Sem[T.Any]:  #246 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #246 (line in Coconut source)
                if _coconut.isinstance(op, Throw) or _coconut.isinstance(op, Catch):  #246 (line in Coconut source)
                    pass  #246 (line in Coconut source)
                else:  #246 (line in Coconut source)
                    _coconut.match_must_be_total(op)  #246 (line in Coconut source)
            if _coconut.isinstance(op, Throw):  #248 (line in Coconut source)
                _coconut_case_err_0 = op.thrown  #248 (line in Coconut source)
                return Sem.__pure__(throwIO(_Thrown(uid, _coconut_case_err_0)))  #248 (line in Coconut source)
            if _coconut.isinstance(op, Catch):  #249 (line in Coconut source)
                action = op.action  #249 (line in Coconut source)
                on_error = op.handler  #249 (line in Coconut source)
                return runS(action).__bind__(lambda io: bindS(on_error).__bind__(lambda func: (  #250 (line in Coconut source)
                    getInitialStateS.__fmap__(  #251 (line in Coconut source)
                        lambda state: _catching(uid, io, lambda err: func(fill(state, err)))))))  #252 (line in Coconut source)


            raise _coconut.NotImplementedError  #246 (line in Coconut source)
    else:  #246 (line in Coconut source)
        @_coconut_tco  #246 (line in Coconut source)
        @_coconut_match_params('1 op', {"op": '_coconut.typing.Union[Throw, Catch]', "return": 'Sem[T.Any]'}, closure={"_coconut": lambda: _coconut, "Throw": lambda: Throw, "Catch": lambda: Catch, "Sem": lambda: Sem, "T": lambda: T})  #246 (line in Coconut source)
        def _coconut_where_handler_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #246 (line in Coconut source)

            _coconut_match_check_1 = False  # type: _coconut.bool  #246 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #246 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #246 (line in Coconut source)
            if not _coconut_match_check_1:  #248 (line in Coconut source)
                if _coconut_match_args_len == 1:  #248 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[0]  #248 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_6, Throw):  #248 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_data_fields(_coconut_match_temp_6, Throw, 'Throw', 1)  #248 (line in Coconut source)
                        if _coconut_match_temp_7 is not None:  #248 (line in Coconut source)
                            _coconut_match_set_name_err = _coconut_match_temp_7[0]  #248 (line in Coconut source)
                            if not _coconut_match_kwargs:  #248 (line in Coconut source)
                                _coconut_match_check_1 = True  #248 (line in Coconut source)
                if _coconut_match_check_1:  #248 (line in Coconut source)
                    err = _coconut_match_set_name_err  #248 (line in Coconut source)

                    return _coconut_tail_call_of(Sem.__pure__)(throwIO(_Thrown(uid, err)))  #248 (line in Coconut source)

            if not _coconut_match_check_1:  #249 (line in Coconut source)
                if _coconut_match_args_len == 1:  #249 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[0]  #249 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_8, Catch):  #249 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_data_fields(_coconut_match_temp_8, Catch, 'Catch', 2)  #249 (line in Coconut source)
                        if _coconut_match_temp_9 is not None:  #249 (line in Coconut source)
                            _coconut_match_set_name_action = _coconut_match_temp_9[0]  #249 (line in Coconut source)
                            _coconut_match_set_name_on_error = _coconut_match_temp_9[1]  #249 (line in Coconut source)
                            if not _coconut_match_kwargs:  #249 (line in Coconut source)
                                _coconut_match_check_1 = True  #249 (line in Coconut source)
                if _coconut_match_check_1:  #249 (line in Coconut source)
                    action = _coconut_match_set_name_action  #249 (line in Coconut source)
                    on_error = _coconut_match_set_name_on_error  #249 (line in Coconut source)

                    return _coconut_tail_call_of(runS(action).__bind__)(lambda io: bindS(on_error).__bind__(lambda func: (  #250 (line in Coconut source)
                        getInitialStateS.__fmap__(  #251 (line in Coconut source)
                            lambda state: _catching(uid, io, lambda err: func(fill(state, err)))))))  #252 (line in Coconut source)



            if _coconut_match_check_1 is False:  #246 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def handler', _coconut_match_args, _coconut_match_kwargs)  #246 (line in Coconut source)




    return _coconut_tail_call_of(interpretFinal)(Error, _coconut_where_handler_1, m)  #245 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_as_exceptions)  #244 (line in Coconut source)


__all__ = [  #257 (line in Coconut source)
    "Error",  #258 (line in Coconut source)
    "Throw",  #259 (line in Coconut source)
    "Catch",  #260 (line in Coconut source)
    "throw",  #261 (line in Coconut source)
    "catch",  #262 (line in Coconut source)
    "fromEither",  #263 (line in Coconut source)
    "fromEitherM",  #264 (line in Coconut source)
    "fromException",  #265 (line in Coconut source)
    "fromExceptionVia",  #266 (line in Coconut source)
    "fromExceptionSem",  #267 (line in Coconut source)
    "fromExceptionSemVia",  #268 (line in Coconut source)
    "note",  #269 (line in Coconut source)
    "try_",  #270 (line in Coconut source)
    "tryJust",  #271 (line in Coconut source)
    "catchJust",  #272 (line in Coconut source)
    "runError",  #273 (line in Coconut source)
    "mapError",  #274 (line in Coconut source)
    "errorToIOFinal"]  #275 (line in Coconut source)
