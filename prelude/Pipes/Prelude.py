#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xc28a4883

# Compiled with Coconut version 3.4.0-post_dev6
# This file was compiled from ../../prelude-source/Pipes/Prelude.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Pipes.Prelude: ready-made producers, pipes, consumers, and folds for Pipes.
Most of its names are also list functions, so import it qualified:

    import prelude.Pipes.Prelude as P

    P.sum(each(range(10)) >-> P.filter(even) >-> P.map((.*2)))

The folds run a producer in its inner monad, so they return an action
(pure(x) if the producer has no effects; P.toList is for that case).
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev6', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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



if TYPE_CHECKING:  #13 (line in Coconut source)
    import typing as T  #13 (line in Coconut source)
else:  #13 (line in Coconut source)
    try:  #13 (line in Coconut source)
        T = _coconut.typing  #13 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #13 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #13 (line in Coconut source)

from prelude.base.types import Unit  #15 (line in Coconut source)
from prelude.base.types import Maybe  #15 (line in Coconut source)
from prelude.base.types import Just  #15 (line in Coconut source)
from prelude.base.types import nothing  #15 (line in Coconut source)
from prelude.base.types import Either  #15 (line in Coconut source)
from prelude.base.types import Left  #15 (line in Coconut source)
from prelude.base.types import Right  #15 (line in Coconut source)
from prelude.base.classes import pure  #16 (line in Coconut source)
from prelude.base.classes import bind  #16 (line in Coconut source)
from prelude.base.classes import fmap  #16 (line in Coconut source)
from prelude.base.classes import liftIO  #16 (line in Coconut source)
from prelude.base.classes import Pure  #16 (line in Coconut source)
from prelude.base.show import show as _show  #17 (line in Coconut source)
from prelude.base.do_notation import do  #18 (line in Coconut source)
from prelude.base.io import putStrLn  #19 (line in Coconut source)
from prelude.Control.Monad import forever  #20 (line in Coconut source)
from prelude.System.IO import Handle  #21 (line in Coconut source)
from prelude.System.IO import hGetLine  #21 (line in Coconut source)
from prelude.System.IO import hIsEOF  #21 (line in Coconut source)
from prelude.System.IO import hPutStrLn  #21 (line in Coconut source)
from prelude.System.IO import stdin  #21 (line in Coconut source)
from prelude.Text.Read import readMaybe  #22 (line in Coconut source)
from prelude.Pipes import Producer  #23 (line in Coconut source)
from prelude.Pipes import Consumer  #23 (line in Coconut source)
from prelude.Pipes import Pipe  #23 (line in Coconut source)
from prelude.Pipes import runEffect  #23 (line in Coconut source)
from prelude.Pipes import Finished  #23 (line in Coconut source)
from prelude.Pipes import Awaited  #23 (line in Coconut source)
from prelude.Pipes import Yielded  #23 (line in Coconut source)
from prelude.Pipes import step  #23 (line in Coconut source)
from prelude.Pipes import yield_  #23 (line in Coconut source)
from prelude.Pipes import await_  #23 (line in Coconut source)
from prelude.Pipes import each  #23 (line in Coconut source)
from prelude.Pipes import cat  #23 (line in Coconut source)
from prelude.Pipes import connect  #23 (line in Coconut source)
from prelude.Pipes import _Return  #23 (line in Coconut source)
from prelude.Pipes import _Action  #23 (line in Coconut source)
from prelude.Pipes import _next  #23 (line in Coconut source)
from prelude.Pipes import _Under  #23 (line in Coconut source)
from prelude.Pipes import _Fold  #23 (line in Coconut source)
from prelude.Pipes import _FoldM  #23 (line in Coconut source)


@_coconut_tco  #46 (line in Coconut source)
def _forEach(body: _coconut.typing.Callable[[T.Any], T.Any]) -> Pipe[T.Any, T.Any, T.Never]:  #46 (line in Coconut source)
# for_(cat, body), but without a yield and an await in between
    return _coconut_tail_call_of(forever)((bind)(await_, body))  #48 (line in Coconut source)


# Producers:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_forEach)  #46 (line in Coconut source)


@_coconut_tco  #54 (line in Coconut source)
def repeatM(m: T.Any) -> Producer[T.Any, T.Never]:  #54 (line in Coconut source)
    """
    repeatM :: Monad m => m a -> Producer' a m r
    -- runs m again and again, yielding each result
    """  #58 (line in Coconut source)
    return _coconut_tail_call_of(forever)((bind)(_Action(m), yield_))  #59 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(repeatM)  #54 (line in Coconut source)


@_coconut_tco  #62 (line in Coconut source)
def replicateM(n: int, m: T.Any) -> Producer[T.Any, Unit]:  #62 (line in Coconut source)
    """
    replicateM :: Monad m => Int -> m a -> Producer' a m ()
    """  #65 (line in Coconut source)
    return _coconut_tail_call_of(connect)(repeatM(m), take(n))  #66 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(replicateM)  #62 (line in Coconut source)


@do  #69 (line in Coconut source)
async def unfoldr(func: _coconut.typing.Callable[[T.Any], T.Any], s: T.Any) -> Producer[T.Any, T.Any]:  #70 (line in Coconut source)
    """
    unfoldr :: Monad m => (s -> m (Either r (a, s))) -> s -> Producer a m r
    """  #73 (line in Coconut source)
    res: Either[T.Any, (_coconut.typing.Tuple[T.Any, T.Any])] = await _Action(func(s))  #74 (line in Coconut source)
    _coconut_case_match_to_0 = res  #75 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #76 (line in Coconut source)
    if TYPE_CHECKING:  #76 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #76 (line in Coconut source)
        _coconut_match_temp_0 = False  # type: _coconut.bool  #76 (line in Coconut source)
        r = _coconut_sentinel  #76 (line in Coconut source)
    _coconut_match_temp_1 = Left  #76 (line in Coconut source)
    if (TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_0, _coconut_match_temp_1)):  #76 (line in Coconut source)
        _coconut_match_temp_2 = _coconut.getattr(_coconut_match_temp_1, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_1)  #76 (line in Coconut source)
        _coconut_case_match_check_0 = True  #76 (line in Coconut source)
    if _coconut_case_match_check_0:  #76 (line in Coconut source)
        _coconut_case_match_check_0 = False  #76 (line in Coconut source)
        if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #76 (line in Coconut source)
            _coconut_match_set_name_r = _coconut_sentinel  #76 (line in Coconut source)
            if _coconut_match_temp_2:  #76 (line in Coconut source)
                if TYPE_CHECKING:  #76 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_case_match_to_0  #76 (line in Coconut source)
                else:  #76 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_tuple_getitem(_coconut_case_match_to_0, _coconut_all_fields)  #76 (line in Coconut source)
                if _coconut.len(_coconut_match_temp_3) >= 1:  #76 (line in Coconut source)
                    _coconut_match_set_name_r = _coconut_match_temp_3[0]  #76 (line in Coconut source)
                    _coconut_match_temp_4 = (_coconut.len(_coconut_match_temp_3) <= 1 if _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_3) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {}) and _coconut_match_temp_3[i] == _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_0, "__match_args__") else _coconut.len(_coconut_match_temp_3) == 1  #76 (line in Coconut source)
                    if _coconut_match_temp_4:  #76 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #76 (line in Coconut source)
            if _coconut_case_match_check_0:  #76 (line in Coconut source)
                if _coconut_match_set_name_r is not _coconut_sentinel:  #76 (line in Coconut source)
                    r = _coconut_match_set_name_r  #76 (line in Coconut source)

        if not _coconut_case_match_check_0:  #76 (line in Coconut source)
            if not _coconut_match_temp_2:  #76 (line in Coconut source)
                if TYPE_CHECKING:  #76 (line in Coconut source)
                    assert _coconut.isinstance(_coconut_case_match_to_0, Left)  #76 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_self_match(Left, _coconut_case_match_to_0)  #76 (line in Coconut source)
                else:  #76 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_self_match(Left, _coconut_case_match_to_0)  #76 (line in Coconut source)
                _coconut_case_match_check_0 = True  #76 (line in Coconut source)
            if _coconut_case_match_check_0:  #76 (line in Coconut source)
                _coconut_case_match_check_0 = False  #76 (line in Coconut source)
                if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #76 (line in Coconut source)
                    _coconut_match_set_name_r = _coconut_sentinel  #76 (line in Coconut source)
                    if _coconut_match_temp_0:  #76 (line in Coconut source)
                        _coconut_match_set_name_r = _coconut_case_match_to_0  #76 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #76 (line in Coconut source)
                    if _coconut_case_match_check_0:  #76 (line in Coconut source)
                        if _coconut_match_set_name_r is not _coconut_sentinel:  #76 (line in Coconut source)
                            r = _coconut_match_set_name_r  #76 (line in Coconut source)

                if not _coconut_case_match_check_0:  #76 (line in Coconut source)
                    _coconut_match_set_name_r = _coconut_sentinel  #76 (line in Coconut source)
                    if not _coconut_match_temp_0:  #76 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut.getattr(Left, '__match_args__', ())  # type: _coconut.typing.Any  #76 (line in Coconut source)
                        if _coconut_type(_coconut_match_temp_5) is not _coconut.tuple:  #76 (line in Coconut source)
                            raise _coconut.TypeError("Left.__match_args__ must be a tuple")  #76 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_5) < 1:  #76 (line in Coconut source)
                            raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Left' only supports %s)" % (_coconut.len(_coconut_match_temp_5),))  #76 (line in Coconut source)
                        _coconut_match_temp_6 = _coconut.getattr(_coconut_case_match_to_0, _coconut_match_temp_5[0], _coconut_sentinel)  #76 (line in Coconut source)
                        if _coconut_match_temp_6 is not _coconut_sentinel:  #76 (line in Coconut source)
                            _coconut_match_set_name_r = _coconut_match_temp_6  #76 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #76 (line in Coconut source)
                    if _coconut_case_match_check_0:  #76 (line in Coconut source)
                        if _coconut_match_set_name_r is not _coconut_sentinel:  #76 (line in Coconut source)
                            r = _coconut_match_set_name_r  #76 (line in Coconut source)




    if _coconut_case_match_check_0 is True:  #76 (line in Coconut source)
        return _Return(r)  #77 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #78 (line in Coconut source)
        if TYPE_CHECKING:  #78 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #78 (line in Coconut source)
            _coconut_match_temp_7 = False  # type: _coconut.bool  #78 (line in Coconut source)
            more = _coconut_sentinel  #78 (line in Coconut source)
        _coconut_match_temp_8 = Right  #78 (line in Coconut source)
        if (TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_0, _coconut_match_temp_8)):  #78 (line in Coconut source)
            _coconut_match_temp_9 = _coconut.getattr(_coconut_match_temp_8, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_8)  #78 (line in Coconut source)
            _coconut_case_match_check_0 = True  #78 (line in Coconut source)
        if _coconut_case_match_check_0:  #78 (line in Coconut source)
            _coconut_case_match_check_0 = False  #78 (line in Coconut source)
            if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #78 (line in Coconut source)
                _coconut_match_set_name_more = _coconut_sentinel  #78 (line in Coconut source)
                if _coconut_match_temp_9:  #78 (line in Coconut source)
                    if TYPE_CHECKING:  #78 (line in Coconut source)
                        _coconut_match_temp_10 = _coconut_case_match_to_0  #78 (line in Coconut source)
                    else:  #78 (line in Coconut source)
                        _coconut_match_temp_10 = _coconut_tuple_getitem(_coconut_case_match_to_0, _coconut_all_fields)  #78 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_10) >= 1:  #78 (line in Coconut source)
                        _coconut_match_set_name_more = _coconut_match_temp_10[0]  #78 (line in Coconut source)
                        _coconut_match_temp_11 = (_coconut.len(_coconut_match_temp_10) <= 1 if _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_10) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {}) and _coconut_match_temp_10[i] == _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_0, "__match_args__") else _coconut.len(_coconut_match_temp_10) == 1  #78 (line in Coconut source)
                        if _coconut_match_temp_11:  #78 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #78 (line in Coconut source)
                if _coconut_case_match_check_0:  #78 (line in Coconut source)
                    if _coconut_match_set_name_more is not _coconut_sentinel:  #78 (line in Coconut source)
                        more = _coconut_match_set_name_more  #78 (line in Coconut source)

            if not _coconut_case_match_check_0:  #78 (line in Coconut source)
                if not _coconut_match_temp_9:  #78 (line in Coconut source)
                    if TYPE_CHECKING:  #78 (line in Coconut source)
                        assert _coconut.isinstance(_coconut_case_match_to_0, Right)  #78 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_self_match(Right, _coconut_case_match_to_0)  #78 (line in Coconut source)
                    else:  #78 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_self_match(Right, _coconut_case_match_to_0)  #78 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #78 (line in Coconut source)
                if _coconut_case_match_check_0:  #78 (line in Coconut source)
                    _coconut_case_match_check_0 = False  #78 (line in Coconut source)
                    if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #78 (line in Coconut source)
                        _coconut_match_set_name_more = _coconut_sentinel  #78 (line in Coconut source)
                        if _coconut_match_temp_7:  #78 (line in Coconut source)
                            _coconut_match_set_name_more = _coconut_case_match_to_0  #78 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #78 (line in Coconut source)
                        if _coconut_case_match_check_0:  #78 (line in Coconut source)
                            if _coconut_match_set_name_more is not _coconut_sentinel:  #78 (line in Coconut source)
                                more = _coconut_match_set_name_more  #78 (line in Coconut source)

                    if not _coconut_case_match_check_0:  #78 (line in Coconut source)
                        _coconut_match_set_name_more = _coconut_sentinel  #78 (line in Coconut source)
                        if not _coconut_match_temp_7:  #78 (line in Coconut source)
                            _coconut_match_temp_12 = _coconut.getattr(Right, '__match_args__', ())  # type: _coconut.typing.Any  #78 (line in Coconut source)
                            if _coconut_type(_coconut_match_temp_12) is not _coconut.tuple:  #78 (line in Coconut source)
                                raise _coconut.TypeError("Right.__match_args__ must be a tuple")  #78 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_12) < 1:  #78 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Right' only supports %s)" % (_coconut.len(_coconut_match_temp_12),))  #78 (line in Coconut source)
                            _coconut_match_temp_13 = _coconut.getattr(_coconut_case_match_to_0, _coconut_match_temp_12[0], _coconut_sentinel)  #78 (line in Coconut source)
                            if _coconut_match_temp_13 is not _coconut_sentinel:  #78 (line in Coconut source)
                                _coconut_match_set_name_more = _coconut_match_temp_13  #78 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #78 (line in Coconut source)
                        if _coconut_case_match_check_0:  #78 (line in Coconut source)
                            if _coconut_match_set_name_more is not _coconut_sentinel:  #78 (line in Coconut source)
                                more = _coconut_match_set_name_more  #78 (line in Coconut source)




        if _coconut_case_match_check_0 is True:  #78 (line in Coconut source)
            x, new_s = more  #79 (line in Coconut source)
            await yield_(x)  #80 (line in Coconut source)
            return unfoldr(func, new_s)  #81 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #75 (line in Coconut source)
        if TYPE_CHECKING:  #75 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #75 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Left):  #75 (line in Coconut source)
                _coconut.match_already_handled()  #75 (line in Coconut source)
            elif _coconut.isinstance(_coconut_case_match_to_0, Right):  #75 (line in Coconut source)
                _coconut.match_already_handled()  #75 (line in Coconut source)
            else:  #75 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #75 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #75 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unfoldr)  #69 (line in Coconut source)


@do  #84 (line in Coconut source)
async def fromHandle(handle: Handle) -> Producer[str, Unit]:  #85 (line in Coconut source)
    """
    fromHandle :: MonadIO m => Handle -> Producer' String m ()
    -- the handle's lines, without their newlines, until its end
    """  #89 (line in Coconut source)
    if await _Action(liftIO(hIsEOF(handle))):  #90 (line in Coconut source)
        return _Return(())  #91 (line in Coconut source)
    await yield_(await _Action(liftIO(hGetLine(handle))))  #92 (line in Coconut source)
    return fromHandle(handle)  #93 (line in Coconut source)


#: stdinLn :: MonadIO m => Producer' String m ()

if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromHandle)  #84 (line in Coconut source)


stdinLn: Producer[str, Unit] = (bind)(_Return(()), (lambda _: fromHandle(stdin)))  #97 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #97 (line in Coconut source)


#: readLn :: (MonadIO m, Read a) => Producer' a m ()
readLn: Producer[T.Any, Unit] = (bind)(_Return(()), (lambda _: connect(stdinLn, read)))  #101 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #101 (line in Coconut source)


# Consumers:


@_coconut_tco  #107 (line in Coconut source)
def mapM_(func: _coconut.typing.Callable[[T.Any], T.Any]) -> Consumer[T.Any, T.Never]:  #107 (line in Coconut source)
    """
    mapM_ :: Monad m => (a -> m ()) -> Consumer' a m r
    """  #110 (line in Coconut source)
    return _coconut_tail_call_of(_forEach)(lambda x: _Action(func(x)))  #111 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapM_)  #107 (line in Coconut source)


@_coconut_tco  #114 (line in Coconut source)
def toHandle(handle: Handle) -> Consumer[str, T.Never]:  #114 (line in Coconut source)
    """
    toHandle :: MonadIO m => Handle -> Consumer' String m r
    """  #117 (line in Coconut source)
    return _coconut_tail_call_of(_forEach)(lambda line: _Action(liftIO(hPutStrLn(handle, line))))  #118 (line in Coconut source)


#: stdoutLn :: MonadIO m => Consumer' String m r
if not TYPE_CHECKING: _coconut_lazy_annotate_def(toHandle)  #114 (line in Coconut source)


stdoutLn: Consumer[str, T.Never] = _forEach(lambda line: _Action(liftIO(putStrLn(line))))  #122 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #122 (line in Coconut source)


#: print :: (MonadIO m, Show a) => Consumer' a m r
print: Consumer[T.Any, T.Never] = _forEach(lambda x: _Action(liftIO(putStrLn(_show(x)))))  #126 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #126 (line in Coconut source)


#: drain :: Functor m => Consumer' a m r
drain: Consumer[T.Any, T.Never] = _forEach(lambda _: _Return(()))  #130 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #130 (line in Coconut source)


# Pipes:


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #136 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #136 (line in Coconut source)

@_coconut_tco  #136 (line in Coconut source)
def map(func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_0]) -> Pipe[_coconut_typevar_A_0, _coconut_typevar_B_0, T.Never]:  #136 (line in Coconut source)
    """
    map :: Functor m => (a -> b) -> Pipe a b m r
    """  #139 (line in Coconut source)
    return _coconut_tail_call_of(_forEach)(_coconut_base_compose(func, (yield_, 0, False)))  #140 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(map)  #136 (line in Coconut source)


@_coconut_tco  #143 (line in Coconut source)
def mapM(func: _coconut.typing.Callable[[T.Any], T.Any]) -> Pipe[T.Any, T.Any, T.Never]:  #143 (line in Coconut source)
    """
    mapM :: Monad m => (a -> m b) -> Pipe a b m r
    """  #146 (line in Coconut source)
    return _coconut_tail_call_of(_forEach)(lambda x: (bind)(_Action(func(x)), yield_))  #147 (line in Coconut source)


#: sequence :: Monad m => Pipe (m a) a m r
if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapM)  #143 (line in Coconut source)


sequence: Pipe[T.Any, T.Any, T.Never] = mapM(ident)  #151 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #151 (line in Coconut source)


@_coconut_tco  #154 (line in Coconut source)
def wither(func: _coconut.typing.Callable[[T.Any], T.Any]) -> Pipe[T.Any, T.Any, T.Never]:  #154 (line in Coconut source)
    """
    wither :: Monad m => (a -> m (Maybe b)) -> Pipe a b m r
    """  #157 (line in Coconut source)
    return _coconut_tail_call_of(_forEach)(lambda x: (bind)(_Action(func(x)), each))  #158 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(wither)  #154 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #161 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #161 (line in Coconut source)

@_coconut_tco  #161 (line in Coconut source)
def mapMaybe(func: _coconut.typing.Callable[[_coconut_typevar_A_1], Maybe[_coconut_typevar_B_1]]) -> Pipe[_coconut_typevar_A_1, _coconut_typevar_B_1, T.Never]:  #161 (line in Coconut source)
    """
    mapMaybe :: Functor m => (a -> Maybe b) -> Pipe a b m r
    """  #164 (line in Coconut source)
    return _coconut_tail_call_of(_forEach)(_coconut_base_compose(func, (each, 0, False)))  #165 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapMaybe)  #161 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #168 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #168 (line in Coconut source)

@_coconut_tco  #168 (line in Coconut source)
def mapFoldable(func: _coconut.typing.Callable[[_coconut_typevar_A_2], _coconut.typing.Iterable[_coconut_typevar_B_2]]) -> Pipe[_coconut_typevar_A_2, _coconut_typevar_B_2, T.Never]:  #168 (line in Coconut source)
    """
    mapFoldable :: (Functor m, Foldable t) => (a -> t b) -> Pipe a b m r
    """  #171 (line in Coconut source)
    return _coconut_tail_call_of(_forEach)(_coconut_base_compose(func, (each, 0, False)))  #172 (line in Coconut source)


#: concat :: (Functor m, Foldable f) => Pipe (f a) a m r
if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapFoldable)  #168 (line in Coconut source)


concat: Pipe[_coconut.typing.Iterable[T.Any], T.Any, T.Never] = _forEach(each)  #176 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #176 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #179 (line in Coconut source)

@_coconut_tco  #179 (line in Coconut source)
def filter(pred: _coconut.typing.Callable[[_coconut_typevar_A_3], T.Any]) -> Pipe[_coconut_typevar_A_3, _coconut_typevar_A_3, T.Never]:  #179 (line in Coconut source)
    """
    filter :: Functor m => (a -> Bool) -> Pipe a a m r
    """  #182 (line in Coconut source)
    return _coconut_tail_call_of(_forEach)(lambda x: yield_(x) if pred(x) else _Return(()))  #183 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(filter)  #179 (line in Coconut source)


@_coconut_tco  #186 (line in Coconut source)
def filterM(pred: _coconut.typing.Callable[[T.Any], T.Any]) -> Pipe[T.Any, T.Any, T.Never]:  #186 (line in Coconut source)
    """
    filterM :: Monad m => (a -> m Bool) -> Pipe a a m r
    """  #189 (line in Coconut source)
    return _coconut_tail_call_of(_forEach)(lambda x: (bind)(_Action(pred(x)), (lambda keep: yield_(x) if keep else pure(()))))  #190 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(filterM)  #186 (line in Coconut source)


@_coconut_tco  #193 (line in Coconut source)
def take(n: int) -> Pipe[T.Any, T.Any, Unit]:  #193 (line in Coconut source)
    """
    take :: Functor m => Int -> Pipe a a m ()
    """  #196 (line in Coconut source)
    if n <= 0:  #197 (line in Coconut source)
        return _coconut_tail_call_of(_Return)(())  #197 (line in Coconut source)
    return _coconut_tail_call_of((bind))((bind)(await_, yield_), (lambda _: take(n - 1)))  #197 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(take)  #193 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #200 (line in Coconut source)

@do  #200 (line in Coconut source)
async def takewhile(pred: _coconut.typing.Callable[[_coconut_typevar_A_4], T.Any]) -> Pipe[_coconut_typevar_A_4, _coconut_typevar_A_4, Unit]:  #201 (line in Coconut source)
    """
    takeWhile :: Functor m => (a -> Bool) -> Pipe a a m ()
    """  #204 (line in Coconut source)
    x = await await_  #205 (line in Coconut source)
    if not pred(x):  #206 (line in Coconut source)
        return _Return(())  #207 (line in Coconut source)
    await yield_(x)  #208 (line in Coconut source)
    return takewhile(pred)  #209 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(takewhile)  #200 (line in Coconut source)


takeWhile = takewhile  #212 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #215 (line in Coconut source)

@do  #215 (line in Coconut source)
async def takeWhile_(pred: _coconut.typing.Callable[[_coconut_typevar_A_5], T.Any]) -> Pipe[_coconut_typevar_A_5, _coconut_typevar_A_5, _coconut_typevar_A_5]:  #216 (line in Coconut source)
    """
    takeWhile' :: Functor m => (a -> Bool) -> Pipe a a m a
    -- also returns the first element that fails pred
    """  #220 (line in Coconut source)
    x = await await_  #221 (line in Coconut source)
    if not pred(x):  #222 (line in Coconut source)
        return _Return(x)  #223 (line in Coconut source)
    await yield_(x)  #224 (line in Coconut source)
    return takeWhile_(pred)  #225 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(takeWhile_)  #215 (line in Coconut source)


@_coconut_tco  #228 (line in Coconut source)
def drop(n: int) -> Pipe[T.Any, T.Any, T.Never]:  #228 (line in Coconut source)
    """
    drop :: Functor m => Int -> Pipe a a m r
    """  #231 (line in Coconut source)
    if n <= 0:  #232 (line in Coconut source)
        return cat  #232 (line in Coconut source)
    return _coconut_tail_call_of((bind))(await_, (lambda _: drop(n - 1)))  #232 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(drop)  #228 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #235 (line in Coconut source)

@do  #235 (line in Coconut source)
async def dropwhile(pred: _coconut.typing.Callable[[_coconut_typevar_A_6], T.Any]) -> Pipe[_coconut_typevar_A_6, _coconut_typevar_A_6, T.Never]:  #236 (line in Coconut source)
    """
    dropWhile :: Functor m => (a -> Bool) -> Pipe a a m r
    """  #239 (line in Coconut source)
    x = await await_  #240 (line in Coconut source)
    if pred(x):  #241 (line in Coconut source)
        return dropwhile(pred)  #242 (line in Coconut source)
    await yield_(x)  #243 (line in Coconut source)
    return cat  #244 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(dropwhile)  #235 (line in Coconut source)


dropWhile = dropwhile  #247 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #250 (line in Coconut source)
_coconut_typevar_X_0 = _coconut.typing.TypeVar("_coconut_typevar_X_0", infer_variance=True)  #250 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #250 (line in Coconut source)

@do  #250 (line in Coconut source)
async def scan(func: _coconut.typing.Callable[[_coconut_typevar_X_0, _coconut_typevar_A_7], _coconut_typevar_X_0], begin: _coconut_typevar_X_0, done: _coconut.typing.Callable[[_coconut_typevar_X_0], _coconut_typevar_B_3]) -> Pipe[_coconut_typevar_A_7, _coconut_typevar_B_3, T.Never]:  #251 (line in Coconut source)
    """
    scan :: Functor m => (x -> a -> x) -> x -> (x -> b) -> Pipe a b m r
    -- yields done(begin), and then the new state after each element
    """  #255 (line in Coconut source)
    await yield_(done(begin))  #256 (line in Coconut source)
    x = await await_  #257 (line in Coconut source)
    return scan(func, func(begin, x), done)  #258 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(scan)  #250 (line in Coconut source)


@do  #261 (line in Coconut source)
async def scanM(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], begin: T.Any, done: _coconut.typing.Callable[[T.Any], T.Any]) -> Pipe[T.Any, T.Any, T.Never]:  #262 (line in Coconut source)
    """
    scanM :: Monad m => (x -> a -> m x) -> m x -> (x -> m b) -> Pipe a b m r
    """  #265 (line in Coconut source)
    acc = await _Action(begin)  #266 (line in Coconut source)
    await yield_(await _Action(done(acc)))  #267 (line in Coconut source)
    x = await await_  #268 (line in Coconut source)
    return scanM(func, func(acc, x), done)  #269 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(scanM)  #261 (line in Coconut source)


@_coconut_tco  #272 (line in Coconut source)
def findIndices(pred: _coconut.typing.Callable[[T.Any], T.Any]) -> Pipe[T.Any, int, T.Never]:  #272 (line in Coconut source)
    """
    findIndices :: Functor m => (a -> Bool) -> Pipe a Int m r
    """  #275 (line in Coconut source)
    return _coconut_tail_call_of(_findIndices)(pred, 0)  #276 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(findIndices)  #272 (line in Coconut source)


@do  #279 (line in Coconut source)
async def _findIndices(pred: _coconut.typing.Callable[[T.Any], T.Any], i: int) -> Pipe[T.Any, int, T.Never]:  #280 (line in Coconut source)
    if pred(await await_):  #281 (line in Coconut source)
        await yield_(i)  #282 (line in Coconut source)
    return _findIndices(pred, i + 1)  #283 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_findIndices)  #279 (line in Coconut source)


@_coconut_tco  #286 (line in Coconut source)
def elemIndices(x: T.Any) -> Pipe[T.Any, int, T.Never]:  #286 (line in Coconut source)
    """
    elemIndices :: (Functor m, Eq a) => a -> Pipe a Int m r
    """  #289 (line in Coconut source)
    return _coconut_tail_call_of(findIndices)((_coconut_complex_partial(_coconut.operator.eq, {1: x}, 2, ())))  #290 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(elemIndices)  #286 (line in Coconut source)


@_coconut_tco  #293 (line in Coconut source)
def chain(func: _coconut.typing.Callable[[T.Any], T.Any]) -> Pipe[T.Any, T.Any, T.Never]:  #293 (line in Coconut source)
    """
    chain :: Monad m => (a -> m ()) -> Pipe a a m r
    -- runs func on each element as it passes through
    """  #297 (line in Coconut source)
    return _coconut_tail_call_of(_forEach)(lambda x: (bind)(_Action(func(x)), (lambda _: yield_(x))))  #298 (line in Coconut source)


#: read :: (Functor m, Read a) => Pipe String a m r
#: (skips what doesn't parse)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(chain)  #293 (line in Coconut source)


read: Pipe[str, T.Any, T.Never] = mapMaybe(lambda s: readMaybe(s))  #303 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #303 (line in Coconut source)


#: show :: (Functor m, Show a) => Pipe a String m r
show: Pipe[T.Any, str, T.Never] = map(_show)  #307 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #307 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #310 (line in Coconut source)
_coconut_typevar_R_0 = _coconut.typing.TypeVar("_coconut_typevar_R_0", infer_variance=True)  #310 (line in Coconut source)

@_coconut_tco  #310 (line in Coconut source)
def tee(p: Consumer[_coconut_typevar_A_8, _coconut_typevar_R_0]) -> Pipe[_coconut_typevar_A_8, _coconut_typevar_A_8, _coconut_typevar_R_0]:  #310 (line in Coconut source)
    """
    tee :: Monad m => Consumer a m r -> Pipe a a m r
    -- passes on each element once p has dealt with it
    """  #314 (line in Coconut source)
    return _coconut_tail_call_of(_tee)(nothing, p)  #315 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tee)  #310 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #318 (line in Coconut source)
_coconut_typevar_R_1 = _coconut.typing.TypeVar("_coconut_typevar_R_1", infer_variance=True)  #318 (line in Coconut source)

@do  #318 (line in Coconut source)
async def _tee(pending: Maybe[_coconut_typevar_A_9], p: Consumer[_coconut_typevar_A_9, _coconut_typevar_R_1]) -> Pipe[_coconut_typevar_A_9, _coconut_typevar_A_9, _coconut_typevar_R_1]:  #319 (line in Coconut source)
    stepped = await step(p)  #320 (line in Coconut source)
    await each(pending)  #321 (line in Coconut source)
    _coconut_case_match_to_1 = stepped  #322 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #323 (line in Coconut source)
    if TYPE_CHECKING:  #323 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #323 (line in Coconut source)
        _coconut_match_temp_14 = False  # type: _coconut.bool  #323 (line in Coconut source)
        r = _coconut_sentinel  #323 (line in Coconut source)
    _coconut_match_temp_15 = Finished  #323 (line in Coconut source)
    if (TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_1, _coconut_match_temp_15)):  #323 (line in Coconut source)
        _coconut_match_temp_16 = _coconut.getattr(_coconut_match_temp_15, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_15, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_15)  #323 (line in Coconut source)
        _coconut_case_match_check_1 = True  #323 (line in Coconut source)
    if _coconut_case_match_check_1:  #323 (line in Coconut source)
        _coconut_case_match_check_1 = False  #323 (line in Coconut source)
        if not _coconut_case_match_check_1 and not TYPE_CHECKING:  #323 (line in Coconut source)
            _coconut_match_set_name_r = _coconut_sentinel  #323 (line in Coconut source)
            if _coconut_match_temp_16:  #323 (line in Coconut source)
                if TYPE_CHECKING:  #323 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_case_match_to_1  #323 (line in Coconut source)
                else:  #323 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_tuple_getitem(_coconut_case_match_to_1, _coconut_all_fields)  #323 (line in Coconut source)
                if _coconut.len(_coconut_match_temp_17) >= 1:  #323 (line in Coconut source)
                    _coconut_match_set_name_r = _coconut_match_temp_17[0]  #323 (line in Coconut source)
                    _coconut_match_temp_18 = (_coconut.len(_coconut_match_temp_17) <= 1 if _coconut.len(_coconut.getattr(_coconut_case_match_to_1, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_17) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_1, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_1, "_coconut_data_defaults", {}) and _coconut_match_temp_17[i] == _coconut.getattr(_coconut_case_match_to_1, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_1, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_1, "__match_args__") else _coconut.len(_coconut_match_temp_17) == 1  #323 (line in Coconut source)
                    if _coconut_match_temp_18:  #323 (line in Coconut source)
                        _coconut_case_match_check_1 = True  #323 (line in Coconut source)
            if _coconut_case_match_check_1:  #323 (line in Coconut source)
                if _coconut_match_set_name_r is not _coconut_sentinel:  #323 (line in Coconut source)
                    r = _coconut_match_set_name_r  #323 (line in Coconut source)

        if not _coconut_case_match_check_1:  #323 (line in Coconut source)
            if not _coconut_match_temp_16:  #323 (line in Coconut source)
                if TYPE_CHECKING:  #323 (line in Coconut source)
                    assert _coconut.isinstance(_coconut_case_match_to_1, Finished)  #323 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_self_match(Finished, _coconut_case_match_to_1)  #323 (line in Coconut source)
                else:  #323 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_self_match(Finished, _coconut_case_match_to_1)  #323 (line in Coconut source)
                _coconut_case_match_check_1 = True  #323 (line in Coconut source)
            if _coconut_case_match_check_1:  #323 (line in Coconut source)
                _coconut_case_match_check_1 = False  #323 (line in Coconut source)
                if not _coconut_case_match_check_1 and not TYPE_CHECKING:  #323 (line in Coconut source)
                    _coconut_match_set_name_r = _coconut_sentinel  #323 (line in Coconut source)
                    if _coconut_match_temp_14:  #323 (line in Coconut source)
                        _coconut_match_set_name_r = _coconut_case_match_to_1  #323 (line in Coconut source)
                        _coconut_case_match_check_1 = True  #323 (line in Coconut source)
                    if _coconut_case_match_check_1:  #323 (line in Coconut source)
                        if _coconut_match_set_name_r is not _coconut_sentinel:  #323 (line in Coconut source)
                            r = _coconut_match_set_name_r  #323 (line in Coconut source)

                if not _coconut_case_match_check_1:  #323 (line in Coconut source)
                    _coconut_match_set_name_r = _coconut_sentinel  #323 (line in Coconut source)
                    if not _coconut_match_temp_14:  #323 (line in Coconut source)
                        _coconut_match_temp_19 = _coconut.getattr(Finished, '__match_args__', ())  # type: _coconut.typing.Any  #323 (line in Coconut source)
                        if _coconut_type(_coconut_match_temp_19) is not _coconut.tuple:  #323 (line in Coconut source)
                            raise _coconut.TypeError("Finished.__match_args__ must be a tuple")  #323 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_19) < 1:  #323 (line in Coconut source)
                            raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Finished' only supports %s)" % (_coconut.len(_coconut_match_temp_19),))  #323 (line in Coconut source)
                        _coconut_match_temp_20 = _coconut.getattr(_coconut_case_match_to_1, _coconut_match_temp_19[0], _coconut_sentinel)  #323 (line in Coconut source)
                        if _coconut_match_temp_20 is not _coconut_sentinel:  #323 (line in Coconut source)
                            _coconut_match_set_name_r = _coconut_match_temp_20  #323 (line in Coconut source)
                            _coconut_case_match_check_1 = True  #323 (line in Coconut source)
                    if _coconut_case_match_check_1:  #323 (line in Coconut source)
                        if _coconut_match_set_name_r is not _coconut_sentinel:  #323 (line in Coconut source)
                            r = _coconut_match_set_name_r  #323 (line in Coconut source)




    if _coconut_case_match_check_1 is True:  #323 (line in Coconut source)
        return _Return(r)  #324 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #325 (line in Coconut source)
        if TYPE_CHECKING:  #325 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #325 (line in Coconut source)
            _coconut_match_temp_21 = False  # type: _coconut.bool  #325 (line in Coconut source)
            resume = _coconut_sentinel  #325 (line in Coconut source)
        _coconut_match_temp_22 = Awaited  #325 (line in Coconut source)
        if (TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_1, _coconut_match_temp_22)):  #325 (line in Coconut source)
            _coconut_match_temp_23 = _coconut.getattr(_coconut_match_temp_22, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_22, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_22)  #325 (line in Coconut source)
            _coconut_case_match_check_1 = True  #325 (line in Coconut source)
        if _coconut_case_match_check_1:  #325 (line in Coconut source)
            _coconut_case_match_check_1 = False  #325 (line in Coconut source)
            if not _coconut_case_match_check_1 and not TYPE_CHECKING:  #325 (line in Coconut source)
                _coconut_match_set_name_resume = _coconut_sentinel  #325 (line in Coconut source)
                if _coconut_match_temp_23:  #325 (line in Coconut source)
                    if TYPE_CHECKING:  #325 (line in Coconut source)
                        _coconut_match_temp_24 = _coconut_case_match_to_1  #325 (line in Coconut source)
                    else:  #325 (line in Coconut source)
                        _coconut_match_temp_24 = _coconut_tuple_getitem(_coconut_case_match_to_1, _coconut_all_fields)  #325 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_24) >= 2:  #325 (line in Coconut source)
                        _coconut_match_set_name_resume = _coconut_match_temp_24[1]  #325 (line in Coconut source)
                        _coconut_match_temp_25 = (_coconut.len(_coconut_match_temp_24) <= 2 if _coconut.len(_coconut.getattr(_coconut_case_match_to_1, "__match_args__")) <= 2 else _coconut.len(_coconut_match_temp_24) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_1, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_1, "_coconut_data_defaults", {}) and _coconut_match_temp_24[i] == _coconut.getattr(_coconut_case_match_to_1, "_coconut_data_defaults", {})[i] for i in _coconut.range(2, _coconut.len(_coconut.getattr(_coconut_case_match_to_1, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_1, "__match_args__") else _coconut.len(_coconut_match_temp_24) == 2  #325 (line in Coconut source)
                        if _coconut_match_temp_25:  #325 (line in Coconut source)
                            _coconut_case_match_check_1 = True  #325 (line in Coconut source)
                if _coconut_case_match_check_1:  #325 (line in Coconut source)
                    if _coconut_match_set_name_resume is not _coconut_sentinel:  #325 (line in Coconut source)
                        resume = _coconut_match_set_name_resume  #325 (line in Coconut source)

            if not _coconut_case_match_check_1:  #325 (line in Coconut source)
                if not _coconut_match_temp_23:  #325 (line in Coconut source)
                    if TYPE_CHECKING:  #325 (line in Coconut source)
                        assert _coconut.isinstance(_coconut_case_match_to_1, Awaited)  #325 (line in Coconut source)
                        _coconut_match_temp_21 = _coconut_self_match(Awaited, _coconut_case_match_to_1)  #325 (line in Coconut source)
                    else:  #325 (line in Coconut source)
                        _coconut_match_temp_21 = _coconut_self_match(Awaited, _coconut_case_match_to_1)  #325 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #325 (line in Coconut source)
                if _coconut_case_match_check_1:  #325 (line in Coconut source)
                    _coconut_case_match_check_1 = False  #325 (line in Coconut source)
                    if not _coconut_case_match_check_1 and not TYPE_CHECKING:  #325 (line in Coconut source)
                        if _coconut_match_temp_21:  #325 (line in Coconut source)
                            raise _coconut.TypeError("too many positional args in class match (pattern requires 2; 'Awaited' only supports 1)")  #325 (line in Coconut source)
                            _coconut_case_match_check_1 = True  #325 (line in Coconut source)

                    if not _coconut_case_match_check_1:  #325 (line in Coconut source)
                        _coconut_match_set_name_resume = _coconut_sentinel  #325 (line in Coconut source)
                        if not _coconut_match_temp_21:  #325 (line in Coconut source)
                            _coconut_match_temp_26 = _coconut.getattr(Awaited, '__match_args__', ())  # type: _coconut.typing.Any  #325 (line in Coconut source)
                            if _coconut_type(_coconut_match_temp_26) is not _coconut.tuple:  #325 (line in Coconut source)
                                raise _coconut.TypeError("Awaited.__match_args__ must be a tuple")  #325 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_26) < 2:  #325 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 2; 'Awaited' only supports %s)" % (_coconut.len(_coconut_match_temp_26),))  #325 (line in Coconut source)
                            _coconut_match_temp_27 = _coconut.getattr(_coconut_case_match_to_1, _coconut_match_temp_26[0], _coconut_sentinel)  #325 (line in Coconut source)
                            _coconut_match_temp_28 = _coconut.getattr(_coconut_case_match_to_1, _coconut_match_temp_26[1], _coconut_sentinel)  #325 (line in Coconut source)
                            if (_coconut_match_temp_27 is not _coconut_sentinel) and (_coconut_match_temp_28 is not _coconut_sentinel):  #325 (line in Coconut source)
                                _coconut_match_set_name_resume = _coconut_match_temp_28  #325 (line in Coconut source)
                                _coconut_case_match_check_1 = True  #325 (line in Coconut source)
                        if _coconut_case_match_check_1:  #325 (line in Coconut source)
                            if _coconut_match_set_name_resume is not _coconut_sentinel:  #325 (line in Coconut source)
                                resume = _coconut_match_set_name_resume  #325 (line in Coconut source)




        if _coconut_case_match_check_1 is True:  #325 (line in Coconut source)
            x = await await_  #326 (line in Coconut source)
            return _tee(Just(x), resume(x))  #327 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #328 (line in Coconut source)
        if TYPE_CHECKING:  #328 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #328 (line in Coconut source)
            _coconut_match_temp_29 = False  # type: _coconut.bool  #328 (line in Coconut source)
        _coconut_match_temp_30 = Yielded  #328 (line in Coconut source)
        if (TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_1, _coconut_match_temp_30)):  #328 (line in Coconut source)
            _coconut_match_temp_31 = _coconut.getattr(_coconut_match_temp_30, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_30, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_30)  #328 (line in Coconut source)
            _coconut_case_match_check_1 = True  #328 (line in Coconut source)
        if _coconut_case_match_check_1:  #328 (line in Coconut source)
            _coconut_case_match_check_1 = False  #328 (line in Coconut source)
            if not _coconut_case_match_check_1 and not TYPE_CHECKING:  #328 (line in Coconut source)
                if _coconut_match_temp_31:  #328 (line in Coconut source)
                    if TYPE_CHECKING:  #328 (line in Coconut source)
                        _coconut_match_temp_32 = _coconut_case_match_to_1  #328 (line in Coconut source)
                    else:  #328 (line in Coconut source)
                        _coconut_match_temp_32 = _coconut_tuple_getitem(_coconut_case_match_to_1, _coconut_all_fields)  #328 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #328 (line in Coconut source)

            if not _coconut_case_match_check_1:  #328 (line in Coconut source)
                if not _coconut_match_temp_31:  #328 (line in Coconut source)
                    if TYPE_CHECKING:  #328 (line in Coconut source)
                        assert _coconut.isinstance(_coconut_case_match_to_1, Yielded)  #328 (line in Coconut source)
                        _coconut_match_temp_29 = _coconut_self_match(Yielded, _coconut_case_match_to_1)  #328 (line in Coconut source)
                    else:  #328 (line in Coconut source)
                        _coconut_match_temp_29 = _coconut_self_match(Yielded, _coconut_case_match_to_1)  #328 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut.getattr(Yielded, '__match_args__', ())  #328 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut.tuple(_coconut.getattr(_coconut_case_match_to_1, _coconut_match_temp_33[i]) for i in _coconut.range(0, _coconut.len(_coconut_match_temp_33)))  #328 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #328 (line in Coconut source)
                if _coconut_case_match_check_1:  #328 (line in Coconut source)
                    _coconut_case_match_check_1 = False  #328 (line in Coconut source)
                    if not _coconut_case_match_check_1 and not TYPE_CHECKING:  #328 (line in Coconut source)
                        if _coconut_match_temp_29:  #328 (line in Coconut source)
                            _coconut_case_match_check_1 = True  #328 (line in Coconut source)

                    if not _coconut_case_match_check_1:  #328 (line in Coconut source)
                        if not _coconut_match_temp_29:  #328 (line in Coconut source)
                            _coconut_match_temp_35 = _coconut.getattr(Yielded, '__match_args__', ())  # type: _coconut.typing.Any  #328 (line in Coconut source)
                            if _coconut_type(_coconut_match_temp_35) is not _coconut.tuple:  #328 (line in Coconut source)
                                raise _coconut.TypeError("Yielded.__match_args__ must be a tuple")  #328 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_35) < 0:  #328 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 0; 'Yielded' only supports %s)" % (_coconut.len(_coconut_match_temp_35),))  #328 (line in Coconut source)
                            _coconut_case_match_check_1 = True  #328 (line in Coconut source)




        if _coconut_case_match_check_1 is True:  #328 (line in Coconut source)
            raise TypeError("Pipes.Prelude.tee: the consumer yields")  #329 (line in Coconut source)


# Zips:


    if _coconut_case_match_check_1 is False:  #322 (line in Coconut source)
        if TYPE_CHECKING:  #322 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #322 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, Finished):  #322 (line in Coconut source)
                _coconut.match_already_handled()  #322 (line in Coconut source)
            elif _coconut.isinstance(_coconut_case_match_to_1, Awaited):  #322 (line in Coconut source)
                _coconut.match_already_handled()  #322 (line in Coconut source)
            elif _coconut.isinstance(_coconut_case_match_to_1, Yielded):  #322 (line in Coconut source)
                _coconut.match_already_handled()  #322 (line in Coconut source)
            else:  #322 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_1)  #322 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #322 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_tee)  #318 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #335 (line in Coconut source)
_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #335 (line in Coconut source)
_coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", infer_variance=True)  #335 (line in Coconut source)
_coconut_typevar_R_2 = _coconut.typing.TypeVar("_coconut_typevar_R_2", infer_variance=True)  #335 (line in Coconut source)

@do  #335 (line in Coconut source)
async def zipWith(func: _coconut.typing.Callable[[_coconut_typevar_A_10, _coconut_typevar_B_4], _coconut_typevar_C_0], xs: Producer[_coconut_typevar_A_10, _coconut_typevar_R_2], ys: Producer[_coconut_typevar_B_4, _coconut_typevar_R_2]) -> Producer[_coconut_typevar_C_0, _coconut_typevar_R_2]:  #336 (line in Coconut source)
    """
    zipWith :: Monad m => (a -> b -> c) -> Producer a m r -> Producer b m r -> Producer c m r
    """  #339 (line in Coconut source)
    _coconut_case_match_to_2 = await _next(xs)  #340 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #341 (line in Coconut source)
    if TYPE_CHECKING:  #341 (line in Coconut source)
        _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #341 (line in Coconut source)
        _coconut_match_temp_36 = False  # type: _coconut.bool  #341 (line in Coconut source)
        r = _coconut_sentinel  #341 (line in Coconut source)
    _coconut_match_temp_37 = Left  #341 (line in Coconut source)
    if (TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_2, _coconut_match_temp_37)):  #341 (line in Coconut source)
        _coconut_match_temp_38 = _coconut.getattr(_coconut_match_temp_37, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_37, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_37)  #341 (line in Coconut source)
        _coconut_case_match_check_2 = True  #341 (line in Coconut source)
    if _coconut_case_match_check_2:  #341 (line in Coconut source)
        _coconut_case_match_check_2 = False  #341 (line in Coconut source)
        if not _coconut_case_match_check_2 and not TYPE_CHECKING:  #341 (line in Coconut source)
            _coconut_match_set_name_r = _coconut_sentinel  #341 (line in Coconut source)
            if _coconut_match_temp_38:  #341 (line in Coconut source)
                if TYPE_CHECKING:  #341 (line in Coconut source)
                    _coconut_match_temp_39 = _coconut_case_match_to_2  #341 (line in Coconut source)
                else:  #341 (line in Coconut source)
                    _coconut_match_temp_39 = _coconut_tuple_getitem(_coconut_case_match_to_2, _coconut_all_fields)  #341 (line in Coconut source)
                if _coconut.len(_coconut_match_temp_39) >= 1:  #341 (line in Coconut source)
                    _coconut_match_set_name_r = _coconut_match_temp_39[0]  #341 (line in Coconut source)
                    _coconut_match_temp_40 = (_coconut.len(_coconut_match_temp_39) <= 1 if _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_39) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_2, "_coconut_data_defaults", {}) and _coconut_match_temp_39[i] == _coconut.getattr(_coconut_case_match_to_2, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_2, "__match_args__") else _coconut.len(_coconut_match_temp_39) == 1  #341 (line in Coconut source)
                    if _coconut_match_temp_40:  #341 (line in Coconut source)
                        _coconut_case_match_check_2 = True  #341 (line in Coconut source)
            if _coconut_case_match_check_2:  #341 (line in Coconut source)
                if _coconut_match_set_name_r is not _coconut_sentinel:  #341 (line in Coconut source)
                    r = _coconut_match_set_name_r  #341 (line in Coconut source)

        if not _coconut_case_match_check_2:  #341 (line in Coconut source)
            if not _coconut_match_temp_38:  #341 (line in Coconut source)
                if TYPE_CHECKING:  #341 (line in Coconut source)
                    assert _coconut.isinstance(_coconut_case_match_to_2, Left)  #341 (line in Coconut source)
                    _coconut_match_temp_36 = _coconut_self_match(Left, _coconut_case_match_to_2)  #341 (line in Coconut source)
                else:  #341 (line in Coconut source)
                    _coconut_match_temp_36 = _coconut_self_match(Left, _coconut_case_match_to_2)  #341 (line in Coconut source)
                _coconut_case_match_check_2 = True  #341 (line in Coconut source)
            if _coconut_case_match_check_2:  #341 (line in Coconut source)
                _coconut_case_match_check_2 = False  #341 (line in Coconut source)
                if not _coconut_case_match_check_2 and not TYPE_CHECKING:  #341 (line in Coconut source)
                    _coconut_match_set_name_r = _coconut_sentinel  #341 (line in Coconut source)
                    if _coconut_match_temp_36:  #341 (line in Coconut source)
                        _coconut_match_set_name_r = _coconut_case_match_to_2  #341 (line in Coconut source)
                        _coconut_case_match_check_2 = True  #341 (line in Coconut source)
                    if _coconut_case_match_check_2:  #341 (line in Coconut source)
                        if _coconut_match_set_name_r is not _coconut_sentinel:  #341 (line in Coconut source)
                            r = _coconut_match_set_name_r  #341 (line in Coconut source)

                if not _coconut_case_match_check_2:  #341 (line in Coconut source)
                    _coconut_match_set_name_r = _coconut_sentinel  #341 (line in Coconut source)
                    if not _coconut_match_temp_36:  #341 (line in Coconut source)
                        _coconut_match_temp_41 = _coconut.getattr(Left, '__match_args__', ())  # type: _coconut.typing.Any  #341 (line in Coconut source)
                        if _coconut_type(_coconut_match_temp_41) is not _coconut.tuple:  #341 (line in Coconut source)
                            raise _coconut.TypeError("Left.__match_args__ must be a tuple")  #341 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_41) < 1:  #341 (line in Coconut source)
                            raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Left' only supports %s)" % (_coconut.len(_coconut_match_temp_41),))  #341 (line in Coconut source)
                        _coconut_match_temp_42 = _coconut.getattr(_coconut_case_match_to_2, _coconut_match_temp_41[0], _coconut_sentinel)  #341 (line in Coconut source)
                        if _coconut_match_temp_42 is not _coconut_sentinel:  #341 (line in Coconut source)
                            _coconut_match_set_name_r = _coconut_match_temp_42  #341 (line in Coconut source)
                            _coconut_case_match_check_2 = True  #341 (line in Coconut source)
                    if _coconut_case_match_check_2:  #341 (line in Coconut source)
                        if _coconut_match_set_name_r is not _coconut_sentinel:  #341 (line in Coconut source)
                            r = _coconut_match_set_name_r  #341 (line in Coconut source)




    if _coconut_case_match_check_2 is True:  #341 (line in Coconut source)
        return _Return(r)  #342 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #343 (line in Coconut source)
        if TYPE_CHECKING:  #343 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #343 (line in Coconut source)
            _coconut_match_temp_43 = False  # type: _coconut.bool  #343 (line in Coconut source)
            more = _coconut_sentinel  #343 (line in Coconut source)
        _coconut_match_temp_44 = Right  #343 (line in Coconut source)
        if (TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_2, _coconut_match_temp_44)):  #343 (line in Coconut source)
            _coconut_match_temp_45 = _coconut.getattr(_coconut_match_temp_44, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_44, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_44)  #343 (line in Coconut source)
            _coconut_case_match_check_2 = True  #343 (line in Coconut source)
        if _coconut_case_match_check_2:  #343 (line in Coconut source)
            _coconut_case_match_check_2 = False  #343 (line in Coconut source)
            if not _coconut_case_match_check_2 and not TYPE_CHECKING:  #343 (line in Coconut source)
                _coconut_match_set_name_more = _coconut_sentinel  #343 (line in Coconut source)
                if _coconut_match_temp_45:  #343 (line in Coconut source)
                    if TYPE_CHECKING:  #343 (line in Coconut source)
                        _coconut_match_temp_46 = _coconut_case_match_to_2  #343 (line in Coconut source)
                    else:  #343 (line in Coconut source)
                        _coconut_match_temp_46 = _coconut_tuple_getitem(_coconut_case_match_to_2, _coconut_all_fields)  #343 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_46) >= 1:  #343 (line in Coconut source)
                        _coconut_match_set_name_more = _coconut_match_temp_46[0]  #343 (line in Coconut source)
                        _coconut_match_temp_47 = (_coconut.len(_coconut_match_temp_46) <= 1 if _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_46) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_2, "_coconut_data_defaults", {}) and _coconut_match_temp_46[i] == _coconut.getattr(_coconut_case_match_to_2, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_2, "__match_args__") else _coconut.len(_coconut_match_temp_46) == 1  #343 (line in Coconut source)
                        if _coconut_match_temp_47:  #343 (line in Coconut source)
                            _coconut_case_match_check_2 = True  #343 (line in Coconut source)
                if _coconut_case_match_check_2:  #343 (line in Coconut source)
                    if _coconut_match_set_name_more is not _coconut_sentinel:  #343 (line in Coconut source)
                        more = _coconut_match_set_name_more  #343 (line in Coconut source)

            if not _coconut_case_match_check_2:  #343 (line in Coconut source)
                if not _coconut_match_temp_45:  #343 (line in Coconut source)
                    if TYPE_CHECKING:  #343 (line in Coconut source)
                        assert _coconut.isinstance(_coconut_case_match_to_2, Right)  #343 (line in Coconut source)
                        _coconut_match_temp_43 = _coconut_self_match(Right, _coconut_case_match_to_2)  #343 (line in Coconut source)
                    else:  #343 (line in Coconut source)
                        _coconut_match_temp_43 = _coconut_self_match(Right, _coconut_case_match_to_2)  #343 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #343 (line in Coconut source)
                if _coconut_case_match_check_2:  #343 (line in Coconut source)
                    _coconut_case_match_check_2 = False  #343 (line in Coconut source)
                    if not _coconut_case_match_check_2 and not TYPE_CHECKING:  #343 (line in Coconut source)
                        _coconut_match_set_name_more = _coconut_sentinel  #343 (line in Coconut source)
                        if _coconut_match_temp_43:  #343 (line in Coconut source)
                            _coconut_match_set_name_more = _coconut_case_match_to_2  #343 (line in Coconut source)
                            _coconut_case_match_check_2 = True  #343 (line in Coconut source)
                        if _coconut_case_match_check_2:  #343 (line in Coconut source)
                            if _coconut_match_set_name_more is not _coconut_sentinel:  #343 (line in Coconut source)
                                more = _coconut_match_set_name_more  #343 (line in Coconut source)

                    if not _coconut_case_match_check_2:  #343 (line in Coconut source)
                        _coconut_match_set_name_more = _coconut_sentinel  #343 (line in Coconut source)
                        if not _coconut_match_temp_43:  #343 (line in Coconut source)
                            _coconut_match_temp_48 = _coconut.getattr(Right, '__match_args__', ())  # type: _coconut.typing.Any  #343 (line in Coconut source)
                            if _coconut_type(_coconut_match_temp_48) is not _coconut.tuple:  #343 (line in Coconut source)
                                raise _coconut.TypeError("Right.__match_args__ must be a tuple")  #343 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_48) < 1:  #343 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Right' only supports %s)" % (_coconut.len(_coconut_match_temp_48),))  #343 (line in Coconut source)
                            _coconut_match_temp_49 = _coconut.getattr(_coconut_case_match_to_2, _coconut_match_temp_48[0], _coconut_sentinel)  #343 (line in Coconut source)
                            if _coconut_match_temp_49 is not _coconut_sentinel:  #343 (line in Coconut source)
                                _coconut_match_set_name_more = _coconut_match_temp_49  #343 (line in Coconut source)
                                _coconut_case_match_check_2 = True  #343 (line in Coconut source)
                        if _coconut_case_match_check_2:  #343 (line in Coconut source)
                            if _coconut_match_set_name_more is not _coconut_sentinel:  #343 (line in Coconut source)
                                more = _coconut_match_set_name_more  #343 (line in Coconut source)




        if _coconut_case_match_check_2 is True:  #343 (line in Coconut source)
            x, more_xs = more  #344 (line in Coconut source)
            _coconut_case_match_to_3 = await _next(ys)  #345 (line in Coconut source)
            _coconut_case_match_check_3 = False  # type: _coconut.bool  #346 (line in Coconut source)
            if TYPE_CHECKING:  #346 (line in Coconut source)
                _coconut_case_match_to_3_orig = _coconut_case_match_to_3  #346 (line in Coconut source)
                _coconut_match_temp_50 = False  # type: _coconut.bool  #346 (line in Coconut source)
                r2 = _coconut_sentinel  #346 (line in Coconut source)
            _coconut_match_temp_51 = Left  #346 (line in Coconut source)
            if (TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_3, _coconut_match_temp_51)):  #346 (line in Coconut source)
                _coconut_match_temp_52 = _coconut.getattr(_coconut_match_temp_51, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_51, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_51)  #346 (line in Coconut source)
                _coconut_case_match_check_3 = True  #346 (line in Coconut source)
            if _coconut_case_match_check_3:  #346 (line in Coconut source)
                _coconut_case_match_check_3 = False  #346 (line in Coconut source)
                if not _coconut_case_match_check_3 and not TYPE_CHECKING:  #346 (line in Coconut source)
                    _coconut_match_set_name_r2 = _coconut_sentinel  #346 (line in Coconut source)
                    if _coconut_match_temp_52:  #346 (line in Coconut source)
                        if TYPE_CHECKING:  #346 (line in Coconut source)
                            _coconut_match_temp_53 = _coconut_case_match_to_3  #346 (line in Coconut source)
                        else:  #346 (line in Coconut source)
                            _coconut_match_temp_53 = _coconut_tuple_getitem(_coconut_case_match_to_3, _coconut_all_fields)  #346 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_53) >= 1:  #346 (line in Coconut source)
                            _coconut_match_set_name_r2 = _coconut_match_temp_53[0]  #346 (line in Coconut source)
                            _coconut_match_temp_54 = (_coconut.len(_coconut_match_temp_53) <= 1 if _coconut.len(_coconut.getattr(_coconut_case_match_to_3, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_53) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_3, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_3, "_coconut_data_defaults", {}) and _coconut_match_temp_53[i] == _coconut.getattr(_coconut_case_match_to_3, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_3, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_3, "__match_args__") else _coconut.len(_coconut_match_temp_53) == 1  #346 (line in Coconut source)
                            if _coconut_match_temp_54:  #346 (line in Coconut source)
                                _coconut_case_match_check_3 = True  #346 (line in Coconut source)
                    if _coconut_case_match_check_3:  #346 (line in Coconut source)
                        if _coconut_match_set_name_r2 is not _coconut_sentinel:  #346 (line in Coconut source)
                            r2 = _coconut_match_set_name_r2  #346 (line in Coconut source)

                if not _coconut_case_match_check_3:  #346 (line in Coconut source)
                    if not _coconut_match_temp_52:  #346 (line in Coconut source)
                        if TYPE_CHECKING:  #346 (line in Coconut source)
                            assert _coconut.isinstance(_coconut_case_match_to_3, Left)  #346 (line in Coconut source)
                            _coconut_match_temp_50 = _coconut_self_match(Left, _coconut_case_match_to_3)  #346 (line in Coconut source)
                        else:  #346 (line in Coconut source)
                            _coconut_match_temp_50 = _coconut_self_match(Left, _coconut_case_match_to_3)  #346 (line in Coconut source)
                        _coconut_case_match_check_3 = True  #346 (line in Coconut source)
                    if _coconut_case_match_check_3:  #346 (line in Coconut source)
                        _coconut_case_match_check_3 = False  #346 (line in Coconut source)
                        if not _coconut_case_match_check_3 and not TYPE_CHECKING:  #346 (line in Coconut source)
                            _coconut_match_set_name_r2 = _coconut_sentinel  #346 (line in Coconut source)
                            if _coconut_match_temp_50:  #346 (line in Coconut source)
                                _coconut_match_set_name_r2 = _coconut_case_match_to_3  #346 (line in Coconut source)
                                _coconut_case_match_check_3 = True  #346 (line in Coconut source)
                            if _coconut_case_match_check_3:  #346 (line in Coconut source)
                                if _coconut_match_set_name_r2 is not _coconut_sentinel:  #346 (line in Coconut source)
                                    r2 = _coconut_match_set_name_r2  #346 (line in Coconut source)

                        if not _coconut_case_match_check_3:  #346 (line in Coconut source)
                            _coconut_match_set_name_r2 = _coconut_sentinel  #346 (line in Coconut source)
                            if not _coconut_match_temp_50:  #346 (line in Coconut source)
                                _coconut_match_temp_55 = _coconut.getattr(Left, '__match_args__', ())  # type: _coconut.typing.Any  #346 (line in Coconut source)
                                if _coconut_type(_coconut_match_temp_55) is not _coconut.tuple:  #346 (line in Coconut source)
                                    raise _coconut.TypeError("Left.__match_args__ must be a tuple")  #346 (line in Coconut source)
                                if _coconut.len(_coconut_match_temp_55) < 1:  #346 (line in Coconut source)
                                    raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Left' only supports %s)" % (_coconut.len(_coconut_match_temp_55),))  #346 (line in Coconut source)
                                _coconut_match_temp_56 = _coconut.getattr(_coconut_case_match_to_3, _coconut_match_temp_55[0], _coconut_sentinel)  #346 (line in Coconut source)
                                if _coconut_match_temp_56 is not _coconut_sentinel:  #346 (line in Coconut source)
                                    _coconut_match_set_name_r2 = _coconut_match_temp_56  #346 (line in Coconut source)
                                    _coconut_case_match_check_3 = True  #346 (line in Coconut source)
                            if _coconut_case_match_check_3:  #346 (line in Coconut source)
                                if _coconut_match_set_name_r2 is not _coconut_sentinel:  #346 (line in Coconut source)
                                    r2 = _coconut_match_set_name_r2  #346 (line in Coconut source)




            if _coconut_case_match_check_3 is True:  #346 (line in Coconut source)
                return _Return(r2)  #347 (line in Coconut source)
            if _coconut_case_match_check_3 is False:  #348 (line in Coconut source)
                if TYPE_CHECKING:  #348 (line in Coconut source)
                    _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #348 (line in Coconut source)
                    _coconut_match_temp_57 = False  # type: _coconut.bool  #348 (line in Coconut source)
                    more2 = _coconut_sentinel  #348 (line in Coconut source)
                _coconut_match_temp_58 = Right  #348 (line in Coconut source)
                if (TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_3, _coconut_match_temp_58)):  #348 (line in Coconut source)
                    _coconut_match_temp_59 = _coconut.getattr(_coconut_match_temp_58, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_58, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_58)  #348 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #348 (line in Coconut source)
                if _coconut_case_match_check_3:  #348 (line in Coconut source)
                    _coconut_case_match_check_3 = False  #348 (line in Coconut source)
                    if not _coconut_case_match_check_3 and not TYPE_CHECKING:  #348 (line in Coconut source)
                        _coconut_match_set_name_more2 = _coconut_sentinel  #348 (line in Coconut source)
                        if _coconut_match_temp_59:  #348 (line in Coconut source)
                            if TYPE_CHECKING:  #348 (line in Coconut source)
                                _coconut_match_temp_60 = _coconut_case_match_to_3  #348 (line in Coconut source)
                            else:  #348 (line in Coconut source)
                                _coconut_match_temp_60 = _coconut_tuple_getitem(_coconut_case_match_to_3, _coconut_all_fields)  #348 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_60) >= 1:  #348 (line in Coconut source)
                                _coconut_match_set_name_more2 = _coconut_match_temp_60[0]  #348 (line in Coconut source)
                                _coconut_match_temp_61 = (_coconut.len(_coconut_match_temp_60) <= 1 if _coconut.len(_coconut.getattr(_coconut_case_match_to_3, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_60) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_3, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_3, "_coconut_data_defaults", {}) and _coconut_match_temp_60[i] == _coconut.getattr(_coconut_case_match_to_3, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_3, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_3, "__match_args__") else _coconut.len(_coconut_match_temp_60) == 1  #348 (line in Coconut source)
                                if _coconut_match_temp_61:  #348 (line in Coconut source)
                                    _coconut_case_match_check_3 = True  #348 (line in Coconut source)
                        if _coconut_case_match_check_3:  #348 (line in Coconut source)
                            if _coconut_match_set_name_more2 is not _coconut_sentinel:  #348 (line in Coconut source)
                                more2 = _coconut_match_set_name_more2  #348 (line in Coconut source)

                    if not _coconut_case_match_check_3:  #348 (line in Coconut source)
                        if not _coconut_match_temp_59:  #348 (line in Coconut source)
                            if TYPE_CHECKING:  #348 (line in Coconut source)
                                assert _coconut.isinstance(_coconut_case_match_to_3, Right)  #348 (line in Coconut source)
                                _coconut_match_temp_57 = _coconut_self_match(Right, _coconut_case_match_to_3)  #348 (line in Coconut source)
                            else:  #348 (line in Coconut source)
                                _coconut_match_temp_57 = _coconut_self_match(Right, _coconut_case_match_to_3)  #348 (line in Coconut source)
                            _coconut_case_match_check_3 = True  #348 (line in Coconut source)
                        if _coconut_case_match_check_3:  #348 (line in Coconut source)
                            _coconut_case_match_check_3 = False  #348 (line in Coconut source)
                            if not _coconut_case_match_check_3 and not TYPE_CHECKING:  #348 (line in Coconut source)
                                _coconut_match_set_name_more2 = _coconut_sentinel  #348 (line in Coconut source)
                                if _coconut_match_temp_57:  #348 (line in Coconut source)
                                    _coconut_match_set_name_more2 = _coconut_case_match_to_3  #348 (line in Coconut source)
                                    _coconut_case_match_check_3 = True  #348 (line in Coconut source)
                                if _coconut_case_match_check_3:  #348 (line in Coconut source)
                                    if _coconut_match_set_name_more2 is not _coconut_sentinel:  #348 (line in Coconut source)
                                        more2 = _coconut_match_set_name_more2  #348 (line in Coconut source)

                            if not _coconut_case_match_check_3:  #348 (line in Coconut source)
                                _coconut_match_set_name_more2 = _coconut_sentinel  #348 (line in Coconut source)
                                if not _coconut_match_temp_57:  #348 (line in Coconut source)
                                    _coconut_match_temp_62 = _coconut.getattr(Right, '__match_args__', ())  # type: _coconut.typing.Any  #348 (line in Coconut source)
                                    if _coconut_type(_coconut_match_temp_62) is not _coconut.tuple:  #348 (line in Coconut source)
                                        raise _coconut.TypeError("Right.__match_args__ must be a tuple")  #348 (line in Coconut source)
                                    if _coconut.len(_coconut_match_temp_62) < 1:  #348 (line in Coconut source)
                                        raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Right' only supports %s)" % (_coconut.len(_coconut_match_temp_62),))  #348 (line in Coconut source)
                                    _coconut_match_temp_63 = _coconut.getattr(_coconut_case_match_to_3, _coconut_match_temp_62[0], _coconut_sentinel)  #348 (line in Coconut source)
                                    if _coconut_match_temp_63 is not _coconut_sentinel:  #348 (line in Coconut source)
                                        _coconut_match_set_name_more2 = _coconut_match_temp_63  #348 (line in Coconut source)
                                        _coconut_case_match_check_3 = True  #348 (line in Coconut source)
                                if _coconut_case_match_check_3:  #348 (line in Coconut source)
                                    if _coconut_match_set_name_more2 is not _coconut_sentinel:  #348 (line in Coconut source)
                                        more2 = _coconut_match_set_name_more2  #348 (line in Coconut source)




                if _coconut_case_match_check_3 is True:  #348 (line in Coconut source)
                    y, more_ys = more2  #349 (line in Coconut source)
                    await yield_(func(x, y))  #350 (line in Coconut source)
                    return zipWith(func, more_xs, more_ys)  #351 (line in Coconut source)


            if _coconut_case_match_check_3 is False:  #345 (line in Coconut source)
                if TYPE_CHECKING:  #345 (line in Coconut source)
                    _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #345 (line in Coconut source)
                    if _coconut.isinstance(_coconut_case_match_to_3, Left):  #345 (line in Coconut source)
                        _coconut.match_already_handled()  #345 (line in Coconut source)
                    elif _coconut.isinstance(_coconut_case_match_to_3, Right):  #345 (line in Coconut source)
                        _coconut.match_already_handled()  #345 (line in Coconut source)
                    else:  #345 (line in Coconut source)
                        _coconut.match_must_be_total(_coconut_case_match_to_3)  #345 (line in Coconut source)
                        _coconut.match_unhandled(_coconut_case_match_to_3)  #345 (line in Coconut source)

    if _coconut_case_match_check_2 is False:  #340 (line in Coconut source)
        if TYPE_CHECKING:  #340 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #340 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, Left):  #340 (line in Coconut source)
                _coconut.match_already_handled()  #340 (line in Coconut source)
            elif _coconut.isinstance(_coconut_case_match_to_2, Right):  #340 (line in Coconut source)
                _coconut.match_already_handled()  #340 (line in Coconut source)
            else:  #340 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_2)  #340 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_2)  #340 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zipWith)  #335 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #354 (line in Coconut source)
_coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #354 (line in Coconut source)
_coconut_typevar_R_3 = _coconut.typing.TypeVar("_coconut_typevar_R_3", infer_variance=True)  #354 (line in Coconut source)

@_coconut_tco  #354 (line in Coconut source)
def zip(xs: Producer[_coconut_typevar_A_11, _coconut_typevar_R_3], ys: Producer[_coconut_typevar_B_5, _coconut_typevar_R_3]) -> Producer[(_coconut.typing.Tuple[_coconut_typevar_A_11, _coconut_typevar_B_5]), _coconut_typevar_R_3]:  #354 (line in Coconut source)
    """
    zip :: Monad m => Producer a m r -> Producer b m r -> Producer (a, b) m r
    """  #357 (line in Coconut source)
    return _coconut_tail_call_of(zipWith)((_coconut_comma_op), xs, ys)  #358 (line in Coconut source)


# Folds:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zip)  #354 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #364 (line in Coconut source)
_coconut_typevar_X_1 = _coconut.typing.TypeVar("_coconut_typevar_X_1", infer_variance=True)  #364 (line in Coconut source)
_coconut_typevar_B_6 = _coconut.typing.TypeVar("_coconut_typevar_B_6", infer_variance=True)  #364 (line in Coconut source)

@_coconut_tco  #364 (line in Coconut source)
def fold_(func: _coconut.typing.Callable[[_coconut_typevar_X_1, _coconut_typevar_A_12], _coconut_typevar_X_1], begin: _coconut_typevar_X_1, done: _coconut.typing.Callable[[_coconut_typevar_X_1], _coconut_typevar_B_6], p: Producer[_coconut_typevar_A_12, T.Any]) -> T.Any:  #364 (line in Coconut source)
    """
    fold' :: Monad m => (x -> a -> x) -> x -> (x -> b) -> Producer a m r -> m (b, r)
    """  #367 (line in Coconut source)
    @_coconut_tco  #368 (line in Coconut source)
    @_coconut_mark_as_match  #368 (line in Coconut source)
    def _coconut_lambda_0(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #368 (line in Coconut source)
        _coconut_match_check_0 = False  #368 (line in Coconut source)
        _coconut_match_temp_64 = False  #368 (line in Coconut source)
        _coconut_match_set_name_acc = _coconut_sentinel  #368 (line in Coconut source)
        _coconut_match_set_name_r = _coconut_sentinel  #368 (line in Coconut source)
        if TYPE_CHECKING:  #368 (line in Coconut source)
            acc = _coconut_sentinel  #368 (line in Coconut source)
            r = _coconut_sentinel  #368 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #368 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #368 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #368 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #368 (line in Coconut source)
        if _coconut_match_args_len == 1:  #368 (line in Coconut source)
            _coconut_match_temp_65 = _coconut_match_args[0]  #368 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_65, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_65, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_65) == 2):  #368 (line in Coconut source)
                _coconut_match_temp_64 = _coconut.isinstance(_coconut_match_temp_65, _coconut.str_like_types)  #368 (line in Coconut source)
                _coconut_match_set_name_acc = _coconut_match_temp_65[0]  #368 (line in Coconut source)
                _coconut_match_set_name_r = _coconut_match_temp_65[1]  #368 (line in Coconut source)
                if not _coconut_match_kwargs:  #368 (line in Coconut source)
                    _coconut_match_check_0 = True  #368 (line in Coconut source)
        if _coconut_match_check_0:  #368 (line in Coconut source)
            if _coconut_match_set_name_acc is not _coconut_sentinel:  #368 (line in Coconut source)
                acc = _coconut_match_set_name_acc  #368 (line in Coconut source)
            if _coconut_match_set_name_r is not _coconut_sentinel:  #368 (line in Coconut source)
                r = _coconut_match_set_name_r  #368 (line in Coconut source)
        if _coconut_match_check_0 and (_coconut_match_temp_64):  #368 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'runEffect(_Under(p, _Fold(func, begin)) `bind` (def ((acc, r)) => pure((done(acc), r))))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #368 (line in Coconut source)
        if _coconut_match_check_0 is False:  #368 (line in Coconut source)
            raise _coconut_FunctionMatchError('runEffect(_Under(p, _Fold(func, begin)) `bind` (def ((acc, r)) => pure((done(acc), r))))', _coconut_match_args)  #368 (line in Coconut source)
        return _coconut_tail_call_of(pure)((done(acc), r))  #368 (line in Coconut source)

    return _coconut_tail_call_of(runEffect)((bind)(_Under(p, _Fold(func, begin)), (_coconut_lambda_0)))  #368 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fold_)  #364 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #371 (line in Coconut source)
_coconut_typevar_X_2 = _coconut.typing.TypeVar("_coconut_typevar_X_2", infer_variance=True)  #371 (line in Coconut source)
_coconut_typevar_B_7 = _coconut.typing.TypeVar("_coconut_typevar_B_7", infer_variance=True)  #371 (line in Coconut source)

def fold(func: _coconut.typing.Callable[[_coconut_typevar_X_2, _coconut_typevar_A_13], _coconut_typevar_X_2], begin: _coconut_typevar_X_2, done: _coconut.typing.Callable[[_coconut_typevar_X_2], _coconut_typevar_B_7], p: Producer[_coconut_typevar_A_13, T.Any]) -> T.Any:  #371 (line in Coconut source)
    """
    fold :: Monad m => (x -> a -> x) -> x -> (x -> b) -> Producer a m () -> m b
    """  #374 (line in Coconut source)
    return fmap(_coconut.operator.itemgetter((0)), fold_(func, begin, done, p))  #375 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fold)  #371 (line in Coconut source)


@_coconut_tco  #378 (line in Coconut source)
def foldM_(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], begin: T.Any, done: _coconut.typing.Callable[[T.Any], T.Any], p: Producer[T.Any, T.Any]) -> T.Any:  #378 (line in Coconut source)
    """
    foldM' :: Monad m => (x -> a -> m x) -> m x -> (x -> m b) -> Producer a m r -> m (b, r)
    """  #381 (line in Coconut source)
    @_coconut_tco  #382 (line in Coconut source)
    @_coconut_mark_as_match  #382 (line in Coconut source)
    def _coconut_lambda_1(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #382 (line in Coconut source)
        _coconut_match_check_1 = False  #382 (line in Coconut source)
        _coconut_match_temp_66 = False  #382 (line in Coconut source)
        _coconut_match_set_name_acc = _coconut_sentinel  #382 (line in Coconut source)
        _coconut_match_set_name_r = _coconut_sentinel  #382 (line in Coconut source)
        if TYPE_CHECKING:  #382 (line in Coconut source)
            acc = _coconut_sentinel  #382 (line in Coconut source)
            r = _coconut_sentinel  #382 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #382 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #382 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #382 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #382 (line in Coconut source)
        if _coconut_match_args_len == 1:  #382 (line in Coconut source)
            _coconut_match_temp_67 = _coconut_match_args[0]  #382 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_67, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_67, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_67) == 2):  #382 (line in Coconut source)
                _coconut_match_temp_66 = _coconut.isinstance(_coconut_match_temp_67, _coconut.str_like_types)  #382 (line in Coconut source)
                _coconut_match_set_name_acc = _coconut_match_temp_67[0]  #382 (line in Coconut source)
                _coconut_match_set_name_r = _coconut_match_temp_67[1]  #382 (line in Coconut source)
                if not _coconut_match_kwargs:  #382 (line in Coconut source)
                    _coconut_match_check_1 = True  #382 (line in Coconut source)
        if _coconut_match_check_1:  #382 (line in Coconut source)
            if _coconut_match_set_name_acc is not _coconut_sentinel:  #382 (line in Coconut source)
                acc = _coconut_match_set_name_acc  #382 (line in Coconut source)
            if _coconut_match_set_name_r is not _coconut_sentinel:  #382 (line in Coconut source)
                r = _coconut_match_set_name_r  #382 (line in Coconut source)
        if _coconut_match_check_1 and (_coconut_match_temp_66):  #382 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'`bind` (def ((acc, r)) => _Action(done(acc)) `bind` (b => pure((b, r)))),\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #382 (line in Coconut source)
        if _coconut_match_check_1 is False:  #382 (line in Coconut source)
            raise _coconut_FunctionMatchError('`bind` (def ((acc, r)) => _Action(done(acc)) `bind` (b => pure((b, r)))),', _coconut_match_args)  #382 (line in Coconut source)
        return _coconut_tail_call_of((bind))(_Action(done(acc)), (lambda b: pure((b, r))))  #382 (line in Coconut source)

    return _coconut_tail_call_of(runEffect)((bind)((bind)(_Action(begin), (lambda acc: _Under(p, _FoldM(func, acc)))), (_coconut_lambda_1)))  #382 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldM_)  #378 (line in Coconut source)


def foldM(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], begin: T.Any, done: _coconut.typing.Callable[[T.Any], T.Any], p: Producer[T.Any, T.Any]) -> T.Any:  #389 (line in Coconut source)
    """
    foldM :: Monad m => (x -> a -> m x) -> m x -> (x -> m b) -> Producer a m () -> m b
    """  #392 (line in Coconut source)
    return fmap(_coconut.operator.itemgetter((0)), foldM_(func, begin, done, p))  #393 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldM)  #389 (line in Coconut source)


@_coconut_tco  #396 (line in Coconut source)
def toListM(p: Producer[T.Any, T.Any]) -> T.Any:  #396 (line in Coconut source)
    """
    toListM :: Monad m => Producer a m () -> m [a]
    """  #399 (line in Coconut source)
    return _coconut_tail_call_of(fold)(_cons, None, _reversed, p)  #400 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toListM)  #396 (line in Coconut source)


@_coconut_tco  #403 (line in Coconut source)
def toListM_(p: Producer[T.Any, T.Any]) -> T.Any:  #403 (line in Coconut source)
    """
    toListM' :: Monad m => Producer a m r -> m ([a], r)
    """  #406 (line in Coconut source)
    return _coconut_tail_call_of(fold_)(_cons, None, _reversed, p)  #407 (line in Coconut source)


# toListM accumulates (last, (second to last, ... None)), so that it takes
#  linear time without mutating anything


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toListM_)  #403 (line in Coconut source)


def _cons(acc: T.Any, x: T.Any) -> T.Any:  #414 (line in Coconut source)
    return (x, acc)  #414 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_cons)  #414 (line in Coconut source)


def _reversed(acc: T.Any) -> T.List[T.Any]:  #417 (line in Coconut source)
    return ((list)((unfold)(lambda cell: cell, acc)))[::-1]  #418 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_reversed)  #417 (line in Coconut source)


_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #421 (line in Coconut source)

@_coconut_tco  #421 (line in Coconut source)
def toList(p: Producer[_coconut_typevar_A_14, T.Any]) -> _coconut.typing.Iterable[_coconut_typevar_A_14]:  #421 (line in Coconut source)
    """
    toList :: Producer a Identity () -> [a]
    -- the values of a producer without effects, lazily, so
    --  toList(p)$[:n] works for an infinite p
    """  #426 (line in Coconut source)
    return _coconut_tail_call_of(unfold)(_uncons, p)  #427 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toList)  #421 (line in Coconut source)


def _uncons(p: T.Any) -> _coconut.typing.Optional[(_coconut.typing.Tuple[T.Any, T.Any])]:  #430 (line in Coconut source)
    _coconut_match_to_0 = runEffect(step(p))  #431 (line in Coconut source)
    _coconut_match_check_2 = False  #431 (line in Coconut source)
    if TYPE_CHECKING:  #431 (line in Coconut source)
        _coconut_match_temp_68 = False  # type: _coconut.bool  #431 (line in Coconut source)
        stepped = _coconut_sentinel  #431 (line in Coconut source)
    _coconut_match_temp_69 = Pure  #431 (line in Coconut source)
    if (TYPE_CHECKING or _coconut.isinstance(_coconut_match_to_0, _coconut_match_temp_69)):  #431 (line in Coconut source)
        _coconut_match_temp_70 = _coconut.getattr(_coconut_match_temp_69, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_69, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_69)  #431 (line in Coconut source)
        _coconut_match_check_2 = True  #431 (line in Coconut source)
    if _coconut_match_check_2:  #431 (line in Coconut source)
        _coconut_match_check_2 = False  #431 (line in Coconut source)
        if not _coconut_match_check_2 and not TYPE_CHECKING:  #431 (line in Coconut source)
            _coconut_match_set_name_stepped = _coconut_sentinel  #431 (line in Coconut source)
            if _coconut_match_temp_70:  #431 (line in Coconut source)
                if TYPE_CHECKING:  #431 (line in Coconut source)
                    _coconut_match_temp_71 = _coconut_match_to_0  #431 (line in Coconut source)
                else:  #431 (line in Coconut source)
                    _coconut_match_temp_71 = _coconut_tuple_getitem(_coconut_match_to_0, _coconut_all_fields)  #431 (line in Coconut source)
                if _coconut.len(_coconut_match_temp_71) >= 1:  #431 (line in Coconut source)
                    _coconut_match_set_name_stepped = _coconut_match_temp_71[0]  #431 (line in Coconut source)
                    _coconut_match_temp_72 = (_coconut.len(_coconut_match_temp_71) <= 1 if _coconut.len(_coconut.getattr(_coconut_match_to_0, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_71) <= _coconut.len(_coconut.getattr(_coconut_match_to_0, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_to_0, "_coconut_data_defaults", {}) and _coconut_match_temp_71[i] == _coconut.getattr(_coconut_match_to_0, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_match_to_0, "__match_args__"))))) if _coconut.hasattr(_coconut_match_to_0, "__match_args__") else _coconut.len(_coconut_match_temp_71) == 1  #431 (line in Coconut source)
                    if _coconut_match_temp_72:  #431 (line in Coconut source)
                        _coconut_match_check_2 = True  #431 (line in Coconut source)
            if _coconut_match_check_2:  #431 (line in Coconut source)
                if _coconut_match_set_name_stepped is not _coconut_sentinel:  #431 (line in Coconut source)
                    stepped = _coconut_match_set_name_stepped  #431 (line in Coconut source)

        if not _coconut_match_check_2:  #431 (line in Coconut source)
            if not _coconut_match_temp_70:  #431 (line in Coconut source)
                if TYPE_CHECKING:  #431 (line in Coconut source)
                    assert _coconut.isinstance(_coconut_match_to_0, Pure)  #431 (line in Coconut source)
                    _coconut_match_temp_68 = _coconut_self_match(Pure, _coconut_match_to_0)  #431 (line in Coconut source)
                else:  #431 (line in Coconut source)
                    _coconut_match_temp_68 = _coconut_self_match(Pure, _coconut_match_to_0)  #431 (line in Coconut source)
                _coconut_match_check_2 = True  #431 (line in Coconut source)
            if _coconut_match_check_2:  #431 (line in Coconut source)
                _coconut_match_check_2 = False  #431 (line in Coconut source)
                if not _coconut_match_check_2 and not TYPE_CHECKING:  #431 (line in Coconut source)
                    _coconut_match_set_name_stepped = _coconut_sentinel  #431 (line in Coconut source)
                    if _coconut_match_temp_68:  #431 (line in Coconut source)
                        _coconut_match_set_name_stepped = _coconut_match_to_0  #431 (line in Coconut source)
                        _coconut_match_check_2 = True  #431 (line in Coconut source)
                    if _coconut_match_check_2:  #431 (line in Coconut source)
                        if _coconut_match_set_name_stepped is not _coconut_sentinel:  #431 (line in Coconut source)
                            stepped = _coconut_match_set_name_stepped  #431 (line in Coconut source)

                if not _coconut_match_check_2:  #431 (line in Coconut source)
                    _coconut_match_set_name_stepped = _coconut_sentinel  #431 (line in Coconut source)
                    if not _coconut_match_temp_68:  #431 (line in Coconut source)
                        _coconut_match_temp_73 = _coconut.getattr(Pure, '__match_args__', ())  # type: _coconut.typing.Any  #431 (line in Coconut source)
                        if _coconut_type(_coconut_match_temp_73) is not _coconut.tuple:  #431 (line in Coconut source)
                            raise _coconut.TypeError("Pure.__match_args__ must be a tuple")  #431 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_73) < 1:  #431 (line in Coconut source)
                            raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Pure' only supports %s)" % (_coconut.len(_coconut_match_temp_73),))  #431 (line in Coconut source)
                        _coconut_match_temp_74 = _coconut.getattr(_coconut_match_to_0, _coconut_match_temp_73[0], _coconut_sentinel)  #431 (line in Coconut source)
                        if _coconut_match_temp_74 is not _coconut_sentinel:  #431 (line in Coconut source)
                            _coconut_match_set_name_stepped = _coconut_match_temp_74  #431 (line in Coconut source)
                            _coconut_match_check_2 = True  #431 (line in Coconut source)
                    if _coconut_match_check_2:  #431 (line in Coconut source)
                        if _coconut_match_set_name_stepped is not _coconut_sentinel:  #431 (line in Coconut source)
                            stepped = _coconut_match_set_name_stepped  #431 (line in Coconut source)




    if _coconut_match_check_2:  #431 (line in Coconut source)
        return (stepped.x, stepped.resume(())) if (isinstance)(stepped, Yielded) else None  #432 (line in Coconut source)
    raise TypeError("Pipes.Prelude.toList: the producer has effects (use toListM)")  #433 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_uncons)  #430 (line in Coconut source)


@_coconut_tco  #436 (line in Coconut source)
def head(p: Producer[T.Any, T.Any]) -> T.Any:  #436 (line in Coconut source)
    """
    head :: Monad m => Producer a m () -> m (Maybe a)
    """  #439 (line in Coconut source)
    return _coconut_tail_call_of(runEffect)((bind)(step(p), (lambda stepped: pure(Just(stepped.x) if (isinstance)(stepped, Yielded) else nothing))))  #440 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(head)  #436 (line in Coconut source)


@_coconut_tco  #443 (line in Coconut source)
def last(p: Producer[T.Any, T.Any]) -> T.Any:  #443 (line in Coconut source)
    """
    last :: Monad m => Producer a m () -> m (Maybe a)
    """  #446 (line in Coconut source)
    return _coconut_tail_call_of(fold)(_coconut_lambda_partial(_pick, lambda _, x: x), nothing, ident, p)  #447 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(last)  #443 (line in Coconut source)


@_coconut_tco  #450 (line in Coconut source)
def find(pred: _coconut.typing.Callable[[T.Any], T.Any], p: Producer[T.Any, T.Any]) -> T.Any:  #450 (line in Coconut source)
    """
    find :: Monad m => (a -> Bool) -> Producer a m () -> m (Maybe a)
    -- stops at the first match, as do findIndex, any, all, elem, and null
    """  #454 (line in Coconut source)
    return _coconut_tail_call_of(head)(connect(p, filter(pred)))  #455 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(find)  #450 (line in Coconut source)


@_coconut_tco  #458 (line in Coconut source)
def findIndex(pred: _coconut.typing.Callable[[T.Any], T.Any], p: Producer[T.Any, T.Any]) -> T.Any:  #458 (line in Coconut source)
    """
    findIndex :: Monad m => (a -> Bool) -> Producer a m () -> m (Maybe Int)
    """  #461 (line in Coconut source)
    return _coconut_tail_call_of(head)(connect(p, findIndices(pred)))  #462 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(findIndex)  #458 (line in Coconut source)


@_coconut_tco  #465 (line in Coconut source)
def index(n: int, p: Producer[T.Any, T.Any]) -> T.Any:  #465 (line in Coconut source)
    """
    index :: Monad m => Int -> Producer a m () -> m (Maybe a)
    """  #468 (line in Coconut source)
    return _coconut_tail_call_of(head)(connect(p, drop(n)))  #469 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(index)  #465 (line in Coconut source)


def null(p: Producer[T.Any, T.Any]) -> T.Any:  #472 (line in Coconut source)
    """
    null :: Monad m => Producer a m () -> m Bool
    """  #475 (line in Coconut source)
    return fmap(lambda m: m == nothing, head(p))  #476 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(null)  #472 (line in Coconut source)


def any(pred: _coconut.typing.Callable[[T.Any], T.Any], p: Producer[T.Any, T.Any]) -> T.Any:  #479 (line in Coconut source)
    """
    any :: Monad m => (a -> Bool) -> Producer a m () -> m Bool
    """  #482 (line in Coconut source)
    return fmap(lambda m: (isinstance)(m, Just), find(pred, p))  #483 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(any)  #479 (line in Coconut source)


@_coconut_tco  #486 (line in Coconut source)
def all(pred: _coconut.typing.Callable[[T.Any], T.Any], p: Producer[T.Any, T.Any]) -> T.Any:  #486 (line in Coconut source)
    """
    all :: Monad m => (a -> Bool) -> Producer a m () -> m Bool
    """  #489 (line in Coconut source)
    return _coconut_tail_call_of(null)(connect(p, filter(lambda x: not pred(x))))  #490 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(all)  #486 (line in Coconut source)


def and_(p: Producer[T.Any, T.Any]) -> T.Any:  #493 (line in Coconut source)
    """
    and :: Monad m => Producer Bool m () -> m Bool
    """  #496 (line in Coconut source)
    return all(ident, p)  #497 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(and_)  #493 (line in Coconut source)


def or_(p: Producer[T.Any, T.Any]) -> T.Any:  #500 (line in Coconut source)
    """
    or :: Monad m => Producer Bool m () -> m Bool
    """  #503 (line in Coconut source)
    return any(ident, p)  #504 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(or_)  #500 (line in Coconut source)


def elem(x: T.Any, p: Producer[T.Any, T.Any]) -> T.Any:  #507 (line in Coconut source)
    """
    elem :: (Monad m, Eq a) => a -> Producer a m () -> m Bool
    """  #510 (line in Coconut source)
    return any((_coconut_complex_partial(_coconut.operator.eq, {1: x}, 2, ())), p)  #511 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(elem)  #507 (line in Coconut source)


def notElem(x: T.Any, p: Producer[T.Any, T.Any]) -> T.Any:  #514 (line in Coconut source)
    """
    notElem :: (Monad m, Eq a) => a -> Producer a m () -> m Bool
    """  #517 (line in Coconut source)
    return all((_coconut_complex_partial(_coconut.operator.ne, {1: x}, 2, ())), p)  #518 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(notElem)  #514 (line in Coconut source)


@_coconut_tco  #521 (line in Coconut source)
def length(p: Producer[T.Any, T.Any]) -> T.Any:  #521 (line in Coconut source)
    """
    length :: Monad m => Producer a m () -> m Int
    """  #524 (line in Coconut source)
    return _coconut_tail_call_of(fold)(lambda n, _: n + 1, 0, ident, p)  #525 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(length)  #521 (line in Coconut source)


@_coconut_tco  #528 (line in Coconut source)
def sum(p: Producer[T.Any, T.Any]) -> T.Any:  #528 (line in Coconut source)
    """
    sum :: (Monad m, Num a) => Producer a m () -> m a
    """  #531 (line in Coconut source)
    return _coconut_tail_call_of(fold)((_coconut.operator.add), 0, ident, p)  #532 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sum)  #528 (line in Coconut source)


@_coconut_tco  #535 (line in Coconut source)
def product(p: Producer[T.Any, T.Any]) -> T.Any:  #535 (line in Coconut source)
    """
    product :: (Monad m, Num a) => Producer a m () -> m a
    """  #538 (line in Coconut source)
    return _coconut_tail_call_of(fold)((_coconut.operator.mul), 1, ident, p)  #539 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(product)  #535 (line in Coconut source)


@_coconut_tco  #542 (line in Coconut source)
def maximum(p: Producer[T.Any, T.Any]) -> T.Any:  #542 (line in Coconut source)
    """
    maximum :: (Monad m, Ord a) => Producer a m () -> m (Maybe a)
    """  #545 (line in Coconut source)
    return _coconut_tail_call_of(fold)(_coconut_partial(_pick, max), nothing, ident, p)  #546 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maximum)  #542 (line in Coconut source)


@_coconut_tco  #549 (line in Coconut source)
def minimum(p: Producer[T.Any, T.Any]) -> T.Any:  #549 (line in Coconut source)
    """
    minimum :: (Monad m, Ord a) => Producer a m () -> m (Maybe a)
    """  #552 (line in Coconut source)
    return _coconut_tail_call_of(fold)(_coconut_partial(_pick, min), nothing, ident, p)  #553 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(minimum)  #549 (line in Coconut source)


if TYPE_CHECKING:  #556 (line in Coconut source)
    @_coconut_tco  #556 (line in Coconut source)
    def _pick(choose: _coconut.typing.Callable[[T.Any, T.Any], T.Any], acc: Maybe[T.Any], x: T.Any) -> Maybe[T.Any]:  #556 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #556 (line in Coconut source)
else:  #556 (line in Coconut source)
    @_coconut_tco  #556 (line in Coconut source)
    @_coconut_mark_as_match  #557 (line in Coconut source)
    def _pick(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #556 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #556 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #556 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #556 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #556 (line in Coconut source)
        if TYPE_CHECKING:  #556 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #556 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #556 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #556 (line in Coconut source)
        if not _coconut_match_check_3:  #558 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #558 (line in Coconut source)
            _coconut_match_set_name_choose = _coconut_sentinel  #558 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #558 (line in Coconut source)
            if TYPE_CHECKING:  #558 (line in Coconut source)
                _coconut_match_temp_75 = _coconut_sentinel  #558 (line in Coconut source)
                _coconut_match_temp_76 = _coconut_sentinel  #558 (line in Coconut source)
                _coconut_match_temp_77 = False  # type: _coconut.bool  #558 (line in Coconut source)
                choose = _coconut_sentinel  #558 (line in Coconut source)
                x = _coconut_sentinel  #558 (line in Coconut source)
                best = _coconut_sentinel  #558 (line in Coconut source)
            if (2 <= _coconut_match_args_len <= 3) and ("choose" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #558 (line in Coconut source)
                _coconut_match_temp_78 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("choose")  #558 (line in Coconut source)
                _coconut_match_temp_75 = _coconut_match_args[1]  #558 (line in Coconut source)
                _coconut_match_temp_79 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #558 (line in Coconut source)
                _coconut_match_set_name_choose = _coconut_match_temp_78  #558 (line in Coconut source)
                _coconut_match_temp_80 = Just  #558 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_79  #558 (line in Coconut source)
                if (TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_75, _coconut_match_temp_80)):  #558 (line in Coconut source)
                    _coconut_match_temp_76 = _coconut.getattr(_coconut_match_temp_80, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_80, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_80)  #558 (line in Coconut source)
                    if not _coconut_match_kwargs:  #558 (line in Coconut source)
                        _coconut_match_check_3 = True  #558 (line in Coconut source)
            if _coconut_match_check_3:  #558 (line in Coconut source)
                _coconut_match_check_3 = False  #558 (line in Coconut source)
                if not _coconut_match_check_3 and not TYPE_CHECKING:  #558 (line in Coconut source)
                    _coconut_match_set_name_best = _coconut_sentinel  #558 (line in Coconut source)
                    if _coconut_match_temp_76:  #558 (line in Coconut source)
                        if TYPE_CHECKING:  #558 (line in Coconut source)
                            _coconut_match_temp_81 = _coconut_match_temp_75  #558 (line in Coconut source)
                        else:  #558 (line in Coconut source)
                            _coconut_match_temp_81 = _coconut_tuple_getitem(_coconut_match_temp_75, _coconut_all_fields)  #558 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_81) >= 1:  #558 (line in Coconut source)
                            _coconut_match_set_name_best = _coconut_match_temp_81[0]  #558 (line in Coconut source)
                            _coconut_match_temp_82 = (_coconut.len(_coconut_match_temp_81) <= 1 if _coconut.len(_coconut.getattr(_coconut_match_temp_75, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_81) <= _coconut.len(_coconut.getattr(_coconut_match_temp_75, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_75, "_coconut_data_defaults", {}) and _coconut_match_temp_81[i] == _coconut.getattr(_coconut_match_temp_75, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_match_temp_75, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_75, "__match_args__") else _coconut.len(_coconut_match_temp_81) == 1  #558 (line in Coconut source)
                            if _coconut_match_temp_82:  #558 (line in Coconut source)
                                _coconut_match_check_3 = True  #558 (line in Coconut source)
                    if _coconut_match_check_3:  #558 (line in Coconut source)
                        if _coconut_match_set_name_best is not _coconut_sentinel:  #558 (line in Coconut source)
                            best = _coconut_match_set_name_best  #558 (line in Coconut source)

                if not _coconut_match_check_3:  #558 (line in Coconut source)
                    if not _coconut_match_temp_76:  #558 (line in Coconut source)
                        if TYPE_CHECKING:  #558 (line in Coconut source)
                            assert _coconut.isinstance(_coconut_match_temp_75, Just)  #558 (line in Coconut source)
                            _coconut_match_temp_77 = _coconut_self_match(Just, _coconut_match_temp_75)  #558 (line in Coconut source)
                        else:  #558 (line in Coconut source)
                            _coconut_match_temp_77 = _coconut_self_match(Just, _coconut_match_temp_75)  #558 (line in Coconut source)
                        _coconut_match_check_3 = True  #558 (line in Coconut source)
                    if _coconut_match_check_3:  #558 (line in Coconut source)
                        _coconut_match_check_3 = False  #558 (line in Coconut source)
                        if not _coconut_match_check_3 and not TYPE_CHECKING:  #558 (line in Coconut source)
                            _coconut_match_set_name_best = _coconut_sentinel  #558 (line in Coconut source)
                            if _coconut_match_temp_77:  #558 (line in Coconut source)
                                _coconut_match_set_name_best = _coconut_match_temp_75  #558 (line in Coconut source)
                                _coconut_match_check_3 = True  #558 (line in Coconut source)
                            if _coconut_match_check_3:  #558 (line in Coconut source)
                                if _coconut_match_set_name_best is not _coconut_sentinel:  #558 (line in Coconut source)
                                    best = _coconut_match_set_name_best  #558 (line in Coconut source)

                        if not _coconut_match_check_3:  #558 (line in Coconut source)
                            _coconut_match_set_name_best = _coconut_sentinel  #558 (line in Coconut source)
                            if not _coconut_match_temp_77:  #558 (line in Coconut source)
                                _coconut_match_temp_83 = _coconut.getattr(Just, '__match_args__', ())  # type: _coconut.typing.Any  #558 (line in Coconut source)
                                if _coconut_type(_coconut_match_temp_83) is not _coconut.tuple:  #558 (line in Coconut source)
                                    raise _coconut.TypeError("Just.__match_args__ must be a tuple")  #558 (line in Coconut source)
                                if _coconut.len(_coconut_match_temp_83) < 1:  #558 (line in Coconut source)
                                    raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Just' only supports %s)" % (_coconut.len(_coconut_match_temp_83),))  #558 (line in Coconut source)
                                _coconut_match_temp_84 = _coconut.getattr(_coconut_match_temp_75, _coconut_match_temp_83[0], _coconut_sentinel)  #558 (line in Coconut source)
                                if _coconut_match_temp_84 is not _coconut_sentinel:  #558 (line in Coconut source)
                                    _coconut_match_set_name_best = _coconut_match_temp_84  #558 (line in Coconut source)
                                    _coconut_match_check_3 = True  #558 (line in Coconut source)
                            if _coconut_match_check_3:  #558 (line in Coconut source)
                                if _coconut_match_set_name_best is not _coconut_sentinel:  #558 (line in Coconut source)
                                    best = _coconut_match_set_name_best  #558 (line in Coconut source)




            if _coconut_match_check_3:  #558 (line in Coconut source)
                if _coconut_match_set_name_choose is not _coconut_sentinel:  #558 (line in Coconut source)
                    choose = _coconut_match_set_name_choose  #558 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #558 (line in Coconut source)
                    x = _coconut_match_set_name_x  #558 (line in Coconut source)

            if _coconut_match_check_3:  #558 (line in Coconut source)

                    return _coconut_tail_call_of(Just)(choose(best, x))  #558 (line in Coconut source)

        if not _coconut_match_check_3:  #559 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #559 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #559 (line in Coconut source)
            if TYPE_CHECKING:  #559 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #559 (line in Coconut source)
                x = _coconut_sentinel  #559 (line in Coconut source)
            if (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #559 (line in Coconut source)
                _coconut_match_temp_85 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #559 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_85  #559 (line in Coconut source)
                if not _coconut_match_kwargs:  #559 (line in Coconut source)
                    _coconut_match_check_3 = True  #559 (line in Coconut source)
            if _coconut_match_check_3:  #559 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #559 (line in Coconut source)
                    x = _coconut_match_set_name_x  #559 (line in Coconut source)

            if _coconut_match_check_3:  #559 (line in Coconut source)

                    return _coconut_tail_call_of(Just)(x)  #559 (line in Coconut source)



        if _coconut_match_check_3 is False:  #556 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _pick:', _coconut_match_args)  #556 (line in Coconut source)




__all__ = ["repeatM", "replicateM", "unfoldr", "fromHandle", "stdinLn", "readLn", "mapM_", "toHandle", "stdoutLn", "print", "drain", "map", "mapM", "sequence", "wither", "mapMaybe", "mapFoldable", "concat", "filter", "filterM", "take", "takewhile", "takeWhile", "takeWhile_", "drop", "dropwhile", "dropWhile", "scan", "scanM", "findIndices", "elemIndices", "chain", "read", "show", "tee", "zipWith", "zip", "fold_", "fold", "foldM_", "foldM", "toListM", "toListM_", "toList", "head", "last", "find", "findIndex", "index", "null", "any", "all", "and_", "or_", "elem", "notElem", "length", "sum", "product", "maximum", "minimum"]  #562 (line in Coconut source)
