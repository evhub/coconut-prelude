#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xe032d803

# Compiled with Coconut version 3.4.0-post_dev144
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
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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



import threading as _threading  #5 (line in Coconut source)
if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

import prelude.Control.Monad.Writer.Class as _class  #8 (line in Coconut source)
from prelude.base.classes import Generalizable  #9 (line in Coconut source)
from prelude.base.classes import asActionOf  #9 (line in Coconut source)
from prelude.base.classes import Mempty  #9 (line in Coconut source)
from prelude.base.classes import Monadic  #9 (line in Coconut source)
from prelude.base.classes import Polymorphic  #9 (line in Coconut source)
from prelude.base.classes import Pure  #9 (line in Coconut source)
from prelude.base.classes import bind  #9 (line in Coconut source)
from prelude.base.classes import mappend  #9 (line in Coconut source)
from prelude.base.classes import mempty  #9 (line in Coconut source)
from prelude.base.instances import defines  #20 (line in Coconut source)
from prelude.base.trampoline import Bind  #21 (line in Coconut source)
from prelude.base.trampoline import go_on  #21 (line in Coconut source)
from prelude.base.types import Unit  #22 (line in Coconut source)
from prelude.Control.Monad.Trans.Writer import WriterT  # NOQA (re-exported, as mtl does)  #23 (line in Coconut source)
from prelude.Control.Monad.Trans.Writer import runWriterT  # NOQA (re-exported, as mtl does)  #23 (line in Coconut source)
from prelude.Control.Monad.Trans.Writer import execWriterT  # NOQA (re-exported, as mtl does)  #23 (line in Coconut source)
from prelude.Control.Monad.Trans.Writer import mapWriterT  # NOQA (re-exported, as mtl does)  #23 (line in Coconut source)
from prelude.Control.Monad.Trans.Writer import writerT  # NOQA (re-exported, as mtl does)  #23 (line in Coconut source)


class _Inside(_threading.local):  #26 (line in Coconut source)
    """Whether this thread is running a function that an action was bound to."""  #27 (line in Coconut source)
    running = False  #28 (line in Coconut source)


_inside = _Inside()  #31 (line in Coconut source)


_coconut_typevar_W_0 = _coconut.typing.TypeVar("_coconut_typevar_W_0", infer_variance=True)  #34 (line in Coconut source)
_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #34 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #63 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #66 (line in Coconut source)
if TYPE_CHECKING:  #34 (line in Coconut source)
    class _coconut_data_fields_Writer(_coconut.typing.Tuple['(_coconut.typing.Tuple[_coconut_typevar_A_0, _coconut_typevar_W_0])'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_W_0, _coconut_typevar_A_0]):  #34 (line in Coconut source)
        __match_args__ = ('runWriter',)  #34 (line in Coconut source)
        def __new__(cls, runWriter: '(_coconut.typing.Tuple[_coconut_typevar_A_0, _coconut_typevar_W_0])'):  #34 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #34 (line in Coconut source)
        @_coconut.property  #34 (line in Coconut source)
        def runWriter(self) -> '(_coconut.typing.Tuple[_coconut_typevar_A_0, _coconut_typevar_W_0])':  #34 (line in Coconut source)
            raise _coconut.NotImplementedError()  #34 (line in Coconut source)
else:  #34 (line in Coconut source)
    class _coconut_data_fields_Writer(_coconut.NamedTuple("Writer", [("runWriter", '(_coconut.typing.Tuple[_coconut_typevar_A_0, _coconut_typevar_W_0])')]), _coconut.typing.Generic[_coconut_typevar_W_0, _coconut_typevar_A_0]):  #34 (line in Coconut source)
        __slots__ = ()  #34 (line in Coconut source)
class Writer(_coconut_data_fields_Writer[_coconut_typevar_W_0, _coconut_typevar_A_0], Monadic[_coconut_typevar_A_0], Generalizable, _coconut.typing.Generic[_coconut_typevar_W_0, _coconut_typevar_A_0]):  #34 (line in Coconut source)
    """
    newtype Writer w a = Writer {runWriter :: (a, w)}
    -- a result paired with an accumulated Monoid output
    """  #38 (line in Coconut source)

    __slots__ = ()  #34 (line in Coconut source)
    _coconut_is_data = True  #34 (line in Coconut source)
    __match_args__ = ('runWriter',)  #34 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #34 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #34 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #34 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #34 (line in Coconut source)
    def __eq__(self, other):  #34 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #34 (line in Coconut source)
    def __hash__(self):  #34 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #34 (line in Coconut source)
    if not TYPE_CHECKING:  #34 (line in Coconut source)
        runWriter: (_coconut.typing.Tuple[_coconut_typevar_A_0, _coconut_typevar_W_0])  #34 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #34 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #34 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #34 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #34 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #34 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #34 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (runWriter,) = _coconut.data_field_getters(1)  #34 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #34 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #34 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #34 (line in Coconut source)
        __iter_getitem__ = None  #34 (line in Coconut source)
    _primitive = "__writer__"  #40 (line in Coconut source)

    __record_syntax__ = True  #42 (line in Coconut source)

    # An action that's bound while another one's function is running is only
    # noted down (as a Bind), for the first one's _drive to go on with, so that
    # any number of actions can follow each other without filling the stack.

    @property  #48 (line in Coconut source)
    def runWriter(self) -> (_coconut.typing.Tuple[_coconut_typevar_A_0, _coconut_typevar_W_0]):  #49 (line in Coconut source)
        """
        runWriter :: Writer w a -> (a, w)
        """  #52 (line in Coconut source)
        noted = tuple.__getitem__(self, 0)  #53 (line in Coconut source)
        return (  #54 (line in Coconut source)
            _drive(noted.m, (noted.cont, ()), ()).runWriter  #55 (line in Coconut source)
            if (isinstance)(noted, Bind)  #56 (line in Coconut source)
            else noted)  #57 (line in Coconut source)


    @staticmethod  #60 (line in Coconut source)
    def __pure__(x: T.Any) -> Writer[T.Any, T.Any]:  #61 (line in Coconut source)
        return Writer((x, mempty))  #61 (line in Coconut source)


    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_0]) -> Writer[_coconut_typevar_W_0, _coconut_typevar_B_0]:  #63 (line in Coconut source)
        _coconut_where_a_0, _coconut_where_w_0 = self.runWriter  #64 (line in Coconut source)

        return Writer((func(_coconut_where_a_0), _coconut_where_w_0))  #63 (line in Coconut source)


    @_coconut_tco  #66 (line in Coconut source)
    def __bind__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], Writer[_coconut_typevar_W_0, _coconut_typevar_B_1]]) -> Writer[_coconut_typevar_W_0, _coconut_typevar_B_1]:  #66 (line in Coconut source)
        if _inside.running:  #67 (line in Coconut source)
            return Writer(T.cast(T.Any, Bind(self, func)))  #67 (line in Coconut source)
        return _coconut_tail_call_of(_drive)(self, (func, ()), ())  #68 (line in Coconut source)


    @staticmethod  #71 (line in Coconut source)
    def __writer__(aw: (_coconut.typing.Tuple[T.Any, T.Any])) -> Writer:  #72 (line in Coconut source)
        return Writer(aw)  #72 (line in Coconut source)


    @_coconut_tco  #74 (line in Coconut source)
    def generalize(self) -> T.Any:  #74 (line in Coconut source)
        return _coconut_tail_call_of(_class.writer)(self.runWriter)  #75 (line in Coconut source)


    @_coconut_tco  #77 (line in Coconut source)
    def __listen__(self) -> Writer:  #77 (line in Coconut source)
        return _coconut_tail_call_of(listen)(self)  #77 (line in Coconut source)


    @_coconut_tco  #79 (line in Coconut source)
    def __pass__(self) -> Writer:  #79 (line in Coconut source)
        return _coconut_tail_call_of(pass_)(T.cast(T.Any, self))  #79 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('runWriter',))  #79 (line in Coconut source)

@_coconut_tco  #82 (line in Coconut source)
def _drive(m: T.Any, conts: T.Tuple[T.Any, ...], outputs: T.Tuple[T.Any, ...]) -> T.Any:  #82 (line in Coconut source)
    """Run an action and then the functions in conts, after some outputs (the last one first)."""  #83 (line in Coconut source)
    while True:  #82 (line in Coconut source)
        noted = tuple.__getitem__(m, 0)  #84 (line in Coconut source)
        if (isinstance)(noted, Bind):  #85 (line in Coconut source)
            try:  #86 (line in Coconut source)
                _coconut_tre_check_0 = _drive is _coconut_recursive_func_0  #86 (line in Coconut source)
            except _coconut.NameError:  #86 (line in Coconut source)
                _coconut_tre_check_0 = False  #86 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #86 (line in Coconut source)
                (m, conts, outputs,) = (noted.m, (noted.cont, conts), outputs,)  #86 (line in Coconut source)
                continue  #86 (line in Coconut source)
            else:  #86 (line in Coconut source)
                return _coconut_tail_call_of(_drive)(noted.m, (noted.cont, conts), outputs)  #86 (line in Coconut source)

        x, output = noted  #87 (line in Coconut source)
        so_far = outputs if (isinstance)(output, Mempty) else (output, outputs)  #88 (line in Coconut source)
        if not conts:  #89 (line in Coconut source)
            return Writer((x, _joined(so_far)))  #90 (line in Coconut source)
        cont, rest = conts  #91 (line in Coconut source)
        next_m = _noting(cont, x)  #92 (line in Coconut source)
        if not (isinstance)(next_m, (Writer, Pure)) and (  #93 (line in Coconut source)
            (isinstance)(next_m, Polymorphic) or (defines)(next_m, "__bind__")):  #94 (line in Coconut source)
            # a do block whose first action is of Writer, but which is in a transformer
            return _coconut_tail_call_of((bind))(_class.writer((x, _joined(so_far))), (lambda _: go_on(next_m, rest)))  #97 (line in Coconut source)
        return _coconut_tail_call_of(_drive)(asWriter(next_m), rest, so_far)  #98 (line in Coconut source)
        return None  #82 (line in Coconut source)


_coconut_recursive_func_0 = _drive  #82 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_drive)  #82 (line in Coconut source)


@_coconut_tco  #101 (line in Coconut source)
def _noting(cont: _coconut.typing.Callable[[T.Any], T.Any], x: T.Any) -> T.Any:  #101 (line in Coconut source)
    """cont(x), where binds are only noted down."""  #102 (line in Coconut source)
    if _inside.running:  #103 (line in Coconut source)
        return _coconut_tail_call_of(cont)(x)  #104 (line in Coconut source)
    _inside.running = True  # NOQA (this thread's own)  #105 (line in Coconut source)
    try:  #106 (line in Coconut source)
        return cont(x)  #107 (line in Coconut source)
    finally:  #108 (line in Coconut source)
        _inside.running = False  # NOQA (this thread's own)  #109 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_noting)  #101 (line in Coconut source)


@_coconut_tco  #112 (line in Coconut source)
def _joined(outputs: T.Tuple[T.Any, ...]) -> T.Any:  #112 (line in Coconut source)
    """All of the outputs, of which the last one comes first."""  #113 (line in Coconut source)
    return _coconut_tail_call_of(_mconcat)(  #114 (line in Coconut source)
        ([_coconut_obj[0] for _coconut_obj in  #118 (line in Coconut source)
        (takewhile)(bool,  #117 (line in Coconut source)
        (iterate)(_coconut.operator.itemgetter((1)),  #116 (line in Coconut source)
        outputs))])[_coconut.slice(None, None,  #115 (line in Coconut source)
        -1)])  #120 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_joined)  #112 (line in Coconut source)


if TYPE_CHECKING:  #124 (line in Coconut source)
    @_coconut_tco  #124 (line in Coconut source)
    def _mconcat(outputs: T.List[T.Any]) -> T.Any:  #124 (line in Coconut source)
        """
    Their mconcat, by halves: one at a time, each would copy all of the text
    or lists that came before it.
    """  #124 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((outputs,)))  #130 (line in Coconut source)
        if _coconut.isinstance(outputs, _coconut.abc.Sequence) and _coconut.len(outputs) == 0:  #130 (line in Coconut source)
            return mempty  #130 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((outputs,)))  #131 (line in Coconut source)
        if _coconut.isinstance(outputs, _coconut.abc.Sequence) and _coconut.len(outputs) == 1:  #131 (line in Coconut source)
            output = outputs[0]  # pyright: ignore[reportGeneralTypeIssues]  #131 (line in Coconut source)
            return output  #131 (line in Coconut source)
        _coconut_where_half_0 = len(outputs) // 2  #133 (line in Coconut source)


        return mappend(_mconcat(outputs[:_coconut_where_half_0]), _mconcat(outputs[_coconut_where_half_0:]))  #132 (line in Coconut source)

else:  #124 (line in Coconut source)
    @_coconut_tco  #124 (line in Coconut source)
    @_coconut_match_params('0 outputs', {"outputs": 'T.List[T.Any]', "return": 'T.Any'})  #124 (line in Coconut source)
    def _mconcat(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #124 (line in Coconut source)
        """
    Their mconcat, by halves: one at a time, each would copy all of the text
    or lists that came before it.
    """  #124 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #124 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #124 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #124 (line in Coconut source)
        if not _coconut_match_check_0:  #130 (line in Coconut source)
            if not TYPE_CHECKING:  #130 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.len(_coconut_match_args[0]) if (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list) or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[0], "ndim", 1) != 0)) else -1) if _coconut_match_args_len == 1 else -1  #130 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 0:  #130 (line in Coconut source)
                if _coconut_match_args_len == 1:  #130 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #130 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 0):  #130 (line in Coconut source)
                        if not _coconut_match_kwargs:  #130 (line in Coconut source)
                            _coconut_match_check_0 = True  #130 (line in Coconut source)
                if _coconut_match_check_0:  #130 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #130 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #130 (line in Coconut source)

                    return mempty  #130 (line in Coconut source)

        if not _coconut_match_check_0:  #131 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 1:  #131 (line in Coconut source)
                if _coconut_match_args_len == 1:  #131 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[0]  #131 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_1) == 1):  #131 (line in Coconut source)
                        _coconut_match_set_name_output = _coconut_match_temp_1[0]  #131 (line in Coconut source)
                        if not _coconut_match_kwargs:  #131 (line in Coconut source)
                            _coconut_match_check_0 = True  #131 (line in Coconut source)
                if _coconut_match_check_0:  #131 (line in Coconut source)
                    output = _coconut_match_set_name_output  #131 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #131 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([output])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #131 (line in Coconut source)

                    return output  #131 (line in Coconut source)

        if not _coconut_match_check_0:  #132 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("outputs" in _coconut_match_kwargs)):  #132 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("outputs")  #132 (line in Coconut source)
                _coconut_match_set_name_outputs = _coconut_match_temp_2  #132 (line in Coconut source)
                if not _coconut_match_kwargs:  #132 (line in Coconut source)
                    _coconut_match_check_0 = True  #132 (line in Coconut source)
            if _coconut_match_check_0:  #132 (line in Coconut source)
                outputs = _coconut_match_set_name_outputs  #132 (line in Coconut source)

                _coconut_where_half_0 = len(outputs) // 2  #133 (line in Coconut source)


                return _coconut_tail_call_of(mappend)(_mconcat(outputs[:_coconut_where_half_0]), _mconcat(outputs[_coconut_where_half_0:]))  #132 (line in Coconut source)


        if _coconut_match_check_0 is False:  #124 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _mconcat', _coconut_match_args, _coconut_match_kwargs)  #124 (line in Coconut source)




@_coconut_tco  #136 (line in Coconut source)
def asWriter(m: T.Any) -> Writer:  #136 (line in Coconut source)
    """
    asWriter :: Writer w a -> Writer w a
    -- resolves placeholders like pure(x) to Writer
    """  #140 (line in Coconut source)
    return _coconut_tail_call_of((asActionOf))(m, Writer((None, mempty)))  #141 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asWriter)  #136 (line in Coconut source)


_coconut_typevar_W_1 = _coconut.typing.TypeVar("_coconut_typevar_W_1", infer_variance=True)  #144 (line in Coconut source)
_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #144 (line in Coconut source)

def runWriter(m: Writer[_coconut_typevar_W_1, _coconut_typevar_A_1]) -> (_coconut.typing.Tuple[_coconut_typevar_A_1, _coconut_typevar_W_1]):  #144 (line in Coconut source)
    """
    runWriter :: Writer w a -> (a, w)
    """  #147 (line in Coconut source)
    return asWriter(m).runWriter  #148 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runWriter)  #144 (line in Coconut source)


_coconut_typevar_W_2 = _coconut.typing.TypeVar("_coconut_typevar_W_2", infer_variance=True)  #151 (line in Coconut source)

def execWriter(m: Writer[_coconut_typevar_W_2, T.Any]) -> _coconut_typevar_W_2:  #151 (line in Coconut source)
    """
    execWriter :: Writer w a -> w
    """  #154 (line in Coconut source)
    return runWriter(m)[1]  #155 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(execWriter)  #151 (line in Coconut source)


_coconut_typevar_W_3 = _coconut.typing.TypeVar("_coconut_typevar_W_3", infer_variance=True)  #158 (line in Coconut source)
_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #158 (line in Coconut source)

def writer(aw: (_coconut.typing.Tuple[_coconut_typevar_A_2, _coconut_typevar_W_3])) -> Writer[_coconut_typevar_W_3, _coconut_typevar_A_2]:  #158 (line in Coconut source)
    """
    writer :: (a, w) -> Writer w a
    """  #161 (line in Coconut source)
    return Writer(aw)  #162 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(writer)  #158 (line in Coconut source)


_coconut_typevar_W_4 = _coconut.typing.TypeVar("_coconut_typevar_W_4", infer_variance=True)  #165 (line in Coconut source)

def tell(w: _coconut_typevar_W_4) -> Writer[_coconut_typevar_W_4, Unit]:  #165 (line in Coconut source)
    """
    tell :: w -> Writer w ()
    """  #168 (line in Coconut source)
    return Writer(((), w))  #169 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tell)  #165 (line in Coconut source)


if TYPE_CHECKING:  #172 (line in Coconut source)
    _coconut_typevar_W_5 = _coconut.typing.TypeVar("_coconut_typevar_W_5", infer_variance=True)  #172 (line in Coconut source)
    _coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #172 (line in Coconut source)
    @_coconut.typing.overload  #172 (line in Coconut source)
    @_coconut_tco  #172 (line in Coconut source)
    def listen(m: Writer[_coconut_typevar_W_5, _coconut_typevar_A_3]) -> Writer[_coconut_typevar_W_5, (_coconut.typing.Tuple[_coconut_typevar_A_3, _coconut_typevar_W_5])]:  #172 (line in Coconut source)
        """
    listen :: MonadWriter w m => m a -> m (a, w)
    """  #172 (line in Coconut source)

        if _coconut.isinstance(m, Writer):  #178 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(Writer[_coconut_typevar_W_5, _coconut_typevar_A_3], None)), Writer) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(Writer, None)), _coconut.typing.cast(Writer[_coconut_typevar_W_5, _coconut_typevar_A_3], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #178 (line in Coconut source)
            _coconut_case_m_0 = m  #178 (line in Coconut source)
            _coconut_where_a_1, _coconut_where_w_1 = _coconut_case_m_0.runWriter  #179 (line in Coconut source)
            return Writer(((_coconut_where_a_1, _coconut_where_w_1), _coconut_where_w_1))  #178 (line in Coconut source)

        raise _coconut.NotImplementedError  #180 (line in Coconut source)
    @_coconut.typing.overload  #172 (line in Coconut source)
    @_coconut_tco  #172 (line in Coconut source)
    def listen(m: T.Any) -> T.Any:  #172 (line in Coconut source)
        """
    listen :: MonadWriter w m => m a -> m (a, w)
    """  #172 (line in Coconut source)

        if _coconut.isinstance(m, Writer):  #178 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), Writer) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(Writer, None)), _coconut.typing.cast(T.Any, None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #178 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(Writer[_coconut_typevar_W_5, _coconut_typevar_A_3], None)), Writer) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(Writer[_coconut_typevar_W_5, _coconut_typevar_A_3], None)), _coconut.typing.cast(Writer, None))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #178 (line in Coconut source)
            _coconut_case_m_0 = m  #178 (line in Coconut source)
            _coconut_where_a_1, _coconut_where_w_1 = _coconut_case_m_0.runWriter  #179 (line in Coconut source)
            return Writer(((_coconut_where_a_1, _coconut_where_w_1), _coconut_where_w_1))  #178 (line in Coconut source)

        return _class.listen(m)  #180 (line in Coconut source)


    @_coconut_tco  #172 (line in Coconut source)
    def listen(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #172 (line in Coconut source)
        """
    listen :: MonadWriter w m => m a -> m (a, w)
    """  #172 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #172 (line in Coconut source)
else:  #172 (line in Coconut source)
    @_coconut_tco  #172 (line in Coconut source)
    @_coconut_match_params('0 m')  #172 (line in Coconut source)
    def listen(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #172 (line in Coconut source)
        """
    listen :: MonadWriter w m => m a -> m (a, w)
    """  #172 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #172 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #172 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #172 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #172 (line in Coconut source)
        if not _coconut_match_check_1:  #178 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #178 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)):  #178 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #178 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_3, Writer):  #178 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_3  #178 (line in Coconut source)
                    if not _coconut_match_kwargs:  #178 (line in Coconut source)
                        _coconut_match_check_1 = True  #178 (line in Coconut source)
            if _coconut_match_check_1:  #178 (line in Coconut source)
                m = _coconut_match_set_name_m  #178 (line in Coconut source)

                _coconut_where_a_1, _coconut_where_w_1 = m.runWriter  #179 (line in Coconut source)
                return Writer(((_coconut_where_a_1, _coconut_where_w_1), _coconut_where_w_1))  #178 (line in Coconut source)


        if not _coconut_match_check_1:  #180 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #180 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)):  #180 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #180 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_4  #180 (line in Coconut source)
                if not _coconut_match_kwargs:  #180 (line in Coconut source)
                    _coconut_match_check_1 = True  #180 (line in Coconut source)
            if _coconut_match_check_1:  #180 (line in Coconut source)
                m = _coconut_match_set_name_m  #180 (line in Coconut source)

                return _coconut_tail_call_of(_class.listen)(m)  #180 (line in Coconut source)



        if _coconut_match_check_1 is False:  #172 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def listen[W, A]', _coconut_match_args, _coconut_match_kwargs)  #172 (line in Coconut source)




if TYPE_CHECKING:  #183 (line in Coconut source)
    _coconut_typevar_W_6 = _coconut.typing.TypeVar("_coconut_typevar_W_6", infer_variance=True)  #183 (line in Coconut source)
    _coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #183 (line in Coconut source)
    _coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #183 (line in Coconut source)
    @_coconut.typing.overload  #183 (line in Coconut source)
    @_coconut_tco  #183 (line in Coconut source)
    def listens(func: _coconut.typing.Callable[[_coconut_typevar_W_6], _coconut_typevar_B_2], m: Writer[_coconut_typevar_W_6, _coconut_typevar_A_4]) -> Writer[_coconut_typevar_W_6, (_coconut.typing.Tuple[_coconut_typevar_A_4, _coconut_typevar_B_2])]:  #183 (line in Coconut source)
        """
    listens :: MonadWriter w m => (w -> b) -> m a -> m (a, b)
    """  #183 (line in Coconut source)

        if _coconut.isinstance(m, Writer):  #189 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(Writer[_coconut_typevar_W_6, _coconut_typevar_A_4], None)), Writer) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(Writer, None)), _coconut.typing.cast(Writer[_coconut_typevar_W_6, _coconut_typevar_A_4], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #189 (line in Coconut source)
            _coconut_case_m_1 = m  #189 (line in Coconut source)
            _coconut_where_a_2, _coconut_where_w_2 = _coconut_case_m_1.runWriter  #190 (line in Coconut source)
            return Writer(((_coconut_where_a_2, func(_coconut_where_w_2)), _coconut_where_w_2))  #189 (line in Coconut source)

        raise _coconut.NotImplementedError  #191 (line in Coconut source)
    @_coconut.typing.overload  #183 (line in Coconut source)
    @_coconut_tco  #183 (line in Coconut source)
    def listens(func: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> T.Any:  #183 (line in Coconut source)
        """
    listens :: MonadWriter w m => (w -> b) -> m a -> m (a, b)
    """  #183 (line in Coconut source)

        if _coconut.isinstance(m, Writer):  #189 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), Writer) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(Writer, None)), _coconut.typing.cast(T.Any, None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #189 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(Writer[_coconut_typevar_W_6, _coconut_typevar_A_4], None)), Writer) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(Writer[_coconut_typevar_W_6, _coconut_typevar_A_4], None)), _coconut.typing.cast(Writer, None))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #189 (line in Coconut source)
            _coconut_case_m_1 = m  #189 (line in Coconut source)
            _coconut_where_a_2, _coconut_where_w_2 = _coconut_case_m_1.runWriter  #190 (line in Coconut source)
            return Writer(((_coconut_where_a_2, func(_coconut_where_w_2)), _coconut_where_w_2))  #189 (line in Coconut source)

        return _class.listens(func, m)  #191 (line in Coconut source)


    @_coconut_tco  #183 (line in Coconut source)
    def listens(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #183 (line in Coconut source)
        """
    listens :: MonadWriter w m => (w -> b) -> m a -> m (a, b)
    """  #183 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #183 (line in Coconut source)
else:  #183 (line in Coconut source)
    @_coconut_tco  #183 (line in Coconut source)
    @_coconut_match_params('0 func, m')  #183 (line in Coconut source)
    def listens(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #183 (line in Coconut source)
        """
    listens :: MonadWriter w m => (w -> b) -> m a -> m (a, b)
    """  #183 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #183 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #183 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #183 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #183 (line in Coconut source)
        if not _coconut_match_check_2:  #189 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #189 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("m" in _coconut_match_kwargs)):  #189 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #189 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("m")  #189 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_5  #189 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_6, Writer):  #189 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_6  #189 (line in Coconut source)
                    if not _coconut_match_kwargs:  #189 (line in Coconut source)
                        _coconut_match_check_2 = True  #189 (line in Coconut source)
            if _coconut_match_check_2:  #189 (line in Coconut source)
                func = _coconut_match_set_name_func  #189 (line in Coconut source)
                m = _coconut_match_set_name_m  #189 (line in Coconut source)

                _coconut_where_a_2, _coconut_where_w_2 = m.runWriter  #190 (line in Coconut source)
                return Writer(((_coconut_where_a_2, func(_coconut_where_w_2)), _coconut_where_w_2))  #189 (line in Coconut source)


        if not _coconut_match_check_2:  #191 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #191 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("m" in _coconut_match_kwargs)):  #191 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #191 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("m")  #191 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_7  #191 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_8  #191 (line in Coconut source)
                if not _coconut_match_kwargs:  #191 (line in Coconut source)
                    _coconut_match_check_2 = True  #191 (line in Coconut source)
            if _coconut_match_check_2:  #191 (line in Coconut source)
                func = _coconut_match_set_name_func  #191 (line in Coconut source)
                m = _coconut_match_set_name_m  #191 (line in Coconut source)

                return _coconut_tail_call_of(_class.listens)(func, m)  #191 (line in Coconut source)



        if _coconut_match_check_2 is False:  #183 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def listens[W, A, B]', _coconut_match_args, _coconut_match_kwargs)  #183 (line in Coconut source)




if TYPE_CHECKING:  #194 (line in Coconut source)
    _coconut_typevar_W_7 = _coconut.typing.TypeVar("_coconut_typevar_W_7", infer_variance=True)  #194 (line in Coconut source)
    _coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #194 (line in Coconut source)
    @_coconut.typing.overload  #194 (line in Coconut source)
    @_coconut_tco  #194 (line in Coconut source)
    def pass_(m: Writer[_coconut_typevar_W_7, (_coconut.typing.Tuple[_coconut_typevar_A_5, _coconut.typing.Callable[[_coconut_typevar_W_7], _coconut_typevar_W_7]])]) -> Writer[_coconut_typevar_W_7, _coconut_typevar_A_5]:  #194 (line in Coconut source)
        """
    pass :: MonadWriter w m => m (a, w -> w) -> m a
    """  #194 (line in Coconut source)

        if _coconut.isinstance(m, Writer):  #200 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(Writer[_coconut_typevar_W_7, (_coconut.typing.Tuple[_coconut_typevar_A_5, _coconut.typing.Callable[[_coconut_typevar_W_7], _coconut_typevar_W_7]])], None)), Writer) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(Writer, None)), _coconut.typing.cast(Writer[_coconut_typevar_W_7, (_coconut.typing.Tuple[_coconut_typevar_A_5, _coconut.typing.Callable[[_coconut_typevar_W_7], _coconut_typevar_W_7]])], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #200 (line in Coconut source)
            _coconut_case_m_2 = m  #200 (line in Coconut source)
            (_coconut_where_a_3, _coconut_where_f_0), _coconut_where_w_3 = _coconut_case_m_2.runWriter  #201 (line in Coconut source)
            return Writer((_coconut_where_a_3, _coconut_where_f_0(_coconut_where_w_3)))  #200 (line in Coconut source)

        raise _coconut.NotImplementedError  #202 (line in Coconut source)
    @_coconut.typing.overload  #194 (line in Coconut source)
    @_coconut_tco  #194 (line in Coconut source)
    def pass_(m: T.Any) -> T.Any:  #194 (line in Coconut source)
        """
    pass :: MonadWriter w m => m (a, w -> w) -> m a
    """  #194 (line in Coconut source)

        if _coconut.isinstance(m, Writer):  #200 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), Writer) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(Writer, None)), _coconut.typing.cast(T.Any, None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #200 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(Writer[_coconut_typevar_W_7, (_coconut.typing.Tuple[_coconut_typevar_A_5, _coconut.typing.Callable[[_coconut_typevar_W_7], _coconut_typevar_W_7]])], None)), Writer) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(Writer[_coconut_typevar_W_7, (_coconut.typing.Tuple[_coconut_typevar_A_5, _coconut.typing.Callable[[_coconut_typevar_W_7], _coconut_typevar_W_7]])], None)), _coconut.typing.cast(Writer, None))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #200 (line in Coconut source)
            _coconut_case_m_2 = m  #200 (line in Coconut source)
            (_coconut_where_a_3, _coconut_where_f_0), _coconut_where_w_3 = _coconut_case_m_2.runWriter  #201 (line in Coconut source)
            return Writer((_coconut_where_a_3, _coconut_where_f_0(_coconut_where_w_3)))  #200 (line in Coconut source)

        return _class.pass_(m)  #202 (line in Coconut source)


    @_coconut_tco  #194 (line in Coconut source)
    def pass_(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #194 (line in Coconut source)
        """
    pass :: MonadWriter w m => m (a, w -> w) -> m a
    """  #194 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #194 (line in Coconut source)
else:  #194 (line in Coconut source)
    @_coconut_tco  #194 (line in Coconut source)
    @_coconut_match_params('0 m')  #194 (line in Coconut source)
    def pass_(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #194 (line in Coconut source)
        """
    pass :: MonadWriter w m => m (a, w -> w) -> m a
    """  #194 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #194 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #194 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #194 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #194 (line in Coconut source)
        if not _coconut_match_check_3:  #200 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #200 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)):  #200 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #200 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_9, Writer):  #200 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_9  #200 (line in Coconut source)
                    if not _coconut_match_kwargs:  #200 (line in Coconut source)
                        _coconut_match_check_3 = True  #200 (line in Coconut source)
            if _coconut_match_check_3:  #200 (line in Coconut source)
                m = _coconut_match_set_name_m  #200 (line in Coconut source)

                (_coconut_where_a_3, _coconut_where_f_0), _coconut_where_w_3 = m.runWriter  #201 (line in Coconut source)
                return Writer((_coconut_where_a_3, _coconut_where_f_0(_coconut_where_w_3)))  #200 (line in Coconut source)


        if not _coconut_match_check_3:  #202 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #202 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)):  #202 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #202 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_10  #202 (line in Coconut source)
                if not _coconut_match_kwargs:  #202 (line in Coconut source)
                    _coconut_match_check_3 = True  #202 (line in Coconut source)
            if _coconut_match_check_3:  #202 (line in Coconut source)
                m = _coconut_match_set_name_m  #202 (line in Coconut source)

                return _coconut_tail_call_of(_class.pass_)(m)  #202 (line in Coconut source)



        if _coconut_match_check_3 is False:  #194 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def pass_[W, A]', _coconut_match_args, _coconut_match_kwargs)  #194 (line in Coconut source)




_coconut_typevar_W_8 = _coconut.typing.TypeVar("_coconut_typevar_W_8", infer_variance=True)  #205 (line in Coconut source)
_coconut_typevar_V_0 = _coconut.typing.TypeVar("_coconut_typevar_V_0", infer_variance=True)  #205 (line in Coconut source)
_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #205 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #205 (line in Coconut source)

def mapWriter(func: _coconut.typing.Callable[[(_coconut.typing.Tuple[_coconut_typevar_A_6, _coconut_typevar_W_8])], (_coconut.typing.Tuple[_coconut_typevar_B_3, _coconut_typevar_V_0])], m: Writer[_coconut_typevar_W_8, _coconut_typevar_A_6]) -> Writer[_coconut_typevar_V_0, _coconut_typevar_B_3]:  #205 (line in Coconut source)
    """
    mapWriter :: ((a, w) -> (b, w')) -> Writer w a -> Writer w' b
    """  #208 (line in Coconut source)
    return Writer(func(runWriter(m)))  #209 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapWriter)  #205 (line in Coconut source)


if TYPE_CHECKING:  #212 (line in Coconut source)
    _coconut_typevar_W_9 = _coconut.typing.TypeVar("_coconut_typevar_W_9", infer_variance=True)  #212 (line in Coconut source)
    _coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #212 (line in Coconut source)
    @_coconut.typing.overload  #212 (line in Coconut source)
    @_coconut_tco  #212 (line in Coconut source)
    def censor(func: _coconut.typing.Callable[[_coconut_typevar_W_9], _coconut_typevar_W_9], m: Writer[_coconut_typevar_W_9, _coconut_typevar_A_7]) -> Writer[_coconut_typevar_W_9, _coconut_typevar_A_7]:  #212 (line in Coconut source)
        """
    censor :: MonadWriter w m => (w -> w) -> m a -> m a
    """  #212 (line in Coconut source)

        if _coconut.isinstance(m, Writer):  #218 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(Writer[_coconut_typevar_W_9, _coconut_typevar_A_7], None)), Writer) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(Writer, None)), _coconut.typing.cast(Writer[_coconut_typevar_W_9, _coconut_typevar_A_7], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #218 (line in Coconut source)
            _coconut_case_m_3 = m  #218 (line in Coconut source)
            _coconut_where_a_4, _coconut_where_w_4 = _coconut_case_m_3.runWriter  #219 (line in Coconut source)
            return Writer((_coconut_where_a_4, func(_coconut_where_w_4)))  #218 (line in Coconut source)

        raise _coconut.NotImplementedError  #220 (line in Coconut source)
    @_coconut.typing.overload  #212 (line in Coconut source)
    @_coconut_tco  #212 (line in Coconut source)
    def censor(func: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> T.Any:  #212 (line in Coconut source)
        """
    censor :: MonadWriter w m => (w -> w) -> m a -> m a
    """  #212 (line in Coconut source)

        if _coconut.isinstance(m, Writer):  #218 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), Writer) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(Writer, None)), _coconut.typing.cast(T.Any, None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #218 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(Writer[_coconut_typevar_W_9, _coconut_typevar_A_7], None)), Writer) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(Writer[_coconut_typevar_W_9, _coconut_typevar_A_7], None)), _coconut.typing.cast(Writer, None))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #218 (line in Coconut source)
            _coconut_case_m_3 = m  #218 (line in Coconut source)
            _coconut_where_a_4, _coconut_where_w_4 = _coconut_case_m_3.runWriter  #219 (line in Coconut source)
            return Writer((_coconut_where_a_4, func(_coconut_where_w_4)))  #218 (line in Coconut source)

        return _class.censor(func, m)  #220 (line in Coconut source)


    @_coconut_tco  #212 (line in Coconut source)
    def censor(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #212 (line in Coconut source)
        """
    censor :: MonadWriter w m => (w -> w) -> m a -> m a
    """  #212 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #212 (line in Coconut source)
else:  #212 (line in Coconut source)
    @_coconut_tco  #212 (line in Coconut source)
    @_coconut_match_params('0 func, m')  #212 (line in Coconut source)
    def censor(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #212 (line in Coconut source)
        """
    censor :: MonadWriter w m => (w -> w) -> m a -> m a
    """  #212 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #212 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #212 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #212 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #212 (line in Coconut source)
        if not _coconut_match_check_4:  #218 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #218 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("m" in _coconut_match_kwargs)):  #218 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #218 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("m")  #218 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_11  #218 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_12, Writer):  #218 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_12  #218 (line in Coconut source)
                    if not _coconut_match_kwargs:  #218 (line in Coconut source)
                        _coconut_match_check_4 = True  #218 (line in Coconut source)
            if _coconut_match_check_4:  #218 (line in Coconut source)
                func = _coconut_match_set_name_func  #218 (line in Coconut source)
                m = _coconut_match_set_name_m  #218 (line in Coconut source)

                _coconut_where_a_4, _coconut_where_w_4 = m.runWriter  #219 (line in Coconut source)
                return Writer((_coconut_where_a_4, func(_coconut_where_w_4)))  #218 (line in Coconut source)


        if not _coconut_match_check_4:  #220 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #220 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("m" in _coconut_match_kwargs)):  #220 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #220 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("m")  #220 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_13  #220 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_14  #220 (line in Coconut source)
                if not _coconut_match_kwargs:  #220 (line in Coconut source)
                    _coconut_match_check_4 = True  #220 (line in Coconut source)
            if _coconut_match_check_4:  #220 (line in Coconut source)
                func = _coconut_match_set_name_func  #220 (line in Coconut source)
                m = _coconut_match_set_name_m  #220 (line in Coconut source)

                return _coconut_tail_call_of(_class.censor)(func, m)  #220 (line in Coconut source)



        if _coconut_match_check_4 is False:  #212 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def censor[W, A]', _coconut_match_args, _coconut_match_kwargs)  #212 (line in Coconut source)




__all__ = [  #223 (line in Coconut source)
    "Writer",  #224 (line in Coconut source)
    "asWriter",  #225 (line in Coconut source)
    "runWriter",  #226 (line in Coconut source)
    "execWriter",  #227 (line in Coconut source)
    "writer",  #228 (line in Coconut source)
    "tell",  #229 (line in Coconut source)
    "listen",  #230 (line in Coconut source)
    "listens",  #231 (line in Coconut source)
    "pass_",  #232 (line in Coconut source)
    "censor",  #233 (line in Coconut source)
    "mapWriter",  #234 (line in Coconut source)
    "WriterT",  #235 (line in Coconut source)
    "runWriterT",  #236 (line in Coconut source)
    "execWriterT",  #237 (line in Coconut source)
    "mapWriterT",  #238 (line in Coconut source)
    "writerT"]  #239 (line in Coconut source)
