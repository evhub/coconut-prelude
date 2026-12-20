#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xe0607ef7

# Compiled with Coconut version 3.3.1-post_dev19
# This file was compiled from ../../../../prelude-source/Control/Monad/Writer/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Monad.Writer: the Writer monad, which accumulates a Monoid output.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.3.1-post_dev19', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #5 (line in Coconut source)

from prelude.base.classes import mappend  #7 (line in Coconut source)
from prelude.base.classes import mempty  #7 (line in Coconut source)
from prelude.Control.Monad.Trans.Writer import WriterT  # NOQA (re-exported, as mtl does)  #8 (line in Coconut source)
from prelude.Control.Monad.Trans.Writer import runWriterT  # NOQA (re-exported, as mtl does)  #8 (line in Coconut source)
from prelude.Control.Monad.Trans.Writer import execWriterT  # NOQA (re-exported, as mtl does)  #8 (line in Coconut source)
from prelude.Control.Monad.Trans.Writer import mapWriterT  # NOQA (re-exported, as mtl does)  #8 (line in Coconut source)


class Writer(_coconut.typing.NamedTuple("Writer", [("runWriter", '(_coconut.typing.Tuple[T.Any, T.Any])')])):  #11 (line in Coconut source)
    """
    newtype Writer w a = Writer {runWriter :: (a, w)}
    -- a result paired with an accumulated Monoid output
    """  #15 (line in Coconut source)
    __slots__ = ()  #11 (line in Coconut source)
    _coconut_is_data = True  #11 (line in Coconut source)
    __match_args__ = ('runWriter',)  #11 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #11 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #11 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #11 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #11 (line in Coconut source)
    def __eq__(self, other):  #11 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #11 (line in Coconut source)
    def __hash__(self):  #11 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #11 (line in Coconut source)
    if not TYPE_CHECKING:  #11 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #11 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #11 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #11 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #11 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (runWriter,) = _coconut.data_field_getters(1)  #11 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #11 (line in Coconut source)
    __record_syntax__ = True  #16 (line in Coconut source)

    @staticmethod  #18 (line in Coconut source)
    @_coconut_tco  #19 (line in Coconut source)
    def __pure__(x: T.Any) -> Writer:  #19 (line in Coconut source)
        return _coconut_tail_call_of(Writer)((x, mempty))  #19 (line in Coconut source)


    def __fmap__(self, func: T.Any) -> Writer:  #21 (line in Coconut source)
        _coconut_where_a_0, _coconut_where_w_0 = self.runWriter  #22 (line in Coconut source)

        return Writer((func(_coconut_where_a_0), _coconut_where_w_0))  #21 (line in Coconut source)


    def __bind__(self, func: T.Any) -> Writer:  #24 (line in Coconut source)
        _coconut_where_a_1, _coconut_where_w1_0 = self.runWriter  #25 (line in Coconut source)
        _coconut_where_b_0, _coconut_where_w2_0 = asWriter(func(_coconut_where_a_1)).runWriter  #26 (line in Coconut source)

        return Writer((_coconut_where_b_0, mappend(_coconut_where_w1_0, _coconut_where_w2_0)))  #24 (line in Coconut source)


    @staticmethod  #28 (line in Coconut source)
    @_coconut_tco  #29 (line in Coconut source)
    def __writer__(aw: (_coconut.typing.Tuple[T.Any, T.Any])) -> Writer:  #29 (line in Coconut source)
        return _coconut_tail_call_of(Writer)(aw)  #29 (line in Coconut source)


    @_coconut_tco  #31 (line in Coconut source)
    def __listen__(self) -> Writer:  #31 (line in Coconut source)
        return _coconut_tail_call_of(listen)(self)  #31 (line in Coconut source)


    @_coconut_tco  #33 (line in Coconut source)
    def __pass__(self) -> Writer:  #33 (line in Coconut source)
        return _coconut_tail_call_of(pass_)(self)  #33 (line in Coconut source)



@_coconut_tco  #36 (line in Coconut source)
def asWriter(m: T.Any) -> Writer:  #36 (line in Coconut source)
    """
    asWriter :: Writer w a -> Writer w a
    -- resolves placeholders like pure(x) to Writer
    """  #40 (line in Coconut source)
    from prelude.base.classes import asTypeOf  #41 (line in Coconut source)
    return _coconut_tail_call_of((asTypeOf))(m, Writer((None, mempty)))  #42 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asWriter)  #36 (line in Coconut source)


def runWriter(m: Writer) -> (_coconut.typing.Tuple[T.Any, T.Any]):  #45 (line in Coconut source)
    """
    runWriter :: Writer w a -> (a, w)
    """  #48 (line in Coconut source)
    return asWriter(m).runWriter  #49 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runWriter)  #45 (line in Coconut source)


def execWriter(m: Writer) -> T.Any:  #52 (line in Coconut source)
    """
    execWriter :: Writer w a -> w
    """  #55 (line in Coconut source)
    return runWriter(m)[1]  #56 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(execWriter)  #52 (line in Coconut source)


@_coconut_tco  #59 (line in Coconut source)
def writer(aw: (_coconut.typing.Tuple[T.Any, T.Any])) -> Writer:  #59 (line in Coconut source)
    """
    writer :: (a, w) -> Writer w a
    """  #62 (line in Coconut source)
    return _coconut_tail_call_of(Writer)(aw)  #63 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(writer)  #59 (line in Coconut source)


@_coconut_tco  #66 (line in Coconut source)
def tell(w: T.Any) -> Writer:  #66 (line in Coconut source)
    """
    tell :: w -> Writer w ()
    """  #69 (line in Coconut source)
    return _coconut_tail_call_of(Writer)(((), w))  #70 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tell)  #66 (line in Coconut source)


def listen(m: Writer) -> Writer:  #73 (line in Coconut source)
    """
    listen :: Writer w a -> Writer w (a, w)
    """  #76 (line in Coconut source)
    _coconut_where_a_2, _coconut_where_w_1 = runWriter(m)  #78 (line in Coconut source)


    return Writer(((_coconut_where_a_2, _coconut_where_w_1), _coconut_where_w_1))  #77 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(listen)  #73 (line in Coconut source)


def listens(func: _coconut.typing.Callable[[T.Any], T.Any], m: Writer) -> Writer:  #81 (line in Coconut source)
    """
    listens :: (w -> b) -> Writer w a -> Writer w (a, b)
    """  #84 (line in Coconut source)
    _coconut_where_a_3, _coconut_where_w_2 = runWriter(m)  #86 (line in Coconut source)


    return Writer(((_coconut_where_a_3, func(_coconut_where_w_2)), _coconut_where_w_2))  #85 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(listens)  #81 (line in Coconut source)


def pass_(m: Writer) -> Writer:  #89 (line in Coconut source)
    """
    pass :: Writer w (a, w -> w) -> Writer w a
    """  #92 (line in Coconut source)
    (_coconut_where_a_4, _coconut_where_f_0), _coconut_where_w_3 = runWriter(m)  #94 (line in Coconut source)


    return Writer((_coconut_where_a_4, _coconut_where_f_0(_coconut_where_w_3)))  #93 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pass_)  #89 (line in Coconut source)


@_coconut_tco  #93 (line in Coconut source)
def mapWriter(func: _coconut.typing.Callable[[(_coconut.typing.Tuple[T.Any, T.Any])], (_coconut.typing.Tuple[T.Any, T.Any])], m: Writer) -> Writer:  #97 (line in Coconut source)
    """
    mapWriter :: ((a, w) -> (b, w')) -> Writer w a -> Writer w' b
    """  #100 (line in Coconut source)
    return _coconut_tail_call_of(Writer)(func(runWriter(m)))  #101 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapWriter)  #97 (line in Coconut source)


def censor(func: _coconut.typing.Callable[[T.Any], T.Any], m: Writer) -> Writer:  #104 (line in Coconut source)
    """
    censor :: (w -> w) -> Writer w a -> Writer w a
    """  #107 (line in Coconut source)
    _coconut_where_a_5, _coconut_where_w_4 = runWriter(m)  #109 (line in Coconut source)


    return Writer((_coconut_where_a_5, func(_coconut_where_w_4)))  #108 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(censor)  #104 (line in Coconut source)


__all__ = ["Writer", "asWriter", "runWriter", "execWriter", "writer", "tell", "listen", "listens", "pass_", "censor", "mapWriter", "WriterT", "runWriterT", "execWriterT", "mapWriterT"]  #112 (line in Coconut source)
