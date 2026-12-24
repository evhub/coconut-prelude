#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x96a40de1

# Compiled with Coconut version 3.4.0-post_dev39
# This file was compiled from ../../../../prelude-source/Control/Monad/Writer/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Monad.Writer: the Writer monad, which accumulates a Monoid output.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev39', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #5 (line in Coconut source)

import prelude.Control.Monad.Writer.Class as _class  #7 (line in Coconut source)
from prelude.base.classes import Generalizable  #8 (line in Coconut source)
from prelude.base.classes import asActionOf  #8 (line in Coconut source)
from prelude.base.classes import Monadic  #8 (line in Coconut source)
from prelude.base.classes import Polymorphic  #8 (line in Coconut source)
from prelude.base.classes import Pure  #8 (line in Coconut source)
from prelude.base.classes import bind  #8 (line in Coconut source)
from prelude.base.classes import mappend  #8 (line in Coconut source)
from prelude.base.classes import mempty  #8 (line in Coconut source)
from prelude.base.instances import defines  #18 (line in Coconut source)
from prelude.base.types import Unit  #19 (line in Coconut source)
from prelude.Control.Monad.Trans.Writer import WriterT  # NOQA (re-exported, as mtl does)  #20 (line in Coconut source)
from prelude.Control.Monad.Trans.Writer import runWriterT  # NOQA (re-exported, as mtl does)  #20 (line in Coconut source)
from prelude.Control.Monad.Trans.Writer import execWriterT  # NOQA (re-exported, as mtl does)  #20 (line in Coconut source)
from prelude.Control.Monad.Trans.Writer import mapWriterT  # NOQA (re-exported, as mtl does)  #20 (line in Coconut source)
from prelude.Control.Monad.Trans.Writer import writerT  # NOQA (re-exported, as mtl does)  #20 (line in Coconut source)


_coconut_typevar_W_0 = _coconut.typing.TypeVar("_coconut_typevar_W_0", infer_variance=True)  #23 (line in Coconut source)
_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #23 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #33 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #36 (line in Coconut source)
if TYPE_CHECKING:  #23 (line in Coconut source)
    class _coconut_data_fields_Writer(_coconut.typing.Tuple['(_coconut.typing.Tuple[_coconut_typevar_A_0, _coconut_typevar_W_0])'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_W_0, _coconut_typevar_A_0]):  #23 (line in Coconut source)
        __match_args__ = ('runWriter',)  #23 (line in Coconut source)
        def __new__(cls, runWriter: '(_coconut.typing.Tuple[_coconut_typevar_A_0, _coconut_typevar_W_0])'):  #23 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #23 (line in Coconut source)
        @_coconut.property  #23 (line in Coconut source)
        def runWriter(self) -> '(_coconut.typing.Tuple[_coconut_typevar_A_0, _coconut_typevar_W_0])':  #23 (line in Coconut source)
            raise _coconut.NotImplementedError()  #23 (line in Coconut source)
else:  #23 (line in Coconut source)
    class _coconut_data_fields_Writer(_coconut.typing.NamedTuple("Writer", [("runWriter", '(_coconut.typing.Tuple[_coconut_typevar_A_0, _coconut_typevar_W_0])')]), _coconut.typing.Generic[_coconut_typevar_W_0, _coconut_typevar_A_0]):  #23 (line in Coconut source)
        __slots__ = ()  #23 (line in Coconut source)
class Writer(_coconut_data_fields_Writer[_coconut_typevar_W_0, _coconut_typevar_A_0], Monadic[_coconut_typevar_A_0], Generalizable, _coconut.typing.Generic[_coconut_typevar_W_0, _coconut_typevar_A_0]):  #23 (line in Coconut source)
    """
    newtype Writer w a = Writer {runWriter :: (a, w)}
    -- a result paired with an accumulated Monoid output
    """  #27 (line in Coconut source)
    __slots__ = ()  #23 (line in Coconut source)
    _coconut_is_data = True  #23 (line in Coconut source)
    __match_args__ = ('runWriter',)  #23 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #23 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #23 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #23 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #23 (line in Coconut source)
    def __eq__(self, other):  #23 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #23 (line in Coconut source)
    def __hash__(self):  #23 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #23 (line in Coconut source)
    if not TYPE_CHECKING:  #23 (line in Coconut source)
        runWriter: (_coconut.typing.Tuple[_coconut_typevar_A_0, _coconut_typevar_W_0])  #23 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #23 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #23 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #23 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #23 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #23 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (runWriter,) = _coconut.data_field_getters(1)  #23 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #23 (line in Coconut source)
    __record_syntax__ = True  #28 (line in Coconut source)

    @staticmethod  #30 (line in Coconut source)
    def __pure__(x: T.Any) -> Writer[T.Any, T.Any]:  #31 (line in Coconut source)
        return Writer((x, mempty))  #31 (line in Coconut source)


    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_0]) -> Writer[_coconut_typevar_W_0, _coconut_typevar_B_0]:  #33 (line in Coconut source)
        _coconut_where_a_0, _coconut_where_w_0 = self.runWriter  #34 (line in Coconut source)

        return Writer((func(_coconut_where_a_0), _coconut_where_w_0))  #33 (line in Coconut source)


    @_coconut_tco  #36 (line in Coconut source)
    def __bind__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], Writer[_coconut_typevar_W_0, _coconut_typevar_B_1]]) -> Writer[_coconut_typevar_W_0, _coconut_typevar_B_1]:  #36 (line in Coconut source)
        a, w1 = self.runWriter  #37 (line in Coconut source)
        next_m: T.Any = func(a)  #38 (line in Coconut source)
        if not (isinstance)(next_m, (Writer, Pure)) and (  #39 (line in Coconut source)
            (isinstance)(next_m, Polymorphic) or (defines)(next_m, "__bind__")):  #40 (line in Coconut source)
# a do block whose first action is of Writer, but which is in a transformer
            return _coconut_tail_call_of((bind))(self.generalize(), (lambda _: next_m))  #43 (line in Coconut source)
        b, w2 = asWriter(next_m).runWriter  #44 (line in Coconut source)
        return Writer((b, mappend(w1, w2)))  #45 (line in Coconut source)


    @staticmethod  #47 (line in Coconut source)
    def __writer__(aw: (_coconut.typing.Tuple[T.Any, T.Any])) -> Writer:  #48 (line in Coconut source)
        return Writer(aw)  #48 (line in Coconut source)


    @_coconut_tco  #50 (line in Coconut source)
    def generalize(self) -> T.Any:  #50 (line in Coconut source)
        return _coconut_tail_call_of(_class.writer)(self.runWriter)  #51 (line in Coconut source)


    @_coconut_tco  #53 (line in Coconut source)
    def __listen__(self) -> Writer:  #53 (line in Coconut source)
        return _coconut_tail_call_of(listen)(self)  #53 (line in Coconut source)


    @_coconut_tco  #55 (line in Coconut source)
    def __pass__(self) -> Writer:  #55 (line in Coconut source)
        return _coconut_tail_call_of(pass_)(T.cast(T.Any, self))  #55 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('runWriter',))  #55 (line in Coconut source)

@_coconut_tco  #58 (line in Coconut source)
def asWriter(m: T.Any) -> Writer:  #58 (line in Coconut source)
    """
    asWriter :: Writer w a -> Writer w a
    -- resolves placeholders like pure(x) to Writer
    """  #62 (line in Coconut source)
    return _coconut_tail_call_of((asActionOf))(m, Writer((None, mempty)))  #63 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asWriter)  #58 (line in Coconut source)


_coconut_typevar_W_1 = _coconut.typing.TypeVar("_coconut_typevar_W_1", infer_variance=True)  #66 (line in Coconut source)
_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #66 (line in Coconut source)

def runWriter(m: Writer[_coconut_typevar_W_1, _coconut_typevar_A_1]) -> (_coconut.typing.Tuple[_coconut_typevar_A_1, _coconut_typevar_W_1]):  #66 (line in Coconut source)
    """
    runWriter :: Writer w a -> (a, w)
    """  #69 (line in Coconut source)
    return asWriter(m).runWriter  #70 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runWriter)  #66 (line in Coconut source)


_coconut_typevar_W_2 = _coconut.typing.TypeVar("_coconut_typevar_W_2", infer_variance=True)  #73 (line in Coconut source)

def execWriter(m: Writer[_coconut_typevar_W_2, T.Any]) -> _coconut_typevar_W_2:  #73 (line in Coconut source)
    """
    execWriter :: Writer w a -> w
    """  #76 (line in Coconut source)
    return runWriter(m)[1]  #77 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(execWriter)  #73 (line in Coconut source)


_coconut_typevar_W_3 = _coconut.typing.TypeVar("_coconut_typevar_W_3", infer_variance=True)  #80 (line in Coconut source)
_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #80 (line in Coconut source)

def writer(aw: (_coconut.typing.Tuple[_coconut_typevar_A_2, _coconut_typevar_W_3])) -> Writer[_coconut_typevar_W_3, _coconut_typevar_A_2]:  #80 (line in Coconut source)
    """
    writer :: (a, w) -> Writer w a
    """  #83 (line in Coconut source)
    return Writer(aw)  #84 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(writer)  #80 (line in Coconut source)


_coconut_typevar_W_4 = _coconut.typing.TypeVar("_coconut_typevar_W_4", infer_variance=True)  #87 (line in Coconut source)

def tell(w: _coconut_typevar_W_4) -> Writer[_coconut_typevar_W_4, Unit]:  #87 (line in Coconut source)
    """
    tell :: w -> Writer w ()
    """  #90 (line in Coconut source)
    return Writer(((), w))  #91 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tell)  #87 (line in Coconut source)


if TYPE_CHECKING:  #94 (line in Coconut source)
    _coconut_typevar_W_5 = _coconut.typing.TypeVar("_coconut_typevar_W_5", infer_variance=True)  #94 (line in Coconut source)
    _coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #94 (line in Coconut source)
    @_coconut.typing.overload  #94 (line in Coconut source)
    @_coconut_tco  #94 (line in Coconut source)
    def listen(m: Writer[_coconut_typevar_W_5, _coconut_typevar_A_3]) -> Writer[_coconut_typevar_W_5, (_coconut.typing.Tuple[_coconut_typevar_A_3, _coconut_typevar_W_5])]:  #94 (line in Coconut source)
        """
    listen :: MonadWriter w m => m a -> m (a, w)
    """  #94 (line in Coconut source)

        if _coconut.isinstance(m, Writer) and _coconut.isinstance(m.runWriter, _coconut.abc.Sequence) and not _coconut.isinstance(m.runWriter, (_coconut.str, _coconut.bytes)) and _coconut.len(m.runWriter) == 2 and _coconut.bool():  #100 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(Writer[_coconut_typevar_W_5, _coconut_typevar_A_3], None)), Writer) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(Writer, None)), _coconut.typing.cast(Writer[_coconut_typevar_W_5, _coconut_typevar_A_3], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #100 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), Writer) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(Writer, None)), _coconut.typing.cast(T.Any, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #100 (line in Coconut source)
            a = m.runWriter[0]  # pyright: ignore[reportGeneralTypeIssues]  #100 (line in Coconut source)
            w = m.runWriter[1]  # pyright: ignore[reportGeneralTypeIssues]  #100 (line in Coconut source)
            return Writer(((a, w), w))  #100 (line in Coconut source)
        _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(Writer[_coconut_typevar_W_5, _coconut_typevar_A_3], None)), Writer) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(Writer, None)), _coconut.typing.cast(Writer[_coconut_typevar_W_5, _coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #101 (line in Coconut source)
        return _class.listen(m)  #101 (line in Coconut source)


    @_coconut.typing.overload  #94 (line in Coconut source)
    @_coconut_tco  #94 (line in Coconut source)
    def listen(m: T.Any) -> T.Any:  #94 (line in Coconut source)
        """
    listen :: MonadWriter w m => m a -> m (a, w)
    """  #94 (line in Coconut source)

        if _coconut.isinstance(m, Writer) and _coconut.isinstance(m.runWriter, _coconut.abc.Sequence) and not _coconut.isinstance(m.runWriter, (_coconut.str, _coconut.bytes)) and _coconut.len(m.runWriter) == 2 and _coconut.bool():  #100 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), Writer) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(Writer, None)), _coconut.typing.cast(T.Any, None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #100 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(Writer[_coconut_typevar_W_5, _coconut_typevar_A_3], None)), Writer) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(Writer[_coconut_typevar_W_5, _coconut_typevar_A_3], None)), _coconut.typing.cast(Writer, None))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #100 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(Writer[_coconut_typevar_W_5, _coconut_typevar_A_3], None)), Writer) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(Writer, None)), _coconut.typing.cast(Writer[_coconut_typevar_W_5, _coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #100 (line in Coconut source)
            a = m.runWriter[0]  # pyright: ignore[reportGeneralTypeIssues]  #100 (line in Coconut source)
            w = m.runWriter[1]  # pyright: ignore[reportGeneralTypeIssues]  #100 (line in Coconut source)
            return Writer(((a, w), w))  #100 (line in Coconut source)
        _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), Writer) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(Writer, None)), _coconut.typing.cast(T.Any, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #101 (line in Coconut source)
        return _class.listen(m)  #101 (line in Coconut source)


    @_coconut_tco  #94 (line in Coconut source)
    def listen(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #94 (line in Coconut source)
        """
    listen :: MonadWriter w m => m a -> m (a, w)
    """  #94 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #94 (line in Coconut source)
else:  #94 (line in Coconut source)
    @_coconut_tco  #94 (line in Coconut source)
    @_coconut_match_params(('1 _coconut_match_arg_0', '0 m'))  #97 (line in Coconut source)
    def listen(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #94 (line in Coconut source)
        """
    listen :: MonadWriter w m => m a -> m (a, w)
    """  #94 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #94 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #94 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #94 (line in Coconut source)
        if not _coconut_match_check_0:  #100 (line in Coconut source)
            if _coconut_match_args_len == 1:  #100 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #100 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Writer):  #100 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_data_fields(_coconut_match_temp_0, Writer, 'Writer', 1)  #100 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #100 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_temp_1[0]  #100 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_2) == 2):  #100 (line in Coconut source)
                            _coconut_match_set_name_a = _coconut_match_temp_2[0]  #100 (line in Coconut source)
                            _coconut_match_set_name_w = _coconut_match_temp_2[1]  #100 (line in Coconut source)
                            if not _coconut_match_kwargs:  #100 (line in Coconut source)
                                _coconut_match_check_0 = True  #100 (line in Coconut source)
            if _coconut_match_check_0:  #100 (line in Coconut source)
                a = _coconut_match_set_name_a  #100 (line in Coconut source)
                w = _coconut_match_set_name_w  #100 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types)):  #100 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def listen[W, A]:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #100 (line in Coconut source)

                return Writer(((a, w), w))  #100 (line in Coconut source)

        if not _coconut_match_check_0:  #101 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)):  #101 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #101 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_3  #101 (line in Coconut source)
                if not _coconut_match_kwargs:  #101 (line in Coconut source)
                    _coconut_match_check_0 = True  #101 (line in Coconut source)
            if _coconut_match_check_0:  #101 (line in Coconut source)
                m = _coconut_match_set_name_m  #101 (line in Coconut source)

                return _coconut_tail_call_of(_class.listen)(m)  #101 (line in Coconut source)



        if _coconut_match_check_0 is False:  #94 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def listen[W, A]:', _coconut_match_args, _coconut_match_kwargs)  #94 (line in Coconut source)




if TYPE_CHECKING:  #104 (line in Coconut source)
    _coconut_typevar_W_6 = _coconut.typing.TypeVar("_coconut_typevar_W_6", infer_variance=True)  #104 (line in Coconut source)
    _coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #104 (line in Coconut source)
    _coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #104 (line in Coconut source)
    @_coconut.typing.overload  #104 (line in Coconut source)
    @_coconut_tco  #104 (line in Coconut source)
    def listens(func: _coconut.typing.Callable[[_coconut_typevar_W_6], _coconut_typevar_B_2], m: Writer[_coconut_typevar_W_6, _coconut_typevar_A_4]) -> Writer[_coconut_typevar_W_6, (_coconut.typing.Tuple[_coconut_typevar_A_4, _coconut_typevar_B_2])]:  #104 (line in Coconut source)
        """
    listens :: MonadWriter w m => (w -> b) -> m a -> m (a, b)
    """  #104 (line in Coconut source)

        if _coconut.isinstance(m, Writer) and _coconut.isinstance(m.runWriter, _coconut.abc.Sequence) and not _coconut.isinstance(m.runWriter, (_coconut.str, _coconut.bytes)) and _coconut.len(m.runWriter) == 2 and _coconut.bool():  #110 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(Writer[_coconut_typevar_W_6, _coconut_typevar_A_4], None)), Writer) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(Writer, None)), _coconut.typing.cast(Writer[_coconut_typevar_W_6, _coconut_typevar_A_4], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #110 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), Writer) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(Writer, None)), _coconut.typing.cast(T.Any, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #110 (line in Coconut source)
            a = m.runWriter[0]  # pyright: ignore[reportGeneralTypeIssues]  #110 (line in Coconut source)
            w = m.runWriter[1]  # pyright: ignore[reportGeneralTypeIssues]  #110 (line in Coconut source)
            return Writer(((a, func(w)), w))  #110 (line in Coconut source)
        _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(Writer[_coconut_typevar_W_6, _coconut_typevar_A_4], None)), Writer) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(Writer, None)), _coconut.typing.cast(Writer[_coconut_typevar_W_6, _coconut_typevar_A_4], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #111 (line in Coconut source)
        return _class.listens(func, m)  #111 (line in Coconut source)


    @_coconut.typing.overload  #104 (line in Coconut source)
    @_coconut_tco  #104 (line in Coconut source)
    def listens(func: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> T.Any:  #104 (line in Coconut source)
        """
    listens :: MonadWriter w m => (w -> b) -> m a -> m (a, b)
    """  #104 (line in Coconut source)

        if _coconut.isinstance(m, Writer) and _coconut.isinstance(m.runWriter, _coconut.abc.Sequence) and not _coconut.isinstance(m.runWriter, (_coconut.str, _coconut.bytes)) and _coconut.len(m.runWriter) == 2 and _coconut.bool():  #110 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), Writer) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(Writer, None)), _coconut.typing.cast(T.Any, None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #110 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(Writer[_coconut_typevar_W_6, _coconut_typevar_A_4], None)), Writer) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(Writer[_coconut_typevar_W_6, _coconut_typevar_A_4], None)), _coconut.typing.cast(Writer, None))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #110 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(Writer[_coconut_typevar_W_6, _coconut_typevar_A_4], None)), Writer) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(Writer, None)), _coconut.typing.cast(Writer[_coconut_typevar_W_6, _coconut_typevar_A_4], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #110 (line in Coconut source)
            a = m.runWriter[0]  # pyright: ignore[reportGeneralTypeIssues]  #110 (line in Coconut source)
            w = m.runWriter[1]  # pyright: ignore[reportGeneralTypeIssues]  #110 (line in Coconut source)
            return Writer(((a, func(w)), w))  #110 (line in Coconut source)
        _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), Writer) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(Writer, None)), _coconut.typing.cast(T.Any, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #111 (line in Coconut source)
        return _class.listens(func, m)  #111 (line in Coconut source)


    @_coconut_tco  #104 (line in Coconut source)
    def listens(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #104 (line in Coconut source)
        """
    listens :: MonadWriter w m => (w -> b) -> m a -> m (a, b)
    """  #104 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #104 (line in Coconut source)
else:  #104 (line in Coconut source)
    @_coconut_tco  #104 (line in Coconut source)
    @_coconut_match_params(('2 func, _coconut_match_arg_1', '0 func, m'))  #107 (line in Coconut source)
    def listens(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #104 (line in Coconut source)
        """
    listens :: MonadWriter w m => (w -> b) -> m a -> m (a, b)
    """  #104 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #104 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #104 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #104 (line in Coconut source)
        if not _coconut_match_check_1:  #110 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #110 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #110 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1]  #110 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, Writer):  #110 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_data_fields(_coconut_match_temp_4, Writer, 'Writer', 1)  #110 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #110 (line in Coconut source)
                        _coconut_match_temp_6 = _coconut_match_temp_5[0]  #110 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list) or _coconut.isinstance(_coconut_match_temp_6, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_6) == 2):  #110 (line in Coconut source)
                            _coconut_match_set_name_a = _coconut_match_temp_6[0]  #110 (line in Coconut source)
                            _coconut_match_set_name_w = _coconut_match_temp_6[1]  #110 (line in Coconut source)
                            if not _coconut_match_kwargs:  #110 (line in Coconut source)
                                _coconut_match_check_1 = True  #110 (line in Coconut source)
            if _coconut_match_check_1:  #110 (line in Coconut source)
                func = _coconut_match_set_name_func  #110 (line in Coconut source)
                a = _coconut_match_set_name_a  #110 (line in Coconut source)
                w = _coconut_match_set_name_w  #110 (line in Coconut source)
                if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_6, _coconut.str_like_types)):  #110 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def listens[W, A, B]:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #110 (line in Coconut source)

                return Writer(((a, func(w)), w))  #110 (line in Coconut source)

        if not _coconut_match_check_1:  #111 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("m" in _coconut_match_kwargs)):  #111 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #111 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("m")  #111 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_7  #111 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_8  #111 (line in Coconut source)
                if not _coconut_match_kwargs:  #111 (line in Coconut source)
                    _coconut_match_check_1 = True  #111 (line in Coconut source)
            if _coconut_match_check_1:  #111 (line in Coconut source)
                func = _coconut_match_set_name_func  #111 (line in Coconut source)
                m = _coconut_match_set_name_m  #111 (line in Coconut source)

                return _coconut_tail_call_of(_class.listens)(func, m)  #111 (line in Coconut source)



        if _coconut_match_check_1 is False:  #104 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def listens[W, A, B]:', _coconut_match_args, _coconut_match_kwargs)  #104 (line in Coconut source)




if TYPE_CHECKING:  #114 (line in Coconut source)
    _coconut_typevar_W_7 = _coconut.typing.TypeVar("_coconut_typevar_W_7", infer_variance=True)  #114 (line in Coconut source)
    _coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #114 (line in Coconut source)
    @_coconut.typing.overload  #114 (line in Coconut source)
    @_coconut_tco  #114 (line in Coconut source)
    def pass_(m: Writer[_coconut_typevar_W_7, (_coconut.typing.Tuple[_coconut_typevar_A_5, _coconut.typing.Callable[[_coconut_typevar_W_7], _coconut_typevar_W_7]])]) -> Writer[_coconut_typevar_W_7, _coconut_typevar_A_5]:  #114 (line in Coconut source)
        """
    pass :: MonadWriter w m => m (a, w -> w) -> m a
    """  #114 (line in Coconut source)

        if _coconut.isinstance(m, Writer) and _coconut.isinstance(m.runWriter, _coconut.abc.Sequence) and not _coconut.isinstance(m.runWriter, (_coconut.str, _coconut.bytes)) and _coconut.len(m.runWriter) == 2 and _coconut.bool():  #120 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(Writer[_coconut_typevar_W_7, (_coconut.typing.Tuple[_coconut_typevar_A_5, _coconut.typing.Callable[[_coconut_typevar_W_7], _coconut_typevar_W_7]])], None)), Writer) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(Writer, None)), _coconut.typing.cast(Writer[_coconut_typevar_W_7, (_coconut.typing.Tuple[_coconut_typevar_A_5, _coconut.typing.Callable[[_coconut_typevar_W_7], _coconut_typevar_W_7]])], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #120 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), Writer) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(Writer, None)), _coconut.typing.cast(T.Any, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #120 (line in Coconut source)
            _coconut_case_item_0 = m.runWriter[0]  # pyright: ignore[reportGeneralTypeIssues]  #120 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_0, (_coconut.str, _coconut.bytes))  #120 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_0) == 2  #120 (line in Coconut source)
            a = _coconut_case_item_0[0]  # pyright: ignore[reportGeneralTypeIssues]  #120 (line in Coconut source)
            f = _coconut_case_item_0[1]  # pyright: ignore[reportGeneralTypeIssues]  #120 (line in Coconut source)
            w = m.runWriter[1]  # pyright: ignore[reportGeneralTypeIssues]  #120 (line in Coconut source)
            return Writer((a, f(w)))  #120 (line in Coconut source)
        _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(Writer[_coconut_typevar_W_7, (_coconut.typing.Tuple[_coconut_typevar_A_5, _coconut.typing.Callable[[_coconut_typevar_W_7], _coconut_typevar_W_7]])], None)), Writer) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(Writer, None)), _coconut.typing.cast(Writer[_coconut_typevar_W_7, (_coconut.typing.Tuple[_coconut_typevar_A_5, _coconut.typing.Callable[[_coconut_typevar_W_7], _coconut_typevar_W_7]])], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #121 (line in Coconut source)
        return _class.pass_(m)  #121 (line in Coconut source)


    @_coconut.typing.overload  #114 (line in Coconut source)
    @_coconut_tco  #114 (line in Coconut source)
    def pass_(m: T.Any) -> T.Any:  #114 (line in Coconut source)
        """
    pass :: MonadWriter w m => m (a, w -> w) -> m a
    """  #114 (line in Coconut source)

        if _coconut.isinstance(m, Writer) and _coconut.isinstance(m.runWriter, _coconut.abc.Sequence) and not _coconut.isinstance(m.runWriter, (_coconut.str, _coconut.bytes)) and _coconut.len(m.runWriter) == 2 and _coconut.bool():  #120 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), Writer) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(Writer, None)), _coconut.typing.cast(T.Any, None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #120 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(Writer[_coconut_typevar_W_7, (_coconut.typing.Tuple[_coconut_typevar_A_5, _coconut.typing.Callable[[_coconut_typevar_W_7], _coconut_typevar_W_7]])], None)), Writer) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(Writer[_coconut_typevar_W_7, (_coconut.typing.Tuple[_coconut_typevar_A_5, _coconut.typing.Callable[[_coconut_typevar_W_7], _coconut_typevar_W_7]])], None)), _coconut.typing.cast(Writer, None))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #120 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(Writer[_coconut_typevar_W_7, (_coconut.typing.Tuple[_coconut_typevar_A_5, _coconut.typing.Callable[[_coconut_typevar_W_7], _coconut_typevar_W_7]])], None)), Writer) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(Writer, None)), _coconut.typing.cast(Writer[_coconut_typevar_W_7, (_coconut.typing.Tuple[_coconut_typevar_A_5, _coconut.typing.Callable[[_coconut_typevar_W_7], _coconut_typevar_W_7]])], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #120 (line in Coconut source)
            _coconut_case_item_1 = m.runWriter[0]  # pyright: ignore[reportGeneralTypeIssues]  #120 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_1, (_coconut.str, _coconut.bytes))  #120 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_1) == 2  #120 (line in Coconut source)
            a = _coconut_case_item_1[0]  # pyright: ignore[reportGeneralTypeIssues]  #120 (line in Coconut source)
            f = _coconut_case_item_1[1]  # pyright: ignore[reportGeneralTypeIssues]  #120 (line in Coconut source)
            w = m.runWriter[1]  # pyright: ignore[reportGeneralTypeIssues]  #120 (line in Coconut source)
            return Writer((a, f(w)))  #120 (line in Coconut source)
        _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), Writer) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(Writer, None)), _coconut.typing.cast(T.Any, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #121 (line in Coconut source)
        return _class.pass_(m)  #121 (line in Coconut source)


    @_coconut_tco  #114 (line in Coconut source)
    def pass_(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #114 (line in Coconut source)
        """
    pass :: MonadWriter w m => m (a, w -> w) -> m a
    """  #114 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #114 (line in Coconut source)
else:  #114 (line in Coconut source)
    @_coconut_tco  #114 (line in Coconut source)
    @_coconut_match_params(('1 _coconut_match_arg_0', '0 m'))  #117 (line in Coconut source)
    def pass_(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #114 (line in Coconut source)
        """
    pass :: MonadWriter w m => m (a, w -> w) -> m a
    """  #114 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #114 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #114 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #114 (line in Coconut source)
        if not _coconut_match_check_2:  #120 (line in Coconut source)
            if _coconut_match_args_len == 1:  #120 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0]  #120 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_9, Writer):  #120 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_data_fields(_coconut_match_temp_9, Writer, 'Writer', 1)  #120 (line in Coconut source)
                    if _coconut_match_temp_10 is not None:  #120 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut_match_temp_10[0]  #120 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_11, _coconut.list) or _coconut.isinstance(_coconut_match_temp_11, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_11) == 2):  #120 (line in Coconut source)
                            _coconut_match_temp_12 = _coconut_match_temp_11[0]  #120 (line in Coconut source)
                            _coconut_match_set_name_w = _coconut_match_temp_11[1]  #120 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_match_temp_12, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_12, _coconut.list) or _coconut.isinstance(_coconut_match_temp_12, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_12) == 2):  #120 (line in Coconut source)
                                _coconut_match_set_name_a = _coconut_match_temp_12[0]  #120 (line in Coconut source)
                                _coconut_match_set_name_f = _coconut_match_temp_12[1]  #120 (line in Coconut source)
                                if not _coconut_match_kwargs:  #120 (line in Coconut source)
                                    _coconut_match_check_2 = True  #120 (line in Coconut source)
            if _coconut_match_check_2:  #120 (line in Coconut source)
                a = _coconut_match_set_name_a  #120 (line in Coconut source)
                f = _coconut_match_set_name_f  #120 (line in Coconut source)
                w = _coconut_match_set_name_w  #120 (line in Coconut source)
                if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_11, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_11, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_12, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_12, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_12, _coconut.str_like_types)):  #120 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def pass_[W, A]:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #120 (line in Coconut source)

                return Writer((a, f(w)))  #120 (line in Coconut source)

        if not _coconut_match_check_2:  #121 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)):  #121 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #121 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_13  #121 (line in Coconut source)
                if not _coconut_match_kwargs:  #121 (line in Coconut source)
                    _coconut_match_check_2 = True  #121 (line in Coconut source)
            if _coconut_match_check_2:  #121 (line in Coconut source)
                m = _coconut_match_set_name_m  #121 (line in Coconut source)

                return _coconut_tail_call_of(_class.pass_)(m)  #121 (line in Coconut source)



        if _coconut_match_check_2 is False:  #114 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def pass_[W, A]:', _coconut_match_args, _coconut_match_kwargs)  #114 (line in Coconut source)




_coconut_typevar_W_8 = _coconut.typing.TypeVar("_coconut_typevar_W_8", infer_variance=True)  #124 (line in Coconut source)
_coconut_typevar_V_0 = _coconut.typing.TypeVar("_coconut_typevar_V_0", infer_variance=True)  #124 (line in Coconut source)
_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #124 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #124 (line in Coconut source)

def mapWriter(func: _coconut.typing.Callable[[(_coconut.typing.Tuple[_coconut_typevar_A_6, _coconut_typevar_W_8])], (_coconut.typing.Tuple[_coconut_typevar_B_3, _coconut_typevar_V_0])], m: Writer[_coconut_typevar_W_8, _coconut_typevar_A_6]) -> Writer[_coconut_typevar_V_0, _coconut_typevar_B_3]:  #124 (line in Coconut source)
    """
    mapWriter :: ((a, w) -> (b, w')) -> Writer w a -> Writer w' b
    """  #127 (line in Coconut source)
    return Writer(func(runWriter(m)))  #128 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapWriter)  #124 (line in Coconut source)


if TYPE_CHECKING:  #131 (line in Coconut source)
    _coconut_typevar_W_9 = _coconut.typing.TypeVar("_coconut_typevar_W_9", infer_variance=True)  #131 (line in Coconut source)
    _coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #131 (line in Coconut source)
    @_coconut.typing.overload  #131 (line in Coconut source)
    @_coconut_tco  #131 (line in Coconut source)
    def censor(func: _coconut.typing.Callable[[_coconut_typevar_W_9], _coconut_typevar_W_9], m: Writer[_coconut_typevar_W_9, _coconut_typevar_A_7]) -> Writer[_coconut_typevar_W_9, _coconut_typevar_A_7]:  #131 (line in Coconut source)
        """
    censor :: MonadWriter w m => (w -> w) -> m a -> m a
    """  #131 (line in Coconut source)

        if _coconut.isinstance(m, Writer) and _coconut.isinstance(m.runWriter, _coconut.abc.Sequence) and not _coconut.isinstance(m.runWriter, (_coconut.str, _coconut.bytes)) and _coconut.len(m.runWriter) == 2 and _coconut.bool():  #137 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(Writer[_coconut_typevar_W_9, _coconut_typevar_A_7], None)), Writer) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(Writer, None)), _coconut.typing.cast(Writer[_coconut_typevar_W_9, _coconut_typevar_A_7], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #137 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), Writer) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(Writer, None)), _coconut.typing.cast(T.Any, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #137 (line in Coconut source)
            a = m.runWriter[0]  # pyright: ignore[reportGeneralTypeIssues]  #137 (line in Coconut source)
            w = m.runWriter[1]  # pyright: ignore[reportGeneralTypeIssues]  #137 (line in Coconut source)
            return Writer((a, func(w)))  #137 (line in Coconut source)
        _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(Writer[_coconut_typevar_W_9, _coconut_typevar_A_7], None)), Writer) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(Writer, None)), _coconut.typing.cast(Writer[_coconut_typevar_W_9, _coconut_typevar_A_7], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #138 (line in Coconut source)
        return _class.censor(func, m)  #138 (line in Coconut source)


    @_coconut.typing.overload  #131 (line in Coconut source)
    @_coconut_tco  #131 (line in Coconut source)
    def censor(func: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> T.Any:  #131 (line in Coconut source)
        """
    censor :: MonadWriter w m => (w -> w) -> m a -> m a
    """  #131 (line in Coconut source)

        if _coconut.isinstance(m, Writer) and _coconut.isinstance(m.runWriter, _coconut.abc.Sequence) and not _coconut.isinstance(m.runWriter, (_coconut.str, _coconut.bytes)) and _coconut.len(m.runWriter) == 2 and _coconut.bool():  #137 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), Writer) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(Writer, None)), _coconut.typing.cast(T.Any, None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #137 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(Writer[_coconut_typevar_W_9, _coconut_typevar_A_7], None)), Writer) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(Writer[_coconut_typevar_W_9, _coconut_typevar_A_7], None)), _coconut.typing.cast(Writer, None))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #137 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(Writer[_coconut_typevar_W_9, _coconut_typevar_A_7], None)), Writer) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(Writer, None)), _coconut.typing.cast(Writer[_coconut_typevar_W_9, _coconut_typevar_A_7], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #137 (line in Coconut source)
            a = m.runWriter[0]  # pyright: ignore[reportGeneralTypeIssues]  #137 (line in Coconut source)
            w = m.runWriter[1]  # pyright: ignore[reportGeneralTypeIssues]  #137 (line in Coconut source)
            return Writer((a, func(w)))  #137 (line in Coconut source)
        _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), Writer) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(Writer, None)), _coconut.typing.cast(T.Any, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #138 (line in Coconut source)
        return _class.censor(func, m)  #138 (line in Coconut source)


    @_coconut_tco  #131 (line in Coconut source)
    def censor(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #131 (line in Coconut source)
        """
    censor :: MonadWriter w m => (w -> w) -> m a -> m a
    """  #131 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #131 (line in Coconut source)
else:  #131 (line in Coconut source)
    @_coconut_tco  #131 (line in Coconut source)
    @_coconut_match_params(('2 func, _coconut_match_arg_1', '0 func, m'))  #134 (line in Coconut source)
    def censor(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #131 (line in Coconut source)
        """
    censor :: MonadWriter w m => (w -> w) -> m a -> m a
    """  #131 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #131 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #131 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #131 (line in Coconut source)
        if not _coconut_match_check_3:  #137 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #137 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #137 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[1]  #137 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_14, Writer):  #137 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_data_fields(_coconut_match_temp_14, Writer, 'Writer', 1)  #137 (line in Coconut source)
                    if _coconut_match_temp_15 is not None:  #137 (line in Coconut source)
                        _coconut_match_temp_16 = _coconut_match_temp_15[0]  #137 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_16, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_16, _coconut.list) or _coconut.isinstance(_coconut_match_temp_16, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_16) == 2):  #137 (line in Coconut source)
                            _coconut_match_set_name_a = _coconut_match_temp_16[0]  #137 (line in Coconut source)
                            _coconut_match_set_name_w = _coconut_match_temp_16[1]  #137 (line in Coconut source)
                            if not _coconut_match_kwargs:  #137 (line in Coconut source)
                                _coconut_match_check_3 = True  #137 (line in Coconut source)
            if _coconut_match_check_3:  #137 (line in Coconut source)
                func = _coconut_match_set_name_func  #137 (line in Coconut source)
                a = _coconut_match_set_name_a  #137 (line in Coconut source)
                w = _coconut_match_set_name_w  #137 (line in Coconut source)
                if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_16, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_16, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_16, _coconut.str_like_types)):  #137 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def censor[W, A]:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #137 (line in Coconut source)

                return Writer((a, func(w)))  #137 (line in Coconut source)

        if not _coconut_match_check_3:  #138 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("m" in _coconut_match_kwargs)):  #138 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #138 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("m")  #138 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_17  #138 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_18  #138 (line in Coconut source)
                if not _coconut_match_kwargs:  #138 (line in Coconut source)
                    _coconut_match_check_3 = True  #138 (line in Coconut source)
            if _coconut_match_check_3:  #138 (line in Coconut source)
                func = _coconut_match_set_name_func  #138 (line in Coconut source)
                m = _coconut_match_set_name_m  #138 (line in Coconut source)

                return _coconut_tail_call_of(_class.censor)(func, m)  #138 (line in Coconut source)



        if _coconut_match_check_3 is False:  #131 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def censor[W, A]:', _coconut_match_args, _coconut_match_kwargs)  #131 (line in Coconut source)




__all__ = [  #141 (line in Coconut source)
    "Writer",  #142 (line in Coconut source)
    "asWriter",  #143 (line in Coconut source)
    "runWriter",  #144 (line in Coconut source)
    "execWriter",  #145 (line in Coconut source)
    "writer",  #146 (line in Coconut source)
    "tell",  #147 (line in Coconut source)
    "listen",  #148 (line in Coconut source)
    "listens",  #149 (line in Coconut source)
    "pass_",  #150 (line in Coconut source)
    "censor",  #151 (line in Coconut source)
    "mapWriter",  #152 (line in Coconut source)
    "WriterT",  #153 (line in Coconut source)
    "runWriterT",  #154 (line in Coconut source)
    "execWriterT",  #155 (line in Coconut source)
    "mapWriterT",  #156 (line in Coconut source)
    "writerT"]  #157 (line in Coconut source)
