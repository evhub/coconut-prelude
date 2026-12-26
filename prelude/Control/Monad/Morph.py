#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x38f8f173

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../prelude-source/Control/Monad/Morph.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Monad.Morph (the mmorph package): changing the monad inside a monad
transformer. hoist(nat, t) applies nat, a function from one monad to another
(such as lift, generalize, or atomically), to the actions that t runs:

    hoist(generalize, counter)  # a StateT over Identity, over IO instead

A transformer of your own supports hoist with a __hoist__(self, nat) method,
and embed with __embed__(self, func).
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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



if TYPE_CHECKING:  #12 (line in Coconut source)
    import typing as T  #12 (line in Coconut source)
else:  #12 (line in Coconut source)
    try:  #12 (line in Coconut source)
        T = _coconut.typing  #12 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #12 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #12 (line in Coconut source)

from prelude.base.classes import pure  # NOQA (re-exported)  #14 (line in Coconut source)
from prelude.base.classes import bind  # NOQA (re-exported)  #14 (line in Coconut source)
from prelude.base.classes import asTypeOf  # NOQA (re-exported)  #14 (line in Coconut source)
from prelude.base.classes import Polymorphic  # NOQA (re-exported)  #14 (line in Coconut source)
from prelude.base.classes import ByType  # NOQA (re-exported)  #14 (line in Coconut source)
from prelude.base.classes import lift  # NOQA (re-exported)  #14 (line in Coconut source)
from prelude.base.instances import defines  #15 (line in Coconut source)
from prelude.base.instances import method  #15 (line in Coconut source)
from prelude.base.instances import instance  #15 (line in Coconut source)
from prelude.base.instances import noInstance  #15 (line in Coconut source)
from prelude.base.types import Just  #16 (line in Coconut source)
from prelude.base.types import nothing  #16 (line in Coconut source)
from prelude.base.types import Left  #16 (line in Coconut source)
from prelude.Control.Monad.Logic import Logic  #17 (line in Coconut source)
from prelude.Control.Monad.Logic import hoistLogicT  #17 (line in Coconut source)
from prelude.Control.Monad.Trans.Except import ExceptT  #18 (line in Coconut source)
from prelude.Control.Monad.Trans.Except import runExceptT  #18 (line in Coconut source)
from prelude.Control.Monad.Trans.Except import mapExceptT  #18 (line in Coconut source)
from prelude.Control.Monad.Trans.Free import FreeT  #19 (line in Coconut source)
from prelude.Control.Monad.Trans.Free import hoistFreeT  #19 (line in Coconut source)
from prelude.Control.Monad.Trans.Identity import IdentityT  #20 (line in Coconut source)
from prelude.Control.Monad.Trans.Identity import runIdentityT  #20 (line in Coconut source)
from prelude.Control.Monad.Trans.Maybe import MaybeT  #21 (line in Coconut source)
from prelude.Control.Monad.Trans.Maybe import runMaybeT  #21 (line in Coconut source)
from prelude.Control.Monad.Trans.Maybe import mapMaybeT  #21 (line in Coconut source)
from prelude.Control.Monad.Trans.RWS import RWST  #22 (line in Coconut source)
from prelude.Control.Monad.Trans.RWS import mapRWST  #22 (line in Coconut source)
from prelude.Control.Monad.Trans.Reader import ReaderT  #23 (line in Coconut source)
from prelude.Control.Monad.Trans.Reader import runReaderT  #23 (line in Coconut source)
from prelude.Control.Monad.Trans.Reader import mapReaderT  #23 (line in Coconut source)
from prelude.Control.Monad.Trans.State import StateT  #24 (line in Coconut source)
from prelude.Control.Monad.Trans.State import mapStateT  #24 (line in Coconut source)
from prelude.Control.Monad.Trans.Writer import WriterT  #25 (line in Coconut source)
from prelude.Control.Monad.Trans.Writer import mapWriterT  #25 (line in Coconut source)


if TYPE_CHECKING:  #28 (line in Coconut source)
    @_coconut_tco  #28 (line in Coconut source)
    def hoist(nat: _coconut.typing.Callable[[T.Any], T.Any], t: T.Any) -> T.Any:  #28 (line in Coconut source)
        """
    hoist :: (MFunctor t, Monad m) => (forall a. m a -> n a) -> t m b -> t n b
    """  #28 (line in Coconut source)

        _coconut_case_t_0 = t  #33 (line in Coconut source)
        if (defines)(_coconut_case_t_0, "__hoist__"):  #33 (line in Coconut source)
            return method(_coconut_case_t_0, "__hoist__")(nat)  #33 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Polymorphic, _coconut.typing.cast(Polymorphic, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #34 (line in Coconut source)
        if _coconut.is_instance(t, _coconut_case_instance_0):  #34 (line in Coconut source)
            _coconut_case_t_1 = _coconut_sentinel  #34 (line in Coconut source)
            return ByType(  #34 (line in Coconut source)
                "hoist", lambda example: hoist(nat, (asTypeOf)(_coconut_case_t_1, example)))  #35 (line in Coconut source)
        _coconut_case_t_2 = _coconut_sentinel  #37 (line in Coconut source)
        return noInstance("MFunctor", _coconut_case_t_2)  #37 (line in Coconut source)


else:  #28 (line in Coconut source)
    @_coconut_tco  #28 (line in Coconut source)
    @_coconut_match_params('0 nat, t', {"nat": '_coconut.typing.Callable[[T.Any], T.Any]', "t": 'T.Any', "return": 'T.Any'})  #28 (line in Coconut source)
    def hoist(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #28 (line in Coconut source)
        """
    hoist :: (MFunctor t, Monad m) => (forall a. m a -> n a) -> t m b -> t n b
    """  #28 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #28 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #28 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #28 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #28 (line in Coconut source)
        if not _coconut_match_check_0:  #33 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #33 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("nat" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("t" in _coconut_match_kwargs)):  #33 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("nat")  #33 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("t")  #33 (line in Coconut source)
                _coconut_match_set_name_nat = _coconut_match_temp_0  #33 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_match_temp_1  #33 (line in Coconut source)
                if not _coconut_match_kwargs:  #33 (line in Coconut source)
                    _coconut_match_check_0 = True  #33 (line in Coconut source)
            if _coconut_match_check_0:  #33 (line in Coconut source)
                nat = _coconut_match_set_name_nat  #33 (line in Coconut source)
                t = _coconut_match_set_name_t  #33 (line in Coconut source)
                if (defines)(t, "__hoist__"):  #33 (line in Coconut source)

                    return _coconut_tail_call_of(method(t, "__hoist__"))(nat)  #33 (line in Coconut source)
                else:  #33 (line in Coconut source)
                    _coconut_match_check_0 = False  #33 (line in Coconut source)

        if not _coconut_match_check_0:  #34 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #34 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("nat" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("t" in _coconut_match_kwargs)):  #34 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("nat")  #34 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("t")  #34 (line in Coconut source)
                _coconut_match_set_name_nat = _coconut_match_temp_2  #34 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_3, Polymorphic):  #34 (line in Coconut source)
                    _coconut_match_set_name_t = _coconut_match_temp_3  #34 (line in Coconut source)
                    if not _coconut_match_kwargs:  #34 (line in Coconut source)
                        _coconut_match_check_0 = True  #34 (line in Coconut source)
            if _coconut_match_check_0:  #34 (line in Coconut source)
                nat = _coconut_match_set_name_nat  #34 (line in Coconut source)
                t = _coconut_match_set_name_t  #34 (line in Coconut source)

                return _coconut_tail_call_of(ByType)(  #34 (line in Coconut source)
                    "hoist", lambda example: hoist(nat, (asTypeOf)(t, example)))  #35 (line in Coconut source)

        if not _coconut_match_check_0:  #37 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #37 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("t" in _coconut_match_kwargs)):  #37 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("t")  #37 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_match_temp_4  #37 (line in Coconut source)
                if not _coconut_match_kwargs:  #37 (line in Coconut source)
                    _coconut_match_check_0 = True  #37 (line in Coconut source)
            if _coconut_match_check_0:  #37 (line in Coconut source)
                t = _coconut_match_set_name_t  #37 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("MFunctor", t)  #37 (line in Coconut source)



        if _coconut_match_check_0 is False:  #28 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def hoist', _coconut_match_args, _coconut_match_kwargs)  #28 (line in Coconut source)




@_coconut_tco  #40 (line in Coconut source)
def embed(func: _coconut.typing.Callable[[T.Any], T.Any], t: T.Any) -> T.Any:  #40 (line in Coconut source)
    """
    embed :: (MMonad t, Monad n) => (forall a. m a -> t n a) -> t m b -> t n b
    -- replaces each action of the inner monad with one of the same
    --  transformer, combining the two layers of it
    """  #45 (line in Coconut source)
    if (defines)(t, "__embed__"):  #46 (line in Coconut source)
        return _coconut_tail_call_of(method(t, "__embed__"))(func)  #46 (line in Coconut source)
    return _coconut_tail_call_of(noInstance)("MMonad", t)  #46 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(embed)  #40 (line in Coconut source)


@_coconut_tco  #49 (line in Coconut source)
def squash(t: T.Any) -> T.Any:  #49 (line in Coconut source)
    """
    squash :: (Monad m, MMonad t) => t (t m) a -> t m a
    """  #52 (line in Coconut source)
    return _coconut_tail_call_of(embed)(ident, t)  #53 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(squash)  #49 (line in Coconut source)


@_coconut_tco  #56 (line in Coconut source)
def generalize(m: T.Any) -> T.Any:  #56 (line in Coconut source)
    """
    generalize :: Monad m => Identity a -> m a
    """  #59 (line in Coconut source)
    return _coconut_tail_call_of(pure)(m.runIdentity)  #60 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(generalize)  #56 (line in Coconut source)


@instance(StateT)  #63 (line in Coconut source)
class _StateTMorph():  #64 (line in Coconut source)
    @_coconut_tco  #65 (line in Coconut source)
    def __hoist__(self, nat: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #65 (line in Coconut source)
        return _coconut_tail_call_of(mapStateT)(nat, self)  #65 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #65 (line in Coconut source)

@instance(RWST)  #68 (line in Coconut source)
class _RWSTMorph():  #69 (line in Coconut source)
    @_coconut_tco  #70 (line in Coconut source)
    def __hoist__(self, nat: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #70 (line in Coconut source)
        return _coconut_tail_call_of(mapRWST)(nat, self)  #70 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #70 (line in Coconut source)

@instance(FreeT)  #73 (line in Coconut source)
class _FreeTMorph():  #74 (line in Coconut source)
    @_coconut_tco  #75 (line in Coconut source)
    def __hoist__(self, nat: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #75 (line in Coconut source)
        return _coconut_tail_call_of(hoistFreeT)(nat, self)  #75 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #75 (line in Coconut source)

@instance(Logic)  #78 (line in Coconut source)
class _LogicTMorph():  #79 (line in Coconut source)
    @_coconut_tco  #80 (line in Coconut source)
    def __hoist__(self, nat: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #80 (line in Coconut source)
        return _coconut_tail_call_of(hoistLogicT)(  #80 (line in Coconut source)
            nat, T.cast(T.Any, self))  #81 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #80 (line in Coconut source)

@instance(WriterT)  #85 (line in Coconut source)
class _WriterTMorph():  #86 (line in Coconut source)
    @_coconut_tco  #87 (line in Coconut source)
    def __hoist__(self, nat: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #87 (line in Coconut source)
        return _coconut_tail_call_of(mapWriterT)(nat, self)  #87 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #87 (line in Coconut source)

@instance(IdentityT)  #90 (line in Coconut source)
class _IdentityTMorph():  #91 (line in Coconut source)
    @_coconut_tco  #92 (line in Coconut source)
    def __hoist__(self, nat: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #92 (line in Coconut source)
        return _coconut_tail_call_of(IdentityT)(  #92 (line in Coconut source)
            nat(runIdentityT(self)))  #93 (line in Coconut source)


    @_coconut_tco  #96 (line in Coconut source)
    def __embed__(self, func: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #96 (line in Coconut source)
        return _coconut_tail_call_of(func)(runIdentityT(self))  #96 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #96 (line in Coconut source)

@instance(ReaderT)  #99 (line in Coconut source)
class _ReaderTMorph():  #100 (line in Coconut source)
    @_coconut_tco  #101 (line in Coconut source)
    def __hoist__(self, nat: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #101 (line in Coconut source)
        return _coconut_tail_call_of(mapReaderT)(nat, self)  #101 (line in Coconut source)


    @_coconut_tco  #103 (line in Coconut source)
    def __embed__(self, func: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #103 (line in Coconut source)
        return _coconut_tail_call_of(ReaderT)(  #103 (line in Coconut source)
            lambda env: runReaderT(func(runReaderT(self, env)), env))  #104 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #103 (line in Coconut source)

@instance(MaybeT)  #108 (line in Coconut source)
class _MaybeTMorph():  #109 (line in Coconut source)
    @_coconut_tco  #110 (line in Coconut source)
    def __hoist__(self, nat: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #110 (line in Coconut source)
        return _coconut_tail_call_of(mapMaybeT)(nat, self)  #110 (line in Coconut source)


    @_coconut_tco  #112 (line in Coconut source)
    def __embed__(self, func: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #112 (line in Coconut source)
        return _coconut_tail_call_of(MaybeT)(  #113 (line in Coconut source)
            (bind)  #115 (line in Coconut source)
            (  #113 (line in Coconut source)
            runMaybeT(func(runMaybeT(self))),  #114 (line in Coconut source)
            (lambda m: pure(m.x if (isinstance)(m, Just) else nothing))))  #115 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #113 (line in Coconut source)

@instance(ExceptT)  #119 (line in Coconut source)
class _ExceptTMorph():  #120 (line in Coconut source)
    @_coconut_tco  #121 (line in Coconut source)
    def __hoist__(self, nat: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #121 (line in Coconut source)
        return _coconut_tail_call_of(mapExceptT)(nat, self)  #121 (line in Coconut source)


    @_coconut_tco  #123 (line in Coconut source)
    def __embed__(self, func: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #123 (line in Coconut source)
        return _coconut_tail_call_of(ExceptT)(  #124 (line in Coconut source)
            (bind)  #126 (line in Coconut source)
            (  #124 (line in Coconut source)
            runExceptT(func(runExceptT(self))),  #125 (line in Coconut source)
            (lambda r: pure(r if (isinstance)(r, Left) else r.x))))  #126 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #124 (line in Coconut source)

__all__ = [  #130 (line in Coconut source)
    "hoist",  #131 (line in Coconut source)
    "embed",  #132 (line in Coconut source)
    "squash",  #133 (line in Coconut source)
    "generalize",  #134 (line in Coconut source)
    "lift"]  #135 (line in Coconut source)
