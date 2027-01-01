#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x5b9b57c9

# Compiled with Coconut version 3.4.0-post_dev142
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



if TYPE_CHECKING:  #16 (line in Coconut source)
    import typing as T  #16 (line in Coconut source)
else:  #16 (line in Coconut source)
    try:  #16 (line in Coconut source)
        T = _coconut.typing  #16 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #16 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #16 (line in Coconut source)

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
from prelude.Control.Exception import finally_  #34 (line in Coconut source)
from prelude.Control.Exception import throwIO  #34 (line in Coconut source)
from prelude.Control.Exception import try_  #34 (line in Coconut source)
from prelude.Test.Hspec.Core.Spec import Spec  #35 (line in Coconut source)
from prelude.Test.Hspec.Core.Spec import NodeWithCleanup  #35 (line in Coconut source)
from prelude.Test.Hspec.Core.Spec import PendingException  #35 (line in Coconut source)
from prelude.Test.Hspec.Core.Spec import mapSpecForest  #35 (line in Coconut source)
from prelude.Test.Hspec.Core.Spec import mapSpecItem_  #35 (line in Coconut source)
from prelude.Test.Hspec.Core.Spec import runIO  #35 (line in Coconut source)


#: type ActionWith a = a -> IO ()
if TYPE_CHECKING:  #41 (line in Coconut source)
    ActionWith = _coconut.TypeAliasType("ActionWith", '_coconut.typing.Callable[[T.Any], IO[T.Any]]')  # type: _coconut.typing.TypeAlias  #41 (line in Coconut source)
else:  #41 (line in Coconut source)
    ActionWith = _coconut_type_alias('ActionWith', '_coconut.typing.Callable[[T.Any], IO[T.Any]]', _coconut.globals())  #41 (line in Coconut source)



@_coconut_tco  #44 (line in Coconut source)
def aroundWith(action: _coconut.typing.Callable[[ActionWith], ActionWith], *specs: Spec) -> Spec:  #44 (line in Coconut source)
    """
    aroundWith :: (ActionWith a -> ActionWith b) -> SpecWith a -> SpecWith b
    -- wraps every example in something that can change its argument
    """  #48 (line in Coconut source)
    return _coconut_tail_call_of(mapSpecItem_)(  #49 (line in Coconut source)
        lambda item: item._replace(  #50 (line in Coconut source)
            itemExample=lambda ps, hook: item.itemExample(ps, _coconut_base_compose(action, (hook, 0, False)))),  #51 (line in Coconut source)
        *specs)  #53 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(aroundWith)  #44 (line in Coconut source)


@_coconut_tco  #57 (line in Coconut source)
def around(action: _coconut.typing.Callable[[ActionWith], IO[T.Any]], *specs: Spec) -> Spec:  #57 (line in Coconut source)
    """
    around :: (ActionWith a -> IO ()) -> SpecWith a -> Spec
    -- e.g. around(withFile$("data.txt", ReadMode()), it("...", handle => ...))
    """  #61 (line in Coconut source)
    return _coconut_tail_call_of(aroundWith)(lambda run: lambda _: action(run), *specs)  #62 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(around)  #57 (line in Coconut source)


@_coconut_tco  #65 (line in Coconut source)
def around_(action: _coconut.typing.Callable[[IO[T.Any]], IO[T.Any]], *specs: Spec) -> Spec:  #65 (line in Coconut source)
    """
    around_ :: (IO () -> IO ()) -> SpecWith a -> SpecWith a
    """  #68 (line in Coconut source)
    return _coconut_tail_call_of(aroundWith)(lambda run: _coconut_base_compose(run, (action, 0, False)), *specs)  #69 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(around_)  #65 (line in Coconut source)


@_coconut_tco  #72 (line in Coconut source)
def before(action: IO[T.Any], *specs: Spec) -> Spec:  #72 (line in Coconut source)
    """
    before :: IO a -> SpecWith a -> Spec
    -- runs action before every example, which gets its result
    """  #76 (line in Coconut source)
    return _coconut_tail_call_of(around)(_coconut_partial(bind, action), *specs)  #77 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(before)  #72 (line in Coconut source)


@_coconut_tco  #80 (line in Coconut source)
def before_(action: IO[T.Any], *specs: Spec) -> Spec:  #80 (line in Coconut source)
    """
    before_ :: IO () -> SpecWith a -> SpecWith a
    """  #83 (line in Coconut source)
    return _coconut_tail_call_of(around_)(_coconut_partial(seqM, action), *specs)  #84 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(before_)  #80 (line in Coconut source)


@_coconut_tco  #87 (line in Coconut source)
def beforeWith(action: _coconut.typing.Callable[[T.Any], IO[T.Any]], *specs: Spec) -> Spec:  #87 (line in Coconut source)
    """
    beforeWith :: (b -> IO a) -> SpecWith a -> SpecWith b
    """  #90 (line in Coconut source)
    return _coconut_tail_call_of(aroundWith)(lambda run: lambda x: (bind)(action(x), run), *specs)  #91 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(beforeWith)  #87 (line in Coconut source)


@_coconut_tco  #94 (line in Coconut source)
def after(action: ActionWith, *specs: Spec) -> Spec:  #94 (line in Coconut source)
    """
    after :: ActionWith a -> SpecWith a -> SpecWith a
    -- runs action after every example, even one that fails
    """  #98 (line in Coconut source)
    return _coconut_tail_call_of(aroundWith)(lambda run: lambda x: (finally_)(run(x), action(x)), *specs)  #99 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(after)  #94 (line in Coconut source)


@_coconut_tco  #102 (line in Coconut source)
def after_(action: IO[T.Any], *specs: Spec) -> Spec:  #102 (line in Coconut source)
    """
    after_ :: IO () -> SpecWith a -> SpecWith a
    """  #105 (line in Coconut source)
    return _coconut_tail_call_of(after)(const(action), *specs)  #106 (line in Coconut source)


# Once for all of the examples:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(after_)  #102 (line in Coconut source)


if TYPE_CHECKING:  #112 (line in Coconut source)
    _Memo = _coconut.TypeAliasType("_Memo", 'Maybe[Either[BaseException, T.Any]]')  # type: _coconut.typing.TypeAlias  #112 (line in Coconut source)
else:  #112 (line in Coconut source)
    _Memo = _coconut_type_alias('_Memo', 'Maybe[Either[BaseException, T.Any]]', _coconut.globals())  #112 (line in Coconut source)



@_coconut_tco  #115 (line in Coconut source)
def _memoize(name: str, memo: MVar[_Memo], action: IO[T.Any]) -> IO[T.Any]:  #115 (line in Coconut source)
    """
    action, which runs only the first time. If it failed then, the later
    examples are pending, since the first one has already said why.
    """  #119 (line in Coconut source)
    return _coconut_tail_call_of((bind))(modifyMVar(memo, _coconut_partial(_run_once, name, action)), _get)  #120 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_memoize)  #115 (line in Coconut source)


if TYPE_CHECKING:  #123 (line in Coconut source)
    @_coconut_tco  #123 (line in Coconut source)
    def _get(result: Either[BaseException, T.Any]) -> IO[T.Any]:  #123 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #123 (line in Coconut source)
            if _coconut.isinstance(result, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(result, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #123 (line in Coconut source)
                pass  #123 (line in Coconut source)
            else:  #123 (line in Coconut source)
                _coconut.match_must_be_total(result)  #123 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #125 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #126 (line in Coconut source)
        if _coconut.isinstance(result, Left):  #125 (line in Coconut source)
            err = _coconut.data_fields_tuple(_coconut.fields_of(Left)(result))[0]  #125 (line in Coconut source)
            return throwIO(err)  #125 (line in Coconut source)
        if _coconut.isinstance(result, Right):  #126 (line in Coconut source)
            x = _coconut.data_fields_tuple(_coconut.fields_of(Right)(result))[0]  #126 (line in Coconut source)
            return IO.__pure__(x)  #126 (line in Coconut source)


        raise _coconut.NotImplementedError  #123 (line in Coconut source)
else:  #123 (line in Coconut source)
    @_coconut_tco  #123 (line in Coconut source)
    @_coconut_match_params('1 result', {"result": 'Either[BaseException, T.Any]', "return": 'IO[T.Any]'})  #123 (line in Coconut source)
    def _get(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #123 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #123 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #123 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #123 (line in Coconut source)
        if not _coconut_match_check_0:  #125 (line in Coconut source)
            if _coconut_match_args_len == 1:  #125 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #125 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #125 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, Left, 'Left', 1)  # type: _coconut_matched_fields  #125 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #125 (line in Coconut source)
                        _coconut_match_set_name_err = _coconut_match_temp_1[0]  #125 (line in Coconut source)
                        if not _coconut_match_kwargs:  #125 (line in Coconut source)
                            _coconut_match_check_0 = True  #125 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #125 (line in Coconut source)
                        _coconut_match_check_0 = None  #125 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, Left, 'Left', 1, ())  #125 (line in Coconut source)
            if _coconut_match_check_0:  #125 (line in Coconut source)
                err = _coconut_match_set_name_err  #125 (line in Coconut source)

                return _coconut_tail_call_of(throwIO)(err)  #125 (line in Coconut source)

        if not _coconut_match_check_0:  #126 (line in Coconut source)
            if _coconut_match_args_len == 1:  #126 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #126 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #126 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, Right, 'Right', 1)  # type: _coconut_matched_fields  #126 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #126 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_3[0]  #126 (line in Coconut source)
                        if not _coconut_match_kwargs:  #126 (line in Coconut source)
                            _coconut_match_check_0 = True  #126 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #126 (line in Coconut source)
                        _coconut_match_check_0 = None  #126 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_2, Right, 'Right', 1, ())  #126 (line in Coconut source)
            if _coconut_match_check_0:  #126 (line in Coconut source)
                x = _coconut_match_set_name_x  #126 (line in Coconut source)

                return _coconut_tail_call_of(IO.__pure__)(x)  #126 (line in Coconut source)



        if not _coconut_match_check_0:  #123 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _get', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #123 (line in Coconut source)




if TYPE_CHECKING:  #129 (line in Coconut source)
    @_coconut_tco  #129 (line in Coconut source)
    def _run_once(name: str, action: IO[T.Any], memo: _Memo) -> IO[(_coconut.typing.Tuple[_Memo, Either[BaseException, T.Any]])]:  #129 (line in Coconut source)

        _coconut_case_fields_2 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #135 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #135 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #140 (line in Coconut source)
        if _coconut.isinstance(memo, Just) and _coconut.bool():  #135 (line in Coconut source)
            _coconut_case_item_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(memo))[0]  #135 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, Left)  #135 (line in Coconut source)
            return throwIO(  #135 (line in Coconut source)
                PendingException(  #136 (line in Coconut source)
                    nothing, Just(f"exception in {name}-hook (see previous failure)")))  #137 (line in Coconut source)
        if _coconut.isinstance(memo, Just):  #140 (line in Coconut source)
            _coconut_case_result_0 = _coconut_sentinel  #140 (line in Coconut source)
            _coconut_case_memo_0 = memo  #140 (line in Coconut source)
            return IO.__pure__((_coconut_case_memo_0, _coconut_case_result_0))  #140 (line in Coconut source)
        return (bind)(try_(action), (lambda result: pure((Just(result), result))))  #141 (line in Coconut source)


#: newMVar Nothing
else:  #129 (line in Coconut source)
    @_coconut_tco  #129 (line in Coconut source)
    @_coconut_match_params('0 name, action, memo', {"name": 'str', "action": 'IO[T.Any]', "memo": '_Memo', "return": 'IO[(_coconut.typing.Tuple[_Memo, Either[BaseException, T.Any]])]'})  #129 (line in Coconut source)
    def _run_once(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #129 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #129 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #129 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #129 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #129 (line in Coconut source)
        if not _coconut_match_check_1:  #135 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("name" not in _coconut_match_kwargs):  #135 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_args[0]  #135 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[2]  #135 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #135 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, Just, 'Just', 1)  # type: _coconut_matched_fields  #135 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #135 (line in Coconut source)
                        _coconut_match_temp_6 = _coconut_match_temp_5[0]  #135 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_6, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #135 (line in Coconut source)
                            _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, Left, 'Left', 1)  # type: _coconut_matched_fields  #135 (line in Coconut source)
                            if _coconut_match_temp_7 is not None:  #135 (line in Coconut source)
                                if not _coconut_match_kwargs:  #135 (line in Coconut source)
                                    _coconut_match_check_1 = True  #135 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_7 is None:  #135 (line in Coconut source)
                                _coconut_match_check_1 = None  #135 (line in Coconut source)
                                _coconut_match_left_out_1 = (_coconut_match_temp_6, Left, 'Left', 1, ())  #135 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_5 is None:  #135 (line in Coconut source)
                        _coconut_match_check_1 = None  #135 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_4, Just, 'Just', 1, ())  #135 (line in Coconut source)
            if _coconut_match_check_1:  #135 (line in Coconut source)
                name = _coconut_match_set_name_name  #135 (line in Coconut source)

                return _coconut_tail_call_of(throwIO)(  #135 (line in Coconut source)
                    PendingException(  #136 (line in Coconut source)
                        nothing, Just(f"exception in {name}-hook (see previous failure)")))  #137 (line in Coconut source)

        if not _coconut_match_check_1:  #140 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #140 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("memo" in _coconut_match_kwargs)):  #140 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("memo")  #140 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #140 (line in Coconut source)
                    _coconut_match_set_name_memo = _coconut_match_temp_8  #140 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, Just, 'Just', 1)  # type: _coconut_matched_fields  #140 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #140 (line in Coconut source)
                        _coconut_match_set_name_result = _coconut_match_temp_9[0]  #140 (line in Coconut source)
                        if not _coconut_match_kwargs:  #140 (line in Coconut source)
                            _coconut_match_check_1 = True  #140 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_9 is None:  #140 (line in Coconut source)
                        _coconut_match_check_1 = None  #140 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_8, Just, 'Just', 1, ())  #140 (line in Coconut source)
            if _coconut_match_check_1:  #140 (line in Coconut source)
                memo = _coconut_match_set_name_memo  #140 (line in Coconut source)
                result = _coconut_match_set_name_result  #140 (line in Coconut source)

                return _coconut_tail_call_of(IO.__pure__)((memo, result))  #140 (line in Coconut source)

        if not _coconut_match_check_1:  #141 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #141 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("action" not in _coconut_match_kwargs):  #141 (line in Coconut source)
                _coconut_match_set_name_action = _coconut_match_args[1]  #141 (line in Coconut source)
                if not _coconut_match_kwargs:  #141 (line in Coconut source)
                    _coconut_match_check_1 = True  #141 (line in Coconut source)
            if _coconut_match_check_1:  #141 (line in Coconut source)
                action = _coconut_match_set_name_action  #141 (line in Coconut source)

                return _coconut_tail_call_of((bind))(try_(action), (lambda result: pure((Just(result), result))))  #141 (line in Coconut source)




        if not _coconut_match_check_1:  #129 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _run_once', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #129 (line in Coconut source)




_new_memo: IO[MVar[_Memo]] = newMVar(nothing)  #145 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #145 (line in Coconut source)


@_coconut_tco  #148 (line in Coconut source)
def beforeAll(action: IO[T.Any], *specs: Spec) -> Spec:  #148 (line in Coconut source)
    """
    beforeAll :: HasCallStack => IO a -> SpecWith a -> Spec
    -- runs action before the first of the examples, which all get its result
    """  #152 (line in Coconut source)
    return _coconut_tail_call_of((bind))(runIO(_new_memo), (lambda memo: before(_memoize("beforeAll", memo, action), *specs)))  #153 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(beforeAll)  #148 (line in Coconut source)


@_coconut_tco  #156 (line in Coconut source)
def beforeAll_(action: IO[T.Any], *specs: Spec) -> Spec:  #156 (line in Coconut source)
    """
    beforeAll_ :: HasCallStack => IO () -> SpecWith a -> SpecWith a
    """  #159 (line in Coconut source)
    return _coconut_tail_call_of((bind))(runIO(_new_memo),  #160 (line in Coconut source)
        (lambda memo: before_(_memoize("beforeAll_", memo, action), *specs)))  #161 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(beforeAll_)  #156 (line in Coconut source)


@_coconut_tco  #165 (line in Coconut source)
def beforeAllWith(action: _coconut.typing.Callable[[T.Any], IO[T.Any]], *specs: Spec) -> Spec:  #165 (line in Coconut source)
    """
    beforeAllWith :: HasCallStack => (b -> IO a) -> SpecWith a -> SpecWith b
    """  #168 (line in Coconut source)
    return _coconut_tail_call_of((bind))(runIO(_new_memo),  #169 (line in Coconut source)
        (lambda memo: beforeWith(lambda x: _memoize("beforeAllWith", memo, action(x)), *specs)))  #170 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(beforeAllWith)  #165 (line in Coconut source)


@_coconut_tco  #174 (line in Coconut source)
def afterAll(action: ActionWith, *specs: Spec) -> Spec:  #174 (line in Coconut source)
    """
    afterAll :: HasCallStack => ActionWith a -> SpecWith a -> SpecWith a
    -- runs action after the last of the examples
    """  #178 (line in Coconut source)
    return _coconut_tail_call_of(aroundAllWith)(lambda run: lambda x: (seqM)(run(x), action(x)), *specs)  #179 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(afterAll)  #174 (line in Coconut source)


@_coconut_tco  #182 (line in Coconut source)
def afterAll_(action: IO[T.Any], *specs: Spec) -> Spec:  #182 (line in Coconut source)
    """
    afterAll_ :: HasCallStack => IO () -> SpecWith a -> SpecWith a
    """  #185 (line in Coconut source)
    return _coconut_tail_call_of(mapSpecForest)(lambda forest: (NodeWithCleanup(action, forest),), *specs)  #186 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(afterAll_)  #182 (line in Coconut source)


@_coconut_tco  #189 (line in Coconut source)
def aroundAll(action: _coconut.typing.Callable[[ActionWith], IO[T.Any]], *specs: Spec) -> Spec:  #189 (line in Coconut source)
    """
    aroundAll :: HasCallStack => (ActionWith a -> IO ()) -> SpecWith a -> Spec
    """  #192 (line in Coconut source)
    return _coconut_tail_call_of(aroundAllWith)(lambda run: lambda _: action(run), *specs)  #193 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(aroundAll)  #189 (line in Coconut source)


@_coconut_tco  #196 (line in Coconut source)
def aroundAll_(action: _coconut.typing.Callable[[IO[T.Any]], IO[T.Any]], *specs: Spec) -> Spec:  #196 (line in Coconut source)
    """
    aroundAll_ :: HasCallStack => (IO () -> IO ()) -> SpecWith a -> SpecWith a
    """  #199 (line in Coconut source)
    @_coconut_tco  #200 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #200 (line in Coconut source)
    def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #200 (line in Coconut source)
        if TYPE_CHECKING:  #200 (line in Coconut source)
            _coconut_match_set_name_acquire = _coconut.unmatched  #200 (line in Coconut source)
            _coconut_match_set_name_release = _coconut.unmatched  #200 (line in Coconut source)
            acquire = _coconut.unmatched  #201 (line in Coconut source)
            release = _coconut.unmatched  #201 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #201 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #200 (line in Coconut source)
        if not (_coconut_match_args_len == 1):  #200 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((acquire, release))', _coconut_match_args, _coconut_match_kwargs)  #200 (line in Coconut source)
        _coconut_match_temp_10 = _coconut_match_args[0]  #200 (line in Coconut source)
        if not (((_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list) or _coconut.isinstance(_coconut_match_temp_10, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_10, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_10) == 2)):  #200 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((acquire, release))', _coconut_match_args, _coconut_match_kwargs)  #200 (line in Coconut source)
        _coconut_match_set_name_acquire = _coconut_match_temp_10[0]  #200 (line in Coconut source)
        _coconut_match_set_name_release = _coconut_match_temp_10[1]  #200 (line in Coconut source)
        if _coconut_match_kwargs:  #200 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((acquire, release))', _coconut_match_args, _coconut_match_kwargs)  #200 (line in Coconut source)
        acquire = _coconut_match_set_name_acquire  #200 (line in Coconut source)
        release = _coconut_match_set_name_release  #200 (line in Coconut source)
        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_10, _coconut.str_like_types)):  #200 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((acquire, release))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #200 (line in Coconut source)
        return _coconut_tail_call_of(beforeAll_)(acquire(()), afterAll_(release, *specs))  #201 (line in Coconut source)

    return _coconut_tail_call_of((bind))(runIO(decompose(lambda run: _coconut_base_compose(run, (action, 0, False)))), (_coconut_lambda_0))  #200 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(aroundAll_)  #196 (line in Coconut source)


@_coconut_tco  #205 (line in Coconut source)
def aroundAllWith(action: _coconut.typing.Callable[[ActionWith], ActionWith], *specs: Spec) -> Spec:  #205 (line in Coconut source)
    """
    aroundAllWith :: HasCallStack => (ActionWith a -> ActionWith b) -> SpecWith a -> SpecWith b
    """  #208 (line in Coconut source)
    @_coconut_tco  #209 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #209 (line in Coconut source)
    def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #209 (line in Coconut source)
        if TYPE_CHECKING:  #209 (line in Coconut source)
            _coconut_match_set_name_acquire = _coconut.unmatched  #209 (line in Coconut source)
            _coconut_match_set_name_release = _coconut.unmatched  #209 (line in Coconut source)
            acquire = _coconut.unmatched  #210 (line in Coconut source)
            release = _coconut.unmatched  #210 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #210 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #209 (line in Coconut source)
        if not (_coconut_match_args_len == 1):  #209 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((acquire, release))', _coconut_match_args, _coconut_match_kwargs)  #209 (line in Coconut source)
        _coconut_match_temp_11 = _coconut_match_args[0]  #209 (line in Coconut source)
        if not (((_coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_11, _coconut.list) or _coconut.isinstance(_coconut_match_temp_11, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_11, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_11) == 2)):  #209 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((acquire, release))', _coconut_match_args, _coconut_match_kwargs)  #209 (line in Coconut source)
        _coconut_match_set_name_acquire = _coconut_match_temp_11[0]  #209 (line in Coconut source)
        _coconut_match_set_name_release = _coconut_match_temp_11[1]  #209 (line in Coconut source)
        if _coconut_match_kwargs:  #209 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((acquire, release))', _coconut_match_args, _coconut_match_kwargs)  #209 (line in Coconut source)
        acquire = _coconut_match_set_name_acquire  #209 (line in Coconut source)
        release = _coconut_match_set_name_release  #209 (line in Coconut source)
        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_11, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_11, _coconut.str_like_types)):  #209 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((acquire, release))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #209 (line in Coconut source)
        return _coconut_tail_call_of(beforeAllWith)(acquire, afterAll_(release, *specs))  #210 (line in Coconut source)

    return _coconut_tail_call_of((bind))(runIO(decompose(action)), (_coconut_lambda_1))  #209 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(aroundAllWith)  #205 (line in Coconut source)


@_coconut_tco  #214 (line in Coconut source)
def mapSubject(func: _coconut.typing.Callable[[T.Any], T.Any], *specs: Spec) -> Spec:  #214 (line in Coconut source)
    """
    mapSubject :: (b -> a) -> SpecWith a -> SpecWith b
    -- changes the argument that the examples get
    """  #218 (line in Coconut source)
    return _coconut_tail_call_of(aroundWith)(lambda run: _coconut_base_compose(func, (run, 0, False)), *specs)  #219 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapSubject)  #214 (line in Coconut source)


@_coconut_tco  #222 (line in Coconut source)
def ignoreSubject(*specs: Spec) -> Spec:  #222 (line in Coconut source)
    """
    ignoreSubject :: SpecWith () -> SpecWith a
    """  #225 (line in Coconut source)
    return _coconut_tail_call_of(mapSubject)(const(()), *specs)  #226 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ignoreSubject)  #222 (line in Coconut source)


@do  #229 (line in Coconut source)
@_coconut_lazy_annotated  #230 (line in Coconut source)
async def decompose(action: _coconut.typing.Callable[[ActionWith], ActionWith]) -> IO[(_coconut.typing.Tuple[ActionWith, IO[Unit]])]:  #230 (line in Coconut source)
    """
    decompose :: ((a -> IO ()) -> b -> IO ()) -> IO (b -> IO a, IO ())
    -- splits an action that wraps another into what it does before and
    --  what it does after, by running it in a thread that waits in between
    """  #235 (line in Coconut source)
    do_cleanup: MVar[Unit] = await newEmptyMVar  #236 (line in Coconut source)
    acquired: MVar[Either[BaseException, T.Any]] = await newEmptyMVar  #237 (line in Coconut source)
    released: MVar[Either[BaseException, Unit]] = await newEmptyMVar  #238 (line in Coconut source)

    if TYPE_CHECKING:  #240 (line in Coconut source)
        @_coconut_tco  #240 (line in Coconut source)
        def notify(result: Either[BaseException, T.Any]) -> IO[T.Any]:  #240 (line in Coconut source)

            _coconut_case_fields_5 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #242 (line in Coconut source)
            if _coconut.isinstance(result, Left):  #242 (line in Coconut source)
                err = _coconut.data_fields_tuple(_coconut.fields_of(Left)(result))[0]  #242 (line in Coconut source)
                return (bind)(tryPutMVar(acquired, Left(err)),  #242 (line in Coconut source)
                    (lambda while_acquiring: putMVar(  #243 (line in Coconut source)
                        released, Right(()) if while_acquiring else Left(err))))  #244 (line in Coconut source)
            return putMVar(released, Right(()))  #247 (line in Coconut source)

    else:  #240 (line in Coconut source)
        @_coconut_tco  #240 (line in Coconut source)
        @_coconut_match_params('1 result', {"result": 'Either[BaseException, T.Any]', "return": 'IO[T.Any]'}, closure={"Either": lambda: Either, "BaseException": lambda: BaseException, "T": lambda: T, "IO": lambda: IO})  #240 (line in Coconut source)
        def notify(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #240 (line in Coconut source)

            _coconut_match_check_2 = False  # type: _coconut.bool  #240 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #240 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #240 (line in Coconut source)
            if not _coconut_match_check_2:  #242 (line in Coconut source)
                if _coconut_match_args_len == 1:  #242 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[0]  #242 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_12, Left if TYPE_CHECKING or _coconut_type(Left) is  #242 (line in Coconut source)
                            _coconut_type else _coconut_checkable(Left)):  #244 (line in Coconut source)
                        _coconut_match_temp_13 = _coconut_match_fields(_coconut_match_temp_12, Left, 'Left', 1)  # type: _coconut_matched_fields  #242 (line in Coconut source)
                        if _coconut_match_temp_13 is not None:  #242 (line in Coconut source)
                            _coconut_match_set_name_err = _coconut_match_temp_13[0]  #242 (line in Coconut source)
                            if not _coconut_match_kwargs:  #242 (line in Coconut source)
                                _coconut_match_check_2 = True  #242 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_13 is None:  #242 (line in Coconut source)
                            _coconut_match_check_2 = None  #242 (line in Coconut source)
                            _coconut_match_left_out_2 = (_coconut_match_temp_12, Left, 'Left', 1, ())  #242 (line in Coconut source)
                if _coconut_match_check_2:  #242 (line in Coconut source)
                    err = _coconut_match_set_name_err  #242 (line in Coconut source)

                    return _coconut_tail_call_of((bind))(tryPutMVar(acquired, Left(err)),  #242 (line in Coconut source)
                        (lambda while_acquiring: putMVar(  #243 (line in Coconut source)
                            released, Right(()) if while_acquiring else Left(err))))  #244 (line in Coconut source)

            if not _coconut_match_check_2:  #247 (line in Coconut source)
                if _coconut_match_args_len == 1:  #247 (line in Coconut source)
                    if not _coconut_match_kwargs:  #247 (line in Coconut source)
                        _coconut_match_check_2 = True  #247 (line in Coconut source)
                if _coconut_match_check_2:  #247 (line in Coconut source)

                    return _coconut_tail_call_of(putMVar)(released, Right(()))  #247 (line in Coconut source)


            if not _coconut_match_check_2:  #240 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def notify', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_2)  #240 (line in Coconut source)




    @_coconut_tco  #249 (line in Coconut source)
    def hold(x: T.Any) -> IO[Unit]:  #249 (line in Coconut source)
        return _coconut_tail_call_of((seqM))(putMVar(acquired, Right(x)), takeMVar(  #249 (line in Coconut source)
            do_cleanup))  #250 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(hold, None, lambda: {"T": lambda: T, "IO": lambda: IO, "Unit": lambda: Unit})  #249 (line in Coconut source)


    @_coconut_tco  #253 (line in Coconut source)
    def acquire(x: T.Any) -> IO[T.Any]:  #253 (line in Coconut source)
        return _coconut_tail_call_of((bind))((seqM)(forkFinally(action(hold)(x), notify), readMVar(acquired)), _get)  #254 (line in Coconut source)

    # (acquire was never called if a beforeAll further out failed)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(acquire, None, lambda: {"T": lambda: T, "IO": lambda: IO})  #253 (line in Coconut source)


    release: IO[T.Any] = (bind)(isEmptyMVar(acquired),  #257 (line in Coconut source)
        (lambda never: pure(()) if never else  #258 (line in Coconut source)
        (bind)(  #260 (line in Coconut source)
        (seqM)(putMVar(do_cleanup, ()), takeMVar(  #258 (line in Coconut source)
            released)),  #259 (line in Coconut source)
        _get)))  #260 (line in Coconut source)
    return pure((acquire, release))  #262 (line in Coconut source)



__all__ = [  #265 (line in Coconut source)
    "ActionWith",  #266 (line in Coconut source)
    "decompose",  #267 (line in Coconut source)
    "before",  #268 (line in Coconut source)
    "aroundAll",  #269 (line in Coconut source)
    "aroundWith",  #270 (line in Coconut source)
    "around",  #271 (line in Coconut source)
    "around_",  #272 (line in Coconut source)
    "before_",  #273 (line in Coconut source)
    "beforeWith",  #274 (line in Coconut source)
    "after",  #275 (line in Coconut source)
    "after_",  #276 (line in Coconut source)
    "beforeAll",  #277 (line in Coconut source)
    "beforeAll_",  #278 (line in Coconut source)
    "beforeAllWith",  #279 (line in Coconut source)
    "afterAll",  #280 (line in Coconut source)
    "afterAll_",  #281 (line in Coconut source)
    "aroundAll_",  #282 (line in Coconut source)
    "aroundAllWith",  #283 (line in Coconut source)
    "mapSubject",  #284 (line in Coconut source)
    "ignoreSubject"]  #285 (line in Coconut source)
