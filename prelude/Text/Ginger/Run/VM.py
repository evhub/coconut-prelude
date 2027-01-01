#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xb15ebbe1

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../../prelude-source/Text/Ginger/Run/VM.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Text.Ginger.Run.VM: what a running template does to its state.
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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #5 (line in Coconut source)

from prelude.base.types import Unit  #7 (line in Coconut source)
from prelude.Text.Ginger.GVal import GVal  #8 (line in Coconut source)
from prelude.Text.Ginger.Run.Type import _captured  # NOQA (private)  # NOQA (private)  # NOQA (private)  # NOQA (private)  # NOQA (private)  # NOQA (private)  #9 (line in Coconut source)
from prelude.Text.Ginger.Run.Type import _Choosing  # NOQA (private)  # NOQA (private)  # NOQA (private)  # NOQA (private)  # NOQA (private)  # NOQA (private)  #9 (line in Coconut source)
from prelude.Text.Ginger.Run.Type import _gets  # NOQA (private)  # NOQA (private)  # NOQA (private)  # NOQA (private)  # NOQA (private)  # NOQA (private)  #9 (line in Coconut source)
from prelude.Text.Ginger.Run.Type import _modify  # NOQA (private)  # NOQA (private)  # NOQA (private)  # NOQA (private)  # NOQA (private)  # NOQA (private)  #9 (line in Coconut source)
from prelude.Text.Ginger.Run.Type import _Pure  # NOQA (private)  # NOQA (private)  # NOQA (private)  # NOQA (private)  # NOQA (private)  # NOQA (private)  #9 (line in Coconut source)
from prelude.Text.Ginger.Run.Type import _Within  # NOQA (private)  # NOQA (private)  # NOQA (private)  # NOQA (private)  # NOQA (private)  # NOQA (private)  #9 (line in Coconut source)
from prelude.Text.Ginger.Run.Type import Run  # NOQA (private)  # NOQA (private)  # NOQA (private)  # NOQA (private)  # NOQA (private)  # NOQA (private)  #9 (line in Coconut source)
from prelude.Text.Ginger.Run.Type import RunState  # NOQA (private)  # NOQA (private)  # NOQA (private)  # NOQA (private)  # NOQA (private)  # NOQA (private)  #9 (line in Coconut source)


def _as_before(outside: RunState, _: RunState) -> RunState:  #21 (line in Coconut source)
    return outside  #21 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_as_before)  #21 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #24 (line in Coconut source)

@_coconut_tco  #28 (line in Coconut source)
def withLocalState(action: Run[_coconut_typevar_A_0]) -> Run[_coconut_typevar_A_0]:  #24 (line in Coconut source)
    """
    withLocalState :: (Monad m, MonadState s m) => m a -> m a
    -- an action after which everything is as it was before
    """  #28 (line in Coconut source)
    return _coconut_tail_call_of(_Within)(ident, action, _as_before)  #29 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withLocalState)  #24 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #32 (line in Coconut source)

@_coconut_tco  #36 (line in Coconut source)
def withLocalScope(action: Run[_coconut_typevar_A_1]) -> Run[_coconut_typevar_A_1]:  #32 (line in Coconut source)
    """
    withLocalScope :: Monad m => Run p m h a -> Run p m h a
    -- an action whose variables are its own
    """  #36 (line in Coconut source)
    return _coconut_tail_call_of(_Within)(  #37 (line in Coconut source)
        ident, action, lambda outside, inside: inside._replace(rsScope=outside.rsScope))  #38 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withLocalScope)  #32 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #42 (line in Coconut source)

@_coconut_tco  #46 (line in Coconut source)
def withEncoder(encoder: _coconut.typing.Callable[[GVal], T.Any], action: Run[_coconut_typevar_A_2]) -> Run[_coconut_typevar_A_2]:  #42 (line in Coconut source)
    """
    withEncoder :: (ContextEncodable h, Monad m) => (GVal (Run p m h) -> h) -> Run p m h a -> Run p m h a
    -- an action where values become output in another way
    """  #46 (line in Coconut source)
    return _coconut_tail_call_of(_Within)(  #47 (line in Coconut source)
        lambda st: st._replace(rsContext=st.rsContext._replace(contextEncode=encoder)),  #48 (line in Coconut source)
        action,  #49 (line in Coconut source)
        lambda outside, inside: inside._replace(rsContext=outside.rsContext))  #50 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withEncoder)  #42 (line in Coconut source)


@_coconut_tco  #54 (line in Coconut source)
def setVar(name: str, x: GVal) -> Run[Unit]:  #54 (line in Coconut source)
    """
    setVar :: Monad m => VarName -> GVal (Run p m h) -> Run p m h ()
    """  #57 (line in Coconut source)
    return _coconut_tail_call_of(_modify)(lambda st: st._replace(rsScope=st.rsScope | {name: x}))  #58 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setVar)  #54 (line in Coconut source)


@_coconut_tco  #61 (line in Coconut source)
def setVars(values: T.Mapping[str, GVal]) -> Run[Unit]:  #61 (line in Coconut source)
    """Set several variables at once."""  #62 (line in Coconut source)
    return _coconut_tail_call_of(_modify)(lambda st: st._replace(rsScope=st.rsScope | values))  #63 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setVars)  #61 (line in Coconut source)


@_coconut_tco  #66 (line in Coconut source)
def getVar(name: str) -> Run[GVal]:  #66 (line in Coconut source)
    """
    getVar :: Monad m => VarName -> Run p m h (GVal (Run p m h))
    -- a variable of the template, or else one of the context
    """  #70 (line in Coconut source)
    return _coconut_tail_call_of(_Choosing)(lambda st: (  #71 (line in Coconut source)
        _Pure(st.rsScope[name]) if name in st.rsScope  #72 (line in Coconut source)
        else st.rsContext.contextLookup(name)))  #73 (line in Coconut source)


#: clearCapture :: (Monoid h, Monad m) => Run p m h ()
if not TYPE_CHECKING: _coconut_lazy_annotate_def(getVar)  #66 (line in Coconut source)


clearCapture: Run[Unit] = _modify(((lambda _coconut_obj: _coconut_obj._replace(rsCapture=None)) if TYPE_CHECKING else _coconut.operator.methodcaller("_replace", rsCapture=None)))  #78 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #78 (line in Coconut source)


@_coconut_tco  #81 (line in Coconut source)
def appendCapture(x: T.Any) -> Run[Unit]:  #81 (line in Coconut source)
    """
    appendCapture :: (Monoid h, Monad m) => h -> Run p m h ()
    """  #84 (line in Coconut source)
    return _coconut_tail_call_of(_modify)(lambda st: st._replace(rsCapture=(x, st.rsCapture)))  #85 (line in Coconut source)


#: fetchCapture :: Monad m => Run p m h h
if not TYPE_CHECKING: _coconut_lazy_annotate_def(appendCapture)  #81 (line in Coconut source)


fetchCapture: Run[T.Any] = _gets(_coconut_base_compose(((lambda _coconut_obj: _coconut_obj.rsCapture) if TYPE_CHECKING else _coconut.operator.attrgetter("rsCapture")), (_captured, 0, False)))  #89 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #89 (line in Coconut source)


@_coconut_tco  #92 (line in Coconut source)
def capturing(action: Run[T.Any]) -> Run[T.Any]:  #92 (line in Coconut source)
    """What an action writes, rather than writing it."""  #93 (line in Coconut source)
    return _coconut_tail_call_of(_Within)(  #94 (line in Coconut source)
        lambda st: st._replace(  #95 (line in Coconut source)
            rsCapture=None,  #96 (line in Coconut source)
            rsContext=st.rsContext._replace(contextWrite=appendCapture)),  #97 (line in Coconut source)
        action.__bind__(lambda _: fetchCapture),  #99 (line in Coconut source)
        _as_before)  #100 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(capturing)  #92 (line in Coconut source)


__all__ = [  #104 (line in Coconut source)
    "appendCapture",  #105 (line in Coconut source)
    "capturing",  #106 (line in Coconut source)
    "clearCapture",  #107 (line in Coconut source)
    "fetchCapture",  #108 (line in Coconut source)
    "getVar",  #109 (line in Coconut source)
    "setVar",  #110 (line in Coconut source)
    "setVars",  #111 (line in Coconut source)
    "withEncoder",  #112 (line in Coconut source)
    "withLocalScope",  #113 (line in Coconut source)
    "withLocalState"]  #114 (line in Coconut source)
