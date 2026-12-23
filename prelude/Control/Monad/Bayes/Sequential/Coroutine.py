#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x65834186

# Compiled with Coconut version 3.4.0-post_dev36
# This file was compiled from ../../../../../prelude-source/Control/Monad/Bayes/Sequential/Coroutine.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Monad.Bayes.Sequential.Coroutine: a model that stops after each of its
factors, so that something can be done with it there, such as resampling.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev36', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__))))))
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #6 (line in Coconut source)

from prelude.base.types import Either  #8 (line in Coconut source)
from prelude.base.types import Left  #8 (line in Coconut source)
from prelude.base.types import Right  #8 (line in Coconut source)
from prelude.base.types import either  #8 (line in Coconut source)
from prelude.Control.Monad.Bayes.Class import score  #9 (line in Coconut source)
from prelude.Control.Monad.Bayes.Internal import At  #10 (line in Coconut source)
from prelude.Control.Monad.Bayes.Internal import Done  #10 (line in Coconut source)
from prelude.Control.Monad.Bayes.Internal import Measure  #10 (line in Coconut source)
from prelude.Control.Monad.Bayes.Internal import Score  #10 (line in Coconut source)
from prelude.Control.Monad.Bayes.Internal import Step  #10 (line in Coconut source)
from prelude.Control.Monad.Bayes.Internal import again  #10 (line in Coconut source)
from prelude.Control.Monad.Bayes.Internal import remaining  #10 (line in Coconut source)
from prelude.Control.Monad.Bayes.Internal import resume  #10 (line in Coconut source)
from prelude.Control.Monad.Bayes.Internal import start  #10 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #13 (line in Coconut source)
if TYPE_CHECKING:  #13 (line in Coconut source)
    class _coconut_data_fields_SequentialT(_coconut.typing.Tuple['T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #13 (line in Coconut source)
        __match_args__ = ('resume',)  #13 (line in Coconut source)
        def __new__(cls, resume: 'T.Any') -> 'SequentialT[_coconut.typing.Any]':  #13 (line in Coconut source)
            raise _coconut.NotImplementedError()  #13 (line in Coconut source)
        @_coconut.property  #13 (line in Coconut source)
        def resume(self) -> 'T.Any':  #13 (line in Coconut source)
            raise _coconut.NotImplementedError()  #13 (line in Coconut source)
else:  #13 (line in Coconut source)
    class _coconut_data_fields_SequentialT(_coconut.typing.NamedTuple("SequentialT", [("resume", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #13 (line in Coconut source)
        __slots__ = ()  #13 (line in Coconut source)
class SequentialT(_coconut_data_fields_SequentialT[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #13 (line in Coconut source)
    """
    newtype SequentialT m a = SequentialT { runSequentialT :: Coroutine (Await ()) m a }
    -- a model's first part, as an action of some monad like PopulationT, which
    --  gives either the rest of the model or its result
    """  #18 (line in Coconut source)
    __slots__ = ()  #13 (line in Coconut source)
    _coconut_is_data = True  #13 (line in Coconut source)
    __match_args__ = ('resume',)  #13 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #13 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #13 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #13 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #13 (line in Coconut source)
    def __eq__(self, other):  #13 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #13 (line in Coconut source)
    def __hash__(self):  #13 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #13 (line in Coconut source)
    if not TYPE_CHECKING:  #13 (line in Coconut source)
        resume: T.Any  #13 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #13 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #13 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #13 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #13 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (resume,) = _coconut.data_field_getters(1)  #13 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #13 (line in Coconut source)

    def __repr__(self) -> str:  #19 (line in Coconut source)
        return "<SequentialT>"  #19 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('resume',))  #19 (line in Coconut source)

@_coconut_tco  #22 (line in Coconut source)
def _until_score(step: Step) -> Measure[Either[Measure[T.Any], T.Any]]:  #22 (line in Coconut source)
    _coconut_case_match_to_0 = step  #23 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #24 (line in Coconut source)
    if TYPE_CHECKING:  #24 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #24 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_sentinel  #24 (line in Coconut source)
        x = _coconut_sentinel  #24 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Done):  #24 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Done, 'Done', 1)  # type: _coconut_matched_fields  #24 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #24 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_0[0]  #24 (line in Coconut source)
            _coconut_case_match_check_0 = True  #24 (line in Coconut source)
    if _coconut_case_match_check_0:  #24 (line in Coconut source)
        x = _coconut_match_set_name_x  #24 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #24 (line in Coconut source)
        return _coconut_tail_call_of(Measure.__pure__)(Right(x))  #25 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #26 (line in Coconut source)
        if TYPE_CHECKING:  #26 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #26 (line in Coconut source)
            _coconut_match_set_name_w = _coconut_sentinel  #26 (line in Coconut source)
            _coconut_match_set_name_conts = _coconut_sentinel  #26 (line in Coconut source)
            w = _coconut_sentinel  #26 (line in Coconut source)
            conts = _coconut_sentinel  #26 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, At):  #26 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, At, 'At', 2)  # type: _coconut_matched_fields  #26 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #26 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_temp_1[0]  #26 (line in Coconut source)
                _coconut_match_set_name_conts = _coconut_match_temp_1[1]  #26 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, Score):  #26 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, Score, 'Score', 1)  # type: _coconut_matched_fields  #26 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #26 (line in Coconut source)
                        _coconut_match_set_name_w = _coconut_match_temp_3[0]  #26 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #26 (line in Coconut source)
        if _coconut_case_match_check_0:  #26 (line in Coconut source)
            w = _coconut_match_set_name_w  #26 (line in Coconut source)
            conts = _coconut_match_set_name_conts  #26 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #26 (line in Coconut source)
            return _coconut_tail_call_of(Measure(Score(w)).__fmap__)(lambda _: Left(remaining(resume((), conts))))  #27 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #28 (line in Coconut source)
        if TYPE_CHECKING:  #28 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #28 (line in Coconut source)
            _coconut_match_set_name_instruction = _coconut_sentinel  #28 (line in Coconut source)
            _coconut_match_set_name_conts = _coconut_sentinel  #28 (line in Coconut source)
            instruction = _coconut_sentinel  #28 (line in Coconut source)
            conts = _coconut_sentinel  #28 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, At):  #28 (line in Coconut source)
            _coconut_match_temp_4 = _coconut_match_fields(_coconut_case_match_to_0, At, 'At', 2)  # type: _coconut_matched_fields  #28 (line in Coconut source)
            if _coconut_match_temp_4 is not None:  #28 (line in Coconut source)
                _coconut_match_set_name_instruction = _coconut_match_temp_4[0]  #28 (line in Coconut source)
                _coconut_match_set_name_conts = _coconut_match_temp_4[1]  #28 (line in Coconut source)
                _coconut_case_match_check_0 = True  #28 (line in Coconut source)
        if _coconut_case_match_check_0:  #28 (line in Coconut source)
            instruction = _coconut_match_set_name_instruction  #28 (line in Coconut source)
            conts = _coconut_match_set_name_conts  #28 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #28 (line in Coconut source)
            return _coconut_tail_call_of(again)(instruction, conts, _until_score)  #29 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #23 (line in Coconut source)
        if TYPE_CHECKING:  #23 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #23 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Done, 1)[0] or Done) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(At, 2)[0] or At):  #23 (line in Coconut source)
                _coconut.match_already_handled()  #23 (line in Coconut source)
            else:  #23 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #23 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #23 (line in Coconut source)
            try: assert not _coconut.isinstance(step, (_coconut.unhandled_data_type(Done, 1)[0] or Done, _coconut.unhandled_data_type(At, 2)[0] or At))  #23 (line in Coconut source)
            finally: pass  #23 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_until_score)  #22 (line in Coconut source)


if TYPE_CHECKING:  #32 (line in Coconut source)
    _coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #32 (line in Coconut source)
    def sequential(m: _coconut.typing.Union[Measure[_coconut_typevar_A_1], SequentialT[_coconut_typevar_A_1]]) -> SequentialT[_coconut_typevar_A_1]:  #32 (line in Coconut source)
        """A model as one that stops after its factors."""  #32 (line in Coconut source)

        if _coconut.isinstance(m, SequentialT):  #35 (line in Coconut source)
            _coconut_case_m_0 = m  #35 (line in Coconut source)
            return _coconut_case_m_0  #35 (line in Coconut source)
        return SequentialT(_until_score(start(m)))  #36 (line in Coconut source)


#: suspend :: Monad m => SequentialT m () -- a place to stop in a model, that isn't a factor
else:  #32 (line in Coconut source)
    @_coconut_match_params('0 m')  #32 (line in Coconut source)
    def sequential(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #32 (line in Coconut source)
        """A model as one that stops after its factors."""  #32 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #32 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #32 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #32 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #32 (line in Coconut source)
        if not _coconut_match_check_0:  #35 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #35 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)):  #35 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #35 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_5, SequentialT):  #35 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_5  #35 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_temp_5 if _coconut_type(_coconut_match_temp_5) is SequentialT and _coconut.len(_coconut_match_temp_5) == 1 else _coconut_match_data_fields(_coconut_match_temp_5, SequentialT, 'SequentialT', 1)  #35 (line in Coconut source)
                    if _coconut_match_temp_6 is not None:  #35 (line in Coconut source)
                        if not _coconut_match_kwargs:  #35 (line in Coconut source)
                            _coconut_match_check_0 = True  #35 (line in Coconut source)
            if _coconut_match_check_0:  #35 (line in Coconut source)
                m = _coconut_match_set_name_m  #35 (line in Coconut source)

                return m  #35 (line in Coconut source)

        if not _coconut_match_check_0:  #36 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #36 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)):  #36 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #36 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_7  #36 (line in Coconut source)
                if not _coconut_match_kwargs:  #36 (line in Coconut source)
                    _coconut_match_check_0 = True  #36 (line in Coconut source)
            if _coconut_match_check_0:  #36 (line in Coconut source)
                m = _coconut_match_set_name_m  #36 (line in Coconut source)

                return SequentialT(_until_score(start(m)))  #36 (line in Coconut source)




        if _coconut_match_check_0 is False:  #32 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def sequential[A]:', _coconut_match_args, _coconut_match_kwargs)  #32 (line in Coconut source)




suspend: Measure[T.Any] = score(1)  #40 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #40 (line in Coconut source)


@_coconut_tco  #43 (line in Coconut source)
def finish(m: _coconut.typing.Union[Measure[T.Any], SequentialT[T.Any]]) -> T.Any:  #43 (line in Coconut source)
    """
    finish :: Monad m => SequentialT m a -> m a
    -- does all of what's left without stopping
    """  #47 (line in Coconut source)
    return _coconut_tail_call_of(sequential(m).resume.__bind__)(_coconut_partial(either, ident, Measure.__pure__))  #48 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(finish)  #43 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #51 (line in Coconut source)

def advance(m: _coconut.typing.Union[Measure[_coconut_typevar_A_2], SequentialT[_coconut_typevar_A_2]]) -> SequentialT[_coconut_typevar_A_2]:  #51 (line in Coconut source)
    """
    advance :: Monad m => SequentialT m a -> SequentialT m a
    -- goes on to the next stop
    """  #55 (line in Coconut source)
    return SequentialT(  #56 (line in Coconut source)
        sequential(m).resume.__bind__(_coconut_lambda_partial(either, lambda rest: sequential(rest).resume, lambda x: Measure.__pure__(Right(x)))))  #57 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(advance)  #51 (line in Coconut source)


@_coconut_tco  #61 (line in Coconut source)
def finished(m: _coconut.typing.Union[Measure[T.Any], SequentialT[T.Any]]) -> T.Any:  #61 (line in Coconut source)
    """
    finished :: Monad m => SequentialT m a -> m Bool
    -- whether there are no more stops
    """  #65 (line in Coconut source)
    return _coconut_tail_call_of(sequential(m).resume.__fmap__)(_coconut_partial(either, const(False), const(True)))  #66 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(finished)  #61 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #69 (line in Coconut source)

def hoistFirst(func: _coconut.typing.Callable[[T.Any], T.Any], m: _coconut.typing.Union[Measure[_coconut_typevar_A_3], SequentialT[_coconut_typevar_A_3]]) -> SequentialT[_coconut_typevar_A_3]:  #69 (line in Coconut source)
    """
    hoistFirst :: (forall x. m x -> m x) -> SequentialT m a -> SequentialT m a
    -- changes what's before the next stop
    """  #73 (line in Coconut source)
    return SequentialT(func(sequential(m).resume))  #74 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hoistFirst)  #69 (line in Coconut source)


@_coconut_tco  #77 (line in Coconut source)
def sequentially(func: _coconut.typing.Callable[[T.Any], T.Any], n: int, m: _coconut.typing.Union[Measure[T.Any], SequentialT[T.Any]]) -> T.Any:  #77 (line in Coconut source)
    """
    sequentially :: Monad m => (forall x. m x -> m x) -> Int -> SequentialT m a -> m a
    -- does func to the model at each of its first n stops
    """  #81 (line in Coconut source)
    return _coconut_tail_call_of(finish)(reduce(lambda so_far, _: advance(hoistFirst(func, so_far)), range(n), sequential(m)))  #82 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sequentially)  #77 (line in Coconut source)


sis = sequentially  #85 (line in Coconut source)


__all__ = [  #88 (line in Coconut source)
    "SequentialT",  #89 (line in Coconut source)
    "sequential",  #90 (line in Coconut source)
    "suspend",  #91 (line in Coconut source)
    "finish",  #92 (line in Coconut source)
    "advance",  #93 (line in Coconut source)
    "finished",  #94 (line in Coconut source)
    "hoistFirst",  #95 (line in Coconut source)
    "sequentially",  #96 (line in Coconut source)
    "sis"]  #97 (line in Coconut source)
