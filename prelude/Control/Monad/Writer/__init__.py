#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x3757d7f6

# Compiled with Coconut version 3.4.0-post_dev14
# This file was compiled from ../../../../prelude-source/Control/Monad/Writer/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Monad.Writer: the Writer monad, which accumulates a Monoid output.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev14', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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

from prelude.base.classes import Generalizable  #7 (line in Coconut source)
from prelude.base.classes import Monadic  #7 (line in Coconut source)
from prelude.base.classes import Polymorphic  #7 (line in Coconut source)
from prelude.base.classes import Pure  #7 (line in Coconut source)
from prelude.base.classes import bind  #7 (line in Coconut source)
from prelude.base.classes import mappend  #7 (line in Coconut source)
from prelude.base.classes import mempty  #7 (line in Coconut source)
from prelude.base.instances import defines  #8 (line in Coconut source)
from prelude.base.types import Unit  #9 (line in Coconut source)
from prelude.Control.Monad.Trans.Writer import WriterT  # NOQA (re-exported, as mtl does)  #10 (line in Coconut source)
from prelude.Control.Monad.Trans.Writer import runWriterT  # NOQA (re-exported, as mtl does)  #10 (line in Coconut source)
from prelude.Control.Monad.Trans.Writer import execWriterT  # NOQA (re-exported, as mtl does)  #10 (line in Coconut source)
from prelude.Control.Monad.Trans.Writer import mapWriterT  # NOQA (re-exported, as mtl does)  #10 (line in Coconut source)
from prelude.Control.Monad.Trans.Writer import writerT  # NOQA (re-exported, as mtl does)  #10 (line in Coconut source)


_coconut_typevar_W_0 = _coconut.typing.TypeVar("_coconut_typevar_W_0", infer_variance=True)  #13 (line in Coconut source)
_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #13 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #23 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #26 (line in Coconut source)
if TYPE_CHECKING:  #13 (line in Coconut source)
    class _coconut_data_fields_Writer(_coconut.typing.Tuple['(_coconut.typing.Tuple[_coconut_typevar_A_0, _coconut_typevar_W_0])'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_W_0, _coconut_typevar_A_0]):  #13 (line in Coconut source)
        __match_args__ = ('runWriter',)  #13 (line in Coconut source)
        def __new__(cls, runWriter: '(_coconut.typing.Tuple[_coconut_typevar_A_0, _coconut_typevar_W_0])'):  #13 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #13 (line in Coconut source)
        @_coconut.property  #13 (line in Coconut source)
        def runWriter(self) -> '(_coconut.typing.Tuple[_coconut_typevar_A_0, _coconut_typevar_W_0])':  #13 (line in Coconut source)
            raise _coconut.NotImplementedError()  #13 (line in Coconut source)
else:  #13 (line in Coconut source)
    class _coconut_data_fields_Writer(_coconut.typing.NamedTuple("Writer", [("runWriter", '(_coconut.typing.Tuple[_coconut_typevar_A_0, _coconut_typevar_W_0])')]), _coconut.typing.Generic[_coconut_typevar_W_0, _coconut_typevar_A_0]):  #13 (line in Coconut source)
        __slots__ = ()  #13 (line in Coconut source)
class Writer(_coconut_data_fields_Writer[_coconut_typevar_W_0, _coconut_typevar_A_0], Monadic[_coconut_typevar_A_0], Generalizable, _coconut.typing.Generic[_coconut_typevar_W_0, _coconut_typevar_A_0]):  #13 (line in Coconut source)
    """
    newtype Writer w a = Writer {runWriter :: (a, w)}
    -- a result paired with an accumulated Monoid output
    """  #17 (line in Coconut source)
    __slots__ = ()  #13 (line in Coconut source)
    _coconut_is_data = True  #13 (line in Coconut source)
    __match_args__ = ('runWriter',)  #13 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #13 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #13 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #13 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #13 (line in Coconut source)
    def __eq__(self, other):  #13 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #13 (line in Coconut source)
    def __hash__(self):  #13 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #13 (line in Coconut source)
    if not TYPE_CHECKING:  #13 (line in Coconut source)
        runWriter: (_coconut.typing.Tuple[_coconut_typevar_A_0, _coconut_typevar_W_0])  #13 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #13 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #13 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #13 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #13 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #13 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (runWriter,) = _coconut.data_field_getters(1)  #13 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #13 (line in Coconut source)
    __record_syntax__ = True  #18 (line in Coconut source)

    @staticmethod  #20 (line in Coconut source)
    def __pure__(x: T.Any) -> Writer[T.Any, T.Any]:  #21 (line in Coconut source)
        return Writer((x, mempty))  #21 (line in Coconut source)


    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_0]) -> Writer[_coconut_typevar_W_0, _coconut_typevar_B_0]:  #23 (line in Coconut source)
        _coconut_where_a_0, _coconut_where_w_0 = self.runWriter  #24 (line in Coconut source)

        return Writer((func(_coconut_where_a_0), _coconut_where_w_0))  #23 (line in Coconut source)


    @_coconut_tco  #26 (line in Coconut source)
    def __bind__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], Writer[_coconut_typevar_W_0, _coconut_typevar_B_1]]) -> Writer[_coconut_typevar_W_0, _coconut_typevar_B_1]:  #26 (line in Coconut source)
        a, w1 = self.runWriter  #27 (line in Coconut source)
        next_m: T.Any = func(a)  #28 (line in Coconut source)
        if (isinstance)(next_m, Polymorphic) and not (isinstance)(next_m, Pure) or (defines)(next_m, "__lift__"):  #29 (line in Coconut source)
# a do block whose first action is of Writer, but which is in a transformer
            return _coconut_tail_call_of((bind))(self.generalize(), (lambda _: next_m))  #31 (line in Coconut source)
        b, w2 = asWriter(next_m).runWriter  #32 (line in Coconut source)
        return Writer((b, mappend(w1, w2)))  #33 (line in Coconut source)


    @staticmethod  #35 (line in Coconut source)
    def __writer__(aw: (_coconut.typing.Tuple[T.Any, T.Any])) -> Writer:  #36 (line in Coconut source)
        return Writer(aw)  #36 (line in Coconut source)


    @_coconut_tco  #38 (line in Coconut source)
    def generalize(self) -> T.Any:  #38 (line in Coconut source)
        from prelude.Control.Monad.Writer.Class import writer as any_writer  #39 (line in Coconut source)
        return _coconut_tail_call_of(any_writer)(runWriter(self))  #40 (line in Coconut source)


    @_coconut_tco  #42 (line in Coconut source)
    def __listen__(self) -> Writer:  #42 (line in Coconut source)
        return _coconut_tail_call_of(listen)(self)  #42 (line in Coconut source)


    @_coconut_tco  #44 (line in Coconut source)
    def __pass__(self) -> Writer:  #44 (line in Coconut source)
        return _coconut_tail_call_of(pass_)(T.cast(T.Any, self))  #44 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('runWriter',))  #44 (line in Coconut source)

@_coconut_tco  #47 (line in Coconut source)
def asWriter(m: T.Any) -> Writer:  #47 (line in Coconut source)
    """
    asWriter :: Writer w a -> Writer w a
    -- resolves placeholders like pure(x) to Writer
    """  #51 (line in Coconut source)
    from prelude.base.classes import asTypeOf  #52 (line in Coconut source)
    return _coconut_tail_call_of((asTypeOf))(m, Writer((None, mempty)))  #53 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asWriter)  #47 (line in Coconut source)


_coconut_typevar_W_1 = _coconut.typing.TypeVar("_coconut_typevar_W_1", infer_variance=True)  #56 (line in Coconut source)
_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #56 (line in Coconut source)

def runWriter(m: Writer[_coconut_typevar_W_1, _coconut_typevar_A_1]) -> (_coconut.typing.Tuple[_coconut_typevar_A_1, _coconut_typevar_W_1]):  #56 (line in Coconut source)
    """
    runWriter :: Writer w a -> (a, w)
    """  #59 (line in Coconut source)
    return asWriter(m).runWriter  #60 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runWriter)  #56 (line in Coconut source)


_coconut_typevar_W_2 = _coconut.typing.TypeVar("_coconut_typevar_W_2", infer_variance=True)  #63 (line in Coconut source)

def execWriter(m: Writer[_coconut_typevar_W_2, T.Any]) -> _coconut_typevar_W_2:  #63 (line in Coconut source)
    """
    execWriter :: Writer w a -> w
    """  #66 (line in Coconut source)
    return runWriter(m)[1]  #67 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(execWriter)  #63 (line in Coconut source)


_coconut_typevar_W_3 = _coconut.typing.TypeVar("_coconut_typevar_W_3", infer_variance=True)  #70 (line in Coconut source)
_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #70 (line in Coconut source)

def writer(aw: (_coconut.typing.Tuple[_coconut_typevar_A_2, _coconut_typevar_W_3])) -> Writer[_coconut_typevar_W_3, _coconut_typevar_A_2]:  #70 (line in Coconut source)
    """
    writer :: (a, w) -> Writer w a
    """  #73 (line in Coconut source)
    return Writer(aw)  #74 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(writer)  #70 (line in Coconut source)


_coconut_typevar_W_4 = _coconut.typing.TypeVar("_coconut_typevar_W_4", infer_variance=True)  #77 (line in Coconut source)

def tell(w: _coconut_typevar_W_4) -> Writer[_coconut_typevar_W_4, Unit]:  #77 (line in Coconut source)
    """
    tell :: w -> Writer w ()
    """  #80 (line in Coconut source)
    return Writer(((), w))  #81 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tell)  #77 (line in Coconut source)


_coconut_typevar_W_5 = _coconut.typing.TypeVar("_coconut_typevar_W_5", infer_variance=True)  #84 (line in Coconut source)
_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #84 (line in Coconut source)

def listen(m: Writer[_coconut_typevar_W_5, _coconut_typevar_A_3]) -> Writer[_coconut_typevar_W_5, (_coconut.typing.Tuple[_coconut_typevar_A_3, _coconut_typevar_W_5])]:  #84 (line in Coconut source)
    """
    listen :: Writer w a -> Writer w (a, w)
    """  #87 (line in Coconut source)
    _coconut_where_a_1, _coconut_where_w_1 = runWriter(m)  #89 (line in Coconut source)


    return Writer(((_coconut_where_a_1, _coconut_where_w_1), _coconut_where_w_1))  #88 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(listen)  #84 (line in Coconut source)


_coconut_typevar_W_6 = _coconut.typing.TypeVar("_coconut_typevar_W_6", infer_variance=True)  #88 (line in Coconut source)
_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #88 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #88 (line in Coconut source)

def listens(func: _coconut.typing.Callable[[_coconut_typevar_W_6], _coconut_typevar_B_2], m: Writer[_coconut_typevar_W_6, _coconut_typevar_A_4]) -> Writer[_coconut_typevar_W_6, (_coconut.typing.Tuple[_coconut_typevar_A_4, _coconut_typevar_B_2])]:  #92 (line in Coconut source)
    """
    listens :: (w -> b) -> Writer w a -> Writer w (a, b)
    """  #95 (line in Coconut source)
    _coconut_where_a_2, _coconut_where_w_2 = runWriter(m)  #97 (line in Coconut source)


    return Writer(((_coconut_where_a_2, func(_coconut_where_w_2)), _coconut_where_w_2))  #96 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(listens)  #92 (line in Coconut source)


_coconut_typevar_W_7 = _coconut.typing.TypeVar("_coconut_typevar_W_7", infer_variance=True)  #96 (line in Coconut source)
_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #96 (line in Coconut source)

def pass_(m: Writer[_coconut_typevar_W_7, (_coconut.typing.Tuple[_coconut_typevar_A_5, _coconut.typing.Callable[[_coconut_typevar_W_7], _coconut_typevar_W_7]])]) -> Writer[_coconut_typevar_W_7, _coconut_typevar_A_5]:  #100 (line in Coconut source)
    """
    pass :: Writer w (a, w -> w) -> Writer w a
    """  #103 (line in Coconut source)
    (_coconut_where_a_3, _coconut_where_f_0), _coconut_where_w_3 = runWriter(m)  #105 (line in Coconut source)


    return Writer((_coconut_where_a_3, _coconut_where_f_0(_coconut_where_w_3)))  #104 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pass_)  #100 (line in Coconut source)


_coconut_typevar_W_8 = _coconut.typing.TypeVar("_coconut_typevar_W_8", infer_variance=True)  #104 (line in Coconut source)
_coconut_typevar_V_0 = _coconut.typing.TypeVar("_coconut_typevar_V_0", infer_variance=True)  #104 (line in Coconut source)
_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #104 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #104 (line in Coconut source)

def mapWriter(func: _coconut.typing.Callable[[(_coconut.typing.Tuple[_coconut_typevar_A_6, _coconut_typevar_W_8])], (_coconut.typing.Tuple[_coconut_typevar_B_3, _coconut_typevar_V_0])], m: Writer[_coconut_typevar_W_8, _coconut_typevar_A_6]) -> Writer[_coconut_typevar_V_0, _coconut_typevar_B_3]:  #108 (line in Coconut source)
    """
    mapWriter :: ((a, w) -> (b, w')) -> Writer w a -> Writer w' b
    """  #111 (line in Coconut source)
    return Writer(func(runWriter(m)))  #112 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapWriter)  #108 (line in Coconut source)


_coconut_typevar_W_9 = _coconut.typing.TypeVar("_coconut_typevar_W_9", infer_variance=True)  #115 (line in Coconut source)
_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #115 (line in Coconut source)

def censor(func: _coconut.typing.Callable[[_coconut_typevar_W_9], _coconut_typevar_W_9], m: Writer[_coconut_typevar_W_9, _coconut_typevar_A_7]) -> Writer[_coconut_typevar_W_9, _coconut_typevar_A_7]:  #115 (line in Coconut source)
    """
    censor :: (w -> w) -> Writer w a -> Writer w a
    """  #118 (line in Coconut source)
    _coconut_where_a_4, _coconut_where_w_4 = runWriter(m)  #120 (line in Coconut source)


    return Writer((_coconut_where_a_4, func(_coconut_where_w_4)))  #119 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(censor)  #115 (line in Coconut source)


__all__ = ["Writer", "asWriter", "runWriter", "execWriter", "writer", "tell", "listen", "listens", "pass_", "censor", "mapWriter", "WriterT", "runWriterT", "execWriterT", "mapWriterT", "writerT"]  #123 (line in Coconut source)
