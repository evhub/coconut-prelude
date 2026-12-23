#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x6ce104dc

# Compiled with Coconut version 3.4.0-post_dev36
# This file was compiled from ../../../../prelude-source/Test/Hspec/Core/Hooks.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Test.Hspec.Core.Hooks: what runs before, after, and around examples, and
where the argument of an example comes from:

    describe("a queue",
        before(newQueue,
            it("starts empty", q => isEmpty(q) `shouldReturn` True),
            it("gives back what it's given", q => (push(q, 1) `seqM` pop(q)) `shouldReturn` 1),
        ),
    )

before, after, and around run for every example; beforeAll, afterAll, and
aroundAll once for all of them. The specs come last, as many as there are.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev36', '39', True)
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



if TYPE_CHECKING:  #16 (line in Coconut source)
    import typing as T  #16 (line in Coconut source)
else:  #16 (line in Coconut source)
    try:  #16 (line in Coconut source)
        T = _coconut.typing  #16 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #16 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #16 (line in Coconut source)

from prelude.base.classes import bind  #18 (line in Coconut source)
from prelude.base.classes import pure  #18 (line in Coconut source)
from prelude.base.classes import seqM  #18 (line in Coconut source)
from prelude.base.do_notation import do  #19 (line in Coconut source)
from prelude.base.io import IO  #20 (line in Coconut source)
from prelude.base.types import Maybe  #21 (line in Coconut source)
from prelude.base.types import Just  #21 (line in Coconut source)
from prelude.base.types import Either  #21 (line in Coconut source)
from prelude.base.types import Left  #21 (line in Coconut source)
from prelude.base.types import Right  #21 (line in Coconut source)
from prelude.base.types import Unit  #21 (line in Coconut source)
from prelude.base.types import nothing  #21 (line in Coconut source)
from prelude.Control.Concurrent import forkFinally  #22 (line in Coconut source)
from prelude.Control.Concurrent.MVar import MVar  #23 (line in Coconut source)
from prelude.Control.Concurrent.MVar import newMVar  #23 (line in Coconut source)
from prelude.Control.Concurrent.MVar import newEmptyMVar  #23 (line in Coconut source)
from prelude.Control.Concurrent.MVar import takeMVar  #23 (line in Coconut source)
from prelude.Control.Concurrent.MVar import putMVar  #23 (line in Coconut source)
from prelude.Control.Concurrent.MVar import readMVar  #23 (line in Coconut source)
from prelude.Control.Concurrent.MVar import tryPutMVar  #23 (line in Coconut source)
from prelude.Control.Concurrent.MVar import isEmptyMVar  #23 (line in Coconut source)
from prelude.Control.Concurrent.MVar import modifyMVar  #23 (line in Coconut source)
from prelude.Control.Exception import finally_  #26 (line in Coconut source)
from prelude.Control.Exception import throwIO  #26 (line in Coconut source)
from prelude.Control.Exception import try_  #26 (line in Coconut source)
from prelude.Test.Hspec.Core.Spec import Spec  #27 (line in Coconut source)
from prelude.Test.Hspec.Core.Spec import NodeWithCleanup  #27 (line in Coconut source)
from prelude.Test.Hspec.Core.Spec import PendingException  #27 (line in Coconut source)
from prelude.Test.Hspec.Core.Spec import mapSpecForest  #27 (line in Coconut source)
from prelude.Test.Hspec.Core.Spec import mapSpecItem_  #27 (line in Coconut source)
from prelude.Test.Hspec.Core.Spec import runIO  #27 (line in Coconut source)


#: type ActionWith a = a -> IO ()
if TYPE_CHECKING:  #33 (line in Coconut source)
    ActionWith = _coconut.TypeAliasType("ActionWith", '_coconut.typing.Callable[[T.Any], IO[T.Any]]')  # type: _coconut.typing.TypeAlias  #33 (line in Coconut source)
else:  #33 (line in Coconut source)
    ActionWith = _coconut_type_alias('ActionWith', '_coconut.typing.Callable[[T.Any], IO[T.Any]]', _coconut.globals())  #33 (line in Coconut source)



@_coconut_tco  #36 (line in Coconut source)
def aroundWith(action: _coconut.typing.Callable[[ActionWith], ActionWith], *specs: Spec) -> Spec:  #36 (line in Coconut source)
    """
    aroundWith :: (ActionWith a -> ActionWith b) -> SpecWith a -> SpecWith b
    -- wraps every example in something that can change its argument
    """  #40 (line in Coconut source)
    return _coconut_tail_call_of(mapSpecItem_)(lambda item: item._replace(itemExample=lambda ps, hook: item.itemExample(ps, _coconut_base_compose(action, (hook, 0, False)))), *specs)  #41 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(aroundWith)  #36 (line in Coconut source)


@_coconut_tco  #44 (line in Coconut source)
def around(action: _coconut.typing.Callable[[ActionWith], IO[T.Any]], *specs: Spec) -> Spec:  #44 (line in Coconut source)
    """
    around :: (ActionWith a -> IO ()) -> SpecWith a -> Spec
    -- e.g. around(withFile$("data.txt", ReadMode()), it("...", handle => ...))
    """  #48 (line in Coconut source)
    return _coconut_tail_call_of(aroundWith)(lambda run: lambda _: action(run), *specs)  #49 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(around)  #44 (line in Coconut source)


@_coconut_tco  #52 (line in Coconut source)
def around_(action: _coconut.typing.Callable[[IO[T.Any]], IO[T.Any]], *specs: Spec) -> Spec:  #52 (line in Coconut source)
    """
    around_ :: (IO () -> IO ()) -> SpecWith a -> SpecWith a
    """  #55 (line in Coconut source)
    return _coconut_tail_call_of(aroundWith)(lambda run: _coconut_base_compose(run, (action, 0, False)), *specs)  #56 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(around_)  #52 (line in Coconut source)


@_coconut_tco  #59 (line in Coconut source)
def before(action: IO[T.Any], *specs: Spec) -> Spec:  #59 (line in Coconut source)
    """
    before :: IO a -> SpecWith a -> Spec
    -- runs action before every example, which gets its result
    """  #63 (line in Coconut source)
    return _coconut_tail_call_of(around)(_coconut_partial(bind, action), *specs)  #64 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(before)  #59 (line in Coconut source)


@_coconut_tco  #67 (line in Coconut source)
def before_(action: IO[T.Any], *specs: Spec) -> Spec:  #67 (line in Coconut source)
    """
    before_ :: IO () -> SpecWith a -> SpecWith a
    """  #70 (line in Coconut source)
    return _coconut_tail_call_of(around_)(_coconut_partial(seqM, action), *specs)  #71 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(before_)  #67 (line in Coconut source)


@_coconut_tco  #74 (line in Coconut source)
def beforeWith(action: _coconut.typing.Callable[[T.Any], IO[T.Any]], *specs: Spec) -> Spec:  #74 (line in Coconut source)
    """
    beforeWith :: (b -> IO a) -> SpecWith a -> SpecWith b
    """  #77 (line in Coconut source)
    return _coconut_tail_call_of(aroundWith)(lambda run: lambda x: (bind)(action(x), run), *specs)  #78 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(beforeWith)  #74 (line in Coconut source)


@_coconut_tco  #81 (line in Coconut source)
def after(action: ActionWith, *specs: Spec) -> Spec:  #81 (line in Coconut source)
    """
    after :: ActionWith a -> SpecWith a -> SpecWith a
    -- runs action after every example, even one that fails
    """  #85 (line in Coconut source)
    return _coconut_tail_call_of(aroundWith)(lambda run: lambda x: (finally_)(run(x), action(x)), *specs)  #86 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(after)  #81 (line in Coconut source)


@_coconut_tco  #89 (line in Coconut source)
def after_(action: IO[T.Any], *specs: Spec) -> Spec:  #89 (line in Coconut source)
    """
    after_ :: IO () -> SpecWith a -> SpecWith a
    """  #92 (line in Coconut source)
    return _coconut_tail_call_of(after)(const(action), *specs)  #93 (line in Coconut source)


# Once for all of the examples:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(after_)  #89 (line in Coconut source)


if TYPE_CHECKING:  #99 (line in Coconut source)
    _Memo = _coconut.TypeAliasType("_Memo", 'Maybe[Either[BaseException, T.Any]]')  # type: _coconut.typing.TypeAlias  #99 (line in Coconut source)
else:  #99 (line in Coconut source)
    _Memo = _coconut_type_alias('_Memo', 'Maybe[Either[BaseException, T.Any]]', _coconut.globals())  #99 (line in Coconut source)



@_coconut_tco  #102 (line in Coconut source)
def _memoize(name: str, memo: MVar[_Memo], action: IO[T.Any]) -> IO[T.Any]:  #102 (line in Coconut source)
    """
    action, which runs only the first time. If it failed then, the later
    examples are pending, since the first one has already said why.
    """  #106 (line in Coconut source)
    return _coconut_tail_call_of((bind))(modifyMVar(memo, _coconut_partial(_run_once, name, action)), _get)  #107 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_memoize)  #102 (line in Coconut source)


if TYPE_CHECKING:  #110 (line in Coconut source)
    @_coconut_tco  #110 (line in Coconut source)
    def _get(result: Either[BaseException, T.Any]) -> IO[T.Any]:  #110 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #112 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #113 (line in Coconut source)
        if _coconut.isinstance(result, Left):  #112 (line in Coconut source)
            err = _coconut.fields_of(Left)(result)[0]  #112 (line in Coconut source)
            return throwIO(err)  #112 (line in Coconut source)
        if _coconut.isinstance(result, Right):  #113 (line in Coconut source)
            x = _coconut.fields_of(Right)(result)[0]  #113 (line in Coconut source)
            return IO.__pure__(x)  #113 (line in Coconut source)


        raise _coconut.NotImplementedError  #110 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_0(result: Either[BaseException, T.Any]) -> None:  #110 (line in Coconut source)
        if _coconut.isinstance(result, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(result, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #110 (line in Coconut source)
            pass  #110 (line in Coconut source)
        else:  #110 (line in Coconut source)
            _coconut.match_must_be_total(result)  #110 (line in Coconut source)

else:  #110 (line in Coconut source)
    @_coconut_tco  #110 (line in Coconut source)
    @_coconut_match_params('1 result', {"result": 'Either[BaseException, T.Any]', "return": 'IO[T.Any]'})  #111 (line in Coconut source)
    def _get(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #110 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #110 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #110 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #110 (line in Coconut source)
        if not _coconut_match_check_0:  #112 (line in Coconut source)
            if _coconut_match_args_len == 1:  #112 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #112 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Left):  #112 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, Left, 'Left', 1)  # type: _coconut_matched_fields  #112 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #112 (line in Coconut source)
                        _coconut_match_set_name_err = _coconut_match_temp_1[0]  #112 (line in Coconut source)
                        if not _coconut_match_kwargs:  #112 (line in Coconut source)
                            _coconut_match_check_0 = True  #112 (line in Coconut source)
            if _coconut_match_check_0:  #112 (line in Coconut source)
                err = _coconut_match_set_name_err  #112 (line in Coconut source)

                return _coconut_tail_call_of(throwIO)(err)  #112 (line in Coconut source)

        if not _coconut_match_check_0:  #113 (line in Coconut source)
            if _coconut_match_args_len == 1:  #113 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #113 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, Right):  #113 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, Right, 'Right', 1)  # type: _coconut_matched_fields  #113 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #113 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_3[0]  #113 (line in Coconut source)
                        if not _coconut_match_kwargs:  #113 (line in Coconut source)
                            _coconut_match_check_0 = True  #113 (line in Coconut source)
            if _coconut_match_check_0:  #113 (line in Coconut source)
                x = _coconut_match_set_name_x  #113 (line in Coconut source)

                return _coconut_tail_call_of(IO.__pure__)(x)  #113 (line in Coconut source)



        if _coconut_match_check_0 is False:  #110 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _get:', _coconut_match_args, _coconut_match_kwargs)  #110 (line in Coconut source)




if TYPE_CHECKING:  #116 (line in Coconut source)
    @_coconut_tco  #116 (line in Coconut source)
    def _run_once(name: str, action: IO[T.Any], memo: _Memo) -> IO[(_coconut.typing.Tuple[_Memo, Either[BaseException, T.Any]])]:  #116 (line in Coconut source)

        _coconut_case_fields_2 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #118 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #118 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #121 (line in Coconut source)
        if _coconut.isinstance(memo, Just) and _coconut.bool():  #118 (line in Coconut source)
            _coconut_case_item_0 = _coconut.fields_of(Just)(memo)[0]  #118 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, Left)  #118 (line in Coconut source)
            return throwIO(  #118 (line in Coconut source)
                PendingException(nothing, Just(f"exception in {name}-hook (see previous failure)")))  #119 (line in Coconut source)
        if _coconut.isinstance(memo, Just):  #121 (line in Coconut source)
            _coconut_case_result_0 = _coconut_sentinel  #121 (line in Coconut source)
            _coconut_case_memo_0 = memo  #121 (line in Coconut source)
            return IO.__pure__((_coconut_case_memo_0, _coconut_case_result_0))  #121 (line in Coconut source)
        return (bind)(try_(action), (lambda result: pure((Just(result), result))))  #122 (line in Coconut source)


#: newMVar Nothing
else:  #116 (line in Coconut source)
    @_coconut_tco  #116 (line in Coconut source)
    @_coconut_match_params('0 name, action, memo', {"name": 'str', "action": 'IO[T.Any]', "memo": '_Memo', "return": 'IO[(_coconut.typing.Tuple[_Memo, Either[BaseException, T.Any]])]'})  #117 (line in Coconut source)
    def _run_once(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #116 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #116 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #116 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #116 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #116 (line in Coconut source)
        if not _coconut_match_check_1:  #118 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("name" not in _coconut_match_kwargs):  #118 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_args[0]  #118 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[2]  #118 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, Just):  #118 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, Just, 'Just', 1)  # type: _coconut_matched_fields  #118 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #118 (line in Coconut source)
                        _coconut_match_temp_6 = _coconut_match_temp_5[0]  #118 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_6, Left):  #118 (line in Coconut source)
                            _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, Left, 'Left', 1)  # type: _coconut_matched_fields  #118 (line in Coconut source)
                            if _coconut_match_temp_7 is not None:  #118 (line in Coconut source)
                                if not _coconut_match_kwargs:  #118 (line in Coconut source)
                                    _coconut_match_check_1 = True  #118 (line in Coconut source)
            if _coconut_match_check_1:  #118 (line in Coconut source)
                name = _coconut_match_set_name_name  #118 (line in Coconut source)

                return _coconut_tail_call_of(throwIO)(  #118 (line in Coconut source)
                    PendingException(nothing, Just(f"exception in {name}-hook (see previous failure)")))  #119 (line in Coconut source)

        if not _coconut_match_check_1:  #121 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #121 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("memo" in _coconut_match_kwargs)):  #121 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("memo")  #121 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, Just):  #121 (line in Coconut source)
                    _coconut_match_set_name_memo = _coconut_match_temp_8  #121 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, Just, 'Just', 1)  # type: _coconut_matched_fields  #121 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #121 (line in Coconut source)
                        _coconut_match_set_name_result = _coconut_match_temp_9[0]  #121 (line in Coconut source)
                        if not _coconut_match_kwargs:  #121 (line in Coconut source)
                            _coconut_match_check_1 = True  #121 (line in Coconut source)
            if _coconut_match_check_1:  #121 (line in Coconut source)
                memo = _coconut_match_set_name_memo  #121 (line in Coconut source)
                result = _coconut_match_set_name_result  #121 (line in Coconut source)

                return _coconut_tail_call_of(IO.__pure__)((memo, result))  #121 (line in Coconut source)

        if not _coconut_match_check_1:  #122 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #122 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("action" not in _coconut_match_kwargs):  #122 (line in Coconut source)
                _coconut_match_set_name_action = _coconut_match_args[1]  #122 (line in Coconut source)
                if not _coconut_match_kwargs:  #122 (line in Coconut source)
                    _coconut_match_check_1 = True  #122 (line in Coconut source)
            if _coconut_match_check_1:  #122 (line in Coconut source)
                action = _coconut_match_set_name_action  #122 (line in Coconut source)

                return _coconut_tail_call_of((bind))(try_(action), (lambda result: pure((Just(result), result))))  #122 (line in Coconut source)




        if _coconut_match_check_1 is False:  #116 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _run_once:', _coconut_match_args, _coconut_match_kwargs)  #116 (line in Coconut source)




_new_memo: IO[MVar[_Memo]] = newMVar(nothing)  #126 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #126 (line in Coconut source)


@_coconut_tco  #129 (line in Coconut source)
def beforeAll(action: IO[T.Any], *specs: Spec) -> Spec:  #129 (line in Coconut source)
    """
    beforeAll :: HasCallStack => IO a -> SpecWith a -> Spec
    -- runs action before the first of the examples, which all get its result
    """  #133 (line in Coconut source)
    return _coconut_tail_call_of((bind))(runIO(_new_memo), (lambda memo: before(_memoize("beforeAll", memo, action), *specs)))  #134 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(beforeAll)  #129 (line in Coconut source)


@_coconut_tco  #137 (line in Coconut source)
def beforeAll_(action: IO[T.Any], *specs: Spec) -> Spec:  #137 (line in Coconut source)
    """
    beforeAll_ :: HasCallStack => IO () -> SpecWith a -> SpecWith a
    """  #140 (line in Coconut source)
    return _coconut_tail_call_of((bind))(runIO(_new_memo), (lambda memo: before_(_memoize("beforeAll_", memo, action), *specs)))  #141 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(beforeAll_)  #137 (line in Coconut source)


@_coconut_tco  #144 (line in Coconut source)
def beforeAllWith(action: _coconut.typing.Callable[[T.Any], IO[T.Any]], *specs: Spec) -> Spec:  #144 (line in Coconut source)
    """
    beforeAllWith :: HasCallStack => (b -> IO a) -> SpecWith a -> SpecWith b
    """  #147 (line in Coconut source)
    return _coconut_tail_call_of((bind))(runIO(_new_memo), (lambda memo: beforeWith(lambda x: _memoize("beforeAllWith", memo, action(x)), *specs)))  #148 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(beforeAllWith)  #144 (line in Coconut source)


@_coconut_tco  #151 (line in Coconut source)
def afterAll(action: ActionWith, *specs: Spec) -> Spec:  #151 (line in Coconut source)
    """
    afterAll :: HasCallStack => ActionWith a -> SpecWith a -> SpecWith a
    -- runs action after the last of the examples
    """  #155 (line in Coconut source)
    return _coconut_tail_call_of(aroundAllWith)(lambda run: lambda x: (seqM)(run(x), action(x)), *specs)  #156 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(afterAll)  #151 (line in Coconut source)


@_coconut_tco  #159 (line in Coconut source)
def afterAll_(action: IO[T.Any], *specs: Spec) -> Spec:  #159 (line in Coconut source)
    """
    afterAll_ :: HasCallStack => IO () -> SpecWith a -> SpecWith a
    """  #162 (line in Coconut source)
    return _coconut_tail_call_of(mapSpecForest)(lambda forest: (NodeWithCleanup(action, forest),), *specs)  #163 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(afterAll_)  #159 (line in Coconut source)


@_coconut_tco  #166 (line in Coconut source)
def aroundAll(action: _coconut.typing.Callable[[ActionWith], IO[T.Any]], *specs: Spec) -> Spec:  #166 (line in Coconut source)
    """
    aroundAll :: HasCallStack => (ActionWith a -> IO ()) -> SpecWith a -> Spec
    """  #169 (line in Coconut source)
    return _coconut_tail_call_of(aroundAllWith)(lambda run: lambda _: action(run), *specs)  #170 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(aroundAll)  #166 (line in Coconut source)


@_coconut_tco  #173 (line in Coconut source)
def aroundAll_(action: _coconut.typing.Callable[[IO[T.Any]], IO[T.Any]], *specs: Spec) -> Spec:  #173 (line in Coconut source)
    """
    aroundAll_ :: HasCallStack => (IO () -> IO ()) -> SpecWith a -> SpecWith a
    """  #176 (line in Coconut source)
    @_coconut_tco  #177 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #177 (line in Coconut source)
    def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #177 (line in Coconut source)
        _coconut_match_check_2 = False  #177 (line in Coconut source)
        if TYPE_CHECKING:  #177 (line in Coconut source)
            _coconut_match_set_name_acquire = _coconut_sentinel  #177 (line in Coconut source)
            _coconut_match_set_name_release = _coconut_sentinel  #177 (line in Coconut source)
            acquire = _coconut_sentinel  #177 (line in Coconut source)
            release = _coconut_sentinel  #177 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #178 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #177 (line in Coconut source)
        if _coconut_match_args_len == 1:  #177 (line in Coconut source)
            _coconut_match_temp_10 = _coconut_match_args[0]  #177 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list) or _coconut.isinstance(_coconut_match_temp_10, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_10) == 2):  #177 (line in Coconut source)
                _coconut_match_set_name_acquire = _coconut_match_temp_10[0]  #177 (line in Coconut source)
                _coconut_match_set_name_release = _coconut_match_temp_10[1]  #177 (line in Coconut source)
                if not _coconut_match_kwargs:  #177 (line in Coconut source)
                    _coconut_match_check_2 = True  #177 (line in Coconut source)
        if _coconut_match_check_2:  #177 (line in Coconut source)
            acquire = _coconut_match_set_name_acquire  #177 (line in Coconut source)
            release = _coconut_match_set_name_release  #177 (line in Coconut source)
        if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_10, _coconut.str_like_types)):  #177 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((acquire, release)) => beforeAll_(acquire(()), afterAll_(release, *specs))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #177 (line in Coconut source)
        if _coconut_match_check_2 is False:  #177 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((acquire, release)) => beforeAll_(acquire(()), afterAll_(release, *specs))', _coconut_match_args, _coconut_match_kwargs)  #177 (line in Coconut source)
        return _coconut_tail_call_of(beforeAll_)(acquire(()), afterAll_(release, *specs))  #178 (line in Coconut source)

    return _coconut_tail_call_of((bind))(runIO(decompose(lambda run: _coconut_base_compose(run, (action, 0, False)))), (_coconut_lambda_0))  #177 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(aroundAll_)  #173 (line in Coconut source)


@_coconut_tco  #182 (line in Coconut source)
def aroundAllWith(action: _coconut.typing.Callable[[ActionWith], ActionWith], *specs: Spec) -> Spec:  #182 (line in Coconut source)
    """
    aroundAllWith :: HasCallStack => (ActionWith a -> ActionWith b) -> SpecWith a -> SpecWith b
    """  #185 (line in Coconut source)
    @_coconut_tco  #186 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #186 (line in Coconut source)
    def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #186 (line in Coconut source)
        _coconut_match_check_3 = False  #186 (line in Coconut source)
        if TYPE_CHECKING:  #186 (line in Coconut source)
            _coconut_match_set_name_acquire = _coconut_sentinel  #186 (line in Coconut source)
            _coconut_match_set_name_release = _coconut_sentinel  #186 (line in Coconut source)
            acquire = _coconut_sentinel  #186 (line in Coconut source)
            release = _coconut_sentinel  #186 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #187 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #186 (line in Coconut source)
        if _coconut_match_args_len == 1:  #186 (line in Coconut source)
            _coconut_match_temp_11 = _coconut_match_args[0]  #186 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_11, _coconut.list) or _coconut.isinstance(_coconut_match_temp_11, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_11) == 2):  #186 (line in Coconut source)
                _coconut_match_set_name_acquire = _coconut_match_temp_11[0]  #186 (line in Coconut source)
                _coconut_match_set_name_release = _coconut_match_temp_11[1]  #186 (line in Coconut source)
                if not _coconut_match_kwargs:  #186 (line in Coconut source)
                    _coconut_match_check_3 = True  #186 (line in Coconut source)
        if _coconut_match_check_3:  #186 (line in Coconut source)
            acquire = _coconut_match_set_name_acquire  #186 (line in Coconut source)
            release = _coconut_match_set_name_release  #186 (line in Coconut source)
        if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_11, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_11, _coconut.str_like_types)):  #186 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((acquire, release)) => beforeAllWith(acquire, afterAll_(release, *specs))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #186 (line in Coconut source)
        if _coconut_match_check_3 is False:  #186 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((acquire, release)) => beforeAllWith(acquire, afterAll_(release, *specs))', _coconut_match_args, _coconut_match_kwargs)  #186 (line in Coconut source)
        return _coconut_tail_call_of(beforeAllWith)(acquire, afterAll_(release, *specs))  #187 (line in Coconut source)

    return _coconut_tail_call_of((bind))(runIO(decompose(action)), (_coconut_lambda_1))  #186 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(aroundAllWith)  #182 (line in Coconut source)


@_coconut_tco  #191 (line in Coconut source)
def mapSubject(func: _coconut.typing.Callable[[T.Any], T.Any], *specs: Spec) -> Spec:  #191 (line in Coconut source)
    """
    mapSubject :: (b -> a) -> SpecWith a -> SpecWith b
    -- changes the argument that the examples get
    """  #195 (line in Coconut source)
    return _coconut_tail_call_of(aroundWith)(lambda run: _coconut_base_compose(func, (run, 0, False)), *specs)  #196 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapSubject)  #191 (line in Coconut source)


@_coconut_tco  #199 (line in Coconut source)
def ignoreSubject(*specs: Spec) -> Spec:  #199 (line in Coconut source)
    """
    ignoreSubject :: SpecWith () -> SpecWith a
    """  #202 (line in Coconut source)
    return _coconut_tail_call_of(mapSubject)(const(()), *specs)  #203 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ignoreSubject)  #199 (line in Coconut source)


@do  #206 (line in Coconut source)
async def decompose(action: _coconut.typing.Callable[[ActionWith], ActionWith]) -> IO[(_coconut.typing.Tuple[ActionWith, IO[Unit]])]:  #207 (line in Coconut source)
    """
    decompose :: ((a -> IO ()) -> b -> IO ()) -> IO (b -> IO a, IO ())
    -- splits an action that wraps another into what it does before and
    --  what it does after, by running it in a thread that waits in between
    """  #212 (line in Coconut source)
    do_cleanup: MVar[Unit] = await newEmptyMVar  #213 (line in Coconut source)
    acquired: MVar[Either[BaseException, T.Any]] = await newEmptyMVar  #214 (line in Coconut source)
    released: MVar[Either[BaseException, Unit]] = await newEmptyMVar  #215 (line in Coconut source)

    if TYPE_CHECKING:  #217 (line in Coconut source)
        @_coconut_tco  #217 (line in Coconut source)
        def notify(result: Either[BaseException, T.Any]) -> IO[T.Any]:  #217 (line in Coconut source)

            _coconut_case_fields_5 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #219 (line in Coconut source)
            if _coconut.isinstance(result, Left):  #219 (line in Coconut source)
                err = _coconut.fields_of(Left)(result)[0]  #219 (line in Coconut source)
                return (bind)(tryPutMVar(acquired, Left(err)),  #219 (line in Coconut source)
                    (lambda while_acquiring: putMVar(released, Right(()) if while_acquiring else Left(err))))  #220 (line in Coconut source)
            return putMVar(released, Right(()))  #222 (line in Coconut source)

    else:  #217 (line in Coconut source)
        @_coconut_tco  #217 (line in Coconut source)
        @_coconut_match_params('1 result', {"result": 'Either[BaseException, T.Any]', "return": 'IO[T.Any]'}, closure={"Either": lambda: Either, "BaseException": lambda: BaseException, "T": lambda: T, "IO": lambda: IO})  #218 (line in Coconut source)
        def notify(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #217 (line in Coconut source)

            _coconut_match_check_4 = False  # type: _coconut.bool  #217 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #217 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #217 (line in Coconut source)
            if not _coconut_match_check_4:  #219 (line in Coconut source)
                if _coconut_match_args_len == 1:  #219 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[0]  #219 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_12, Left):  #219 (line in Coconut source)
                        _coconut_match_temp_13 = _coconut_match_fields(_coconut_match_temp_12, Left, 'Left', 1)  # type: _coconut_matched_fields  #219 (line in Coconut source)
                        if _coconut_match_temp_13 is not None:  #219 (line in Coconut source)
                            _coconut_match_set_name_err = _coconut_match_temp_13[0]  #219 (line in Coconut source)
                            if not _coconut_match_kwargs:  #219 (line in Coconut source)
                                _coconut_match_check_4 = True  #219 (line in Coconut source)
                if _coconut_match_check_4:  #219 (line in Coconut source)
                    err = _coconut_match_set_name_err  #219 (line in Coconut source)

                    return _coconut_tail_call_of((bind))(tryPutMVar(acquired, Left(err)),  #219 (line in Coconut source)
                        (lambda while_acquiring: putMVar(released, Right(()) if while_acquiring else Left(err))))  #220 (line in Coconut source)

            if not _coconut_match_check_4:  #222 (line in Coconut source)
                if _coconut_match_args_len == 1:  #222 (line in Coconut source)
                    if not _coconut_match_kwargs:  #222 (line in Coconut source)
                        _coconut_match_check_4 = True  #222 (line in Coconut source)
                if _coconut_match_check_4:  #222 (line in Coconut source)

                    return _coconut_tail_call_of(putMVar)(released, Right(()))  #222 (line in Coconut source)


            if _coconut_match_check_4 is False:  #217 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def notify:', _coconut_match_args, _coconut_match_kwargs)  #217 (line in Coconut source)




    @_coconut_tco  #224 (line in Coconut source)
    def hold(x: T.Any) -> IO[Unit]:  #224 (line in Coconut source)
        return _coconut_tail_call_of((seqM))(putMVar(acquired, Right(x)), takeMVar(do_cleanup))  #224 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(hold, None, lambda: {"T": lambda: T, "IO": lambda: IO, "Unit": lambda: Unit})  #224 (line in Coconut source)


    @_coconut_tco  #226 (line in Coconut source)
    def acquire(x: T.Any) -> IO[T.Any]:  #226 (line in Coconut source)
        return _coconut_tail_call_of((bind))((seqM)(forkFinally(action(hold)(x), notify), readMVar(acquired)), _get)  #227 (line in Coconut source)

# (acquire was never called if a beforeAll further out failed)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(acquire, None, lambda: {"T": lambda: T, "IO": lambda: IO})  #226 (line in Coconut source)


    release: IO[T.Any] = (bind)(isEmptyMVar(acquired),  #230 (line in Coconut source)
        (lambda never: pure(()) if never else (bind)((seqM)(putMVar(do_cleanup, ()), takeMVar(released)), _get)))  #231 (line in Coconut source)
    return pure((acquire, release))  #233 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(decompose)  #206 (line in Coconut source)


__all__ = [  #236 (line in Coconut source)
    "ActionWith",  #237 (line in Coconut source)
    "decompose",  #238 (line in Coconut source)
    "before",  #239 (line in Coconut source)
    "aroundAll",  #240 (line in Coconut source)
    "aroundWith",  #241 (line in Coconut source)
    "around",  #242 (line in Coconut source)
    "around_",  #243 (line in Coconut source)
    "before_",  #244 (line in Coconut source)
    "beforeWith",  #245 (line in Coconut source)
    "after",  #246 (line in Coconut source)
    "after_",  #247 (line in Coconut source)
    "beforeAll",  #248 (line in Coconut source)
    "beforeAll_",  #249 (line in Coconut source)
    "beforeAllWith",  #250 (line in Coconut source)
    "afterAll",  #251 (line in Coconut source)
    "afterAll_",  #252 (line in Coconut source)
    "aroundAll_",  #253 (line in Coconut source)
    "aroundAllWith",  #254 (line in Coconut source)
    "mapSubject",  #255 (line in Coconut source)
    "ignoreSubject"]  #256 (line in Coconut source)
