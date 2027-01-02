#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x10d58908

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Yesod/Form/Input.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Yesod.Form.Input: reading what's sent by forms that aren't made here, such as
those of a page's own HTML, or a script's requests:

    person = await runInputPost(
        liftA2(Person, ireq(textField, "name"), ireq(intField, "age"))
    )
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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



if TYPE_CHECKING:  #10 (line in Coconut source)
    import typing as T  #10 (line in Coconut source)
else:  #10 (line in Coconut source)
    try:  #10 (line in Coconut source)
        T = _coconut.typing  #10 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #10 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #10 (line in Coconut source)

from prelude.base.classes import Monadic  #12 (line in Coconut source)
from prelude.base.classes import asTypeOf  #12 (line in Coconut source)
from prelude.base.classes import bind  #12 (line in Coconut source)
from prelude.base.classes import pure  #12 (line in Coconut source)
from prelude.base.do_notation import do  #13 (line in Coconut source)
from prelude.base.types import Either  #14 (line in Coconut source)
from prelude.base.types import Just  #14 (line in Coconut source)
from prelude.base.types import Left  #14 (line in Coconut source)
from prelude.base.types import Maybe  #14 (line in Coconut source)
from prelude.base.types import Nothing  #14 (line in Coconut source)
from prelude.base.types import Right  #14 (line in Coconut source)
from prelude.base.types import either  #14 (line in Coconut source)
from prelude.Text.Shakespeare.I18N import Lang  #15 (line in Coconut source)
from prelude.Text.Shakespeare.I18N import renderMessage  #15 (line in Coconut source)
from prelude.Yesod.Core.Handler import getRequest  #16 (line in Coconut source)
from prelude.Yesod.Core.Handler import getYesod  #16 (line in Coconut source)
from prelude.Yesod.Core.Handler import invalidArgs  #16 (line in Coconut source)
from prelude.Yesod.Core.Handler import languages  #16 (line in Coconut source)
from prelude.Yesod.Core.Handler import runRequestBody  #16 (line in Coconut source)
from prelude.Yesod.Core.Types import HandlerFor  #23 (line in Coconut source)
from prelude.Yesod.Core.Types import liftHandler  #23 (line in Coconut source)
from prelude.Yesod.Form.Functions import _grouped  #24 (line in Coconut source)
from prelude.Yesod.Form.Types import Env  #25 (line in Coconut source)
from prelude.Yesod.Form.Types import Field  #25 (line in Coconut source)
from prelude.Yesod.Form.Types import FileEnv  #25 (line in Coconut source)
from prelude.Yesod.Form.Types import FormFailure  #25 (line in Coconut source)
from prelude.Yesod.Form.Types import FormResult  #25 (line in Coconut source)
from prelude.Yesod.Form.Types import FormSuccess  #25 (line in Coconut source)
from prelude.Yesod.Form.Types import MsgInputNotFound  #25 (line in Coconut source)


_coconut_typevar_M_0 = _coconut.typing.TypeVar("_coconut_typevar_M_0", infer_variance=True)  #36 (line in Coconut source)
_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #36 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #45 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #52 (line in Coconut source)
if TYPE_CHECKING:  #36 (line in Coconut source)
    class _coconut_data_fields_FormInput(_coconut.typing.Tuple['_coconut.typing.Callable[[T.Any, _coconut.typing.Sequence[Lang], Env, FileEnv], T.Any]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_M_0, _coconut_typevar_A_0]):  #36 (line in Coconut source)
        __match_args__ = ('unFormInput',)  #36 (line in Coconut source)
        def __new__(cls,  #36 (line in Coconut source)
            unFormInput: '_coconut.typing.Callable[[T.Any, _coconut.typing.Sequence[Lang], Env, FileEnv], T.Any]') -> 'FormInput[_coconut.typing.Any, _coconut.typing.Any]':  #37 (line in Coconut source)
            raise _coconut.NotImplementedError()  #36 (line in Coconut source)
        @_coconut.property  #36 (line in Coconut source)
        def unFormInput(self) -> '_coconut.typing.Callable[[T.Any, _coconut.typing.Sequence[Lang], Env, FileEnv], T.Any]':  #36 (line in Coconut source)
            raise _coconut.NotImplementedError()  #36 (line in Coconut source)
else:  #36 (line in Coconut source)
    class _coconut_data_fields_FormInput(_coconut.NamedTuple("FormInput", [("unFormInput", '_coconut.typing.Callable[[T.Any, _coconut.typing.Sequence[Lang], Env, FileEnv], T.Any]')]), _coconut.typing.Generic[_coconut_typevar_M_0, _coconut_typevar_A_0]):  #36 (line in Coconut source)
        __slots__ = ()  #36 (line in Coconut source)
class FormInput(_coconut_data_fields_FormInput[_coconut_typevar_M_0, _coconut_typevar_A_0],  #36 (line in Coconut source)
    Monadic[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_M_0, _coconut_typevar_A_0]):  #38 (line in Coconut source)
    """
    newtype FormInput m a = FormInput
        { unFormInput :: HandlerSite m -> [Text] -> Env -> FileEnv -> m (Either DText a) }
    -- what to read, which is Applicative: all that's wrong is in the Left
    """  #43 (line in Coconut source)

    __slots__ = ()  #36 (line in Coconut source)
    _coconut_is_data = True  #36 (line in Coconut source)
    __match_args__ = ('unFormInput',)  #36 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #36 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #36 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #36 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #36 (line in Coconut source)
    def __eq__(self, other):  #36 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #36 (line in Coconut source)
    def __hash__(self):  #36 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #36 (line in Coconut source)
    if not TYPE_CHECKING:  #36 (line in Coconut source)
        unFormInput: _coconut.typing.Callable[[T.Any, _coconut.typing.Sequence[Lang], Env, FileEnv], T.Any]  #36 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #36 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #36 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #36 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #36 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #36 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #36 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (unFormInput,) = _coconut.data_field_getters(1)  #36 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #36 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #36 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #36 (line in Coconut source)
        __iter_getitem__ = None  #36 (line in Coconut source)

    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_0]) -> FormInput[_coconut_typevar_M_0, _coconut_typevar_B_0]:  #45 (line in Coconut source)
        return FormInput(  #45 (line in Coconut source)
            lambda site, langs, env, files:  #46 (line in Coconut source)
            (bind)(  #48 (line in Coconut source)
            T.cast(  #46 (line in Coconut source)
                T.Any, self.unFormInput(site, langs, env, files)),  #47 (line in Coconut source)
            (lambda found: pure(found.__fmap__(func)))))  #48 (line in Coconut source)


    @staticmethod  #51 (line in Coconut source)
    def __pure__(x: _coconut_typevar_B_1) -> FormInput[T.Any, _coconut_typevar_B_1]:  #52 (line in Coconut source)
        return FormInput(lambda _site, _langs, _env, _files: pure(Right(x)))  #53 (line in Coconut source)


    def __ap__(self, other: T.Any) -> FormInput[_coconut_typevar_M_0, T.Any]:  #55 (line in Coconut source)
        return FormInput(  #55 (line in Coconut source)
            lambda site, langs, env, files:  #56 (line in Coconut source)
            (bind)(  #60 (line in Coconut source)
            T.cast(  #56 (line in Coconut source)
                T.Any, self.unFormInput(site, langs, env, files)),  #57 (line in Coconut source)
            (lambda func: (bind)(((asTypeOf)(other, _EXAMPLE)).unFormInput(  #58 (line in Coconut source)
                site, langs, env, files),  #59 (line in Coconut source)
            (lambda x: pure(_applied(func, x)))))))  #60 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('unFormInput',))  #55 (line in Coconut source)

if TYPE_CHECKING:  #64 (line in Coconut source)
    @_coconut_tco  #64 (line in Coconut source)
    def _applied(func: Either[_coconut.typing.Sequence[str], T.Any], x: Either[_coconut.typing.Sequence[str], T.Any]) -> Either[_coconut.typing.Sequence[str], T.Any]:  #64 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #64 (line in Coconut source)
            if _coconut.isinstance(func, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #64 (line in Coconut source)
                pass  #64 (line in Coconut source)
            elif _coconut.isinstance(func, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #64 (line in Coconut source)
                _coconut.match_unhandled(func)  #64 (line in Coconut source)
                if _coconut.isinstance(x, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(x, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #64 (line in Coconut source)
                    pass  #64 (line in Coconut source)
                else:  #64 (line in Coconut source)
                    _coconut.match_must_be_total(x)  #64 (line in Coconut source)
            else:  #64 (line in Coconut source)
                _coconut.match_unhandled(func)  #64 (line in Coconut source)
                if _coconut.isinstance(x, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #64 (line in Coconut source)
                    pass  #64 (line in Coconut source)
                else:  #64 (line in Coconut source)
                    _coconut.match_must_be_total(x)  #64 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #69 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #70 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #71 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #72 (line in Coconut source)
        _coconut_case_item_0 = func  #69 (line in Coconut source)
        _coconut_case_item_1 = x  #69 (line in Coconut source)
        if _coconut.bool():  #69 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, Left)  #69 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, Left)  #69 (line in Coconut source)
            _coconut_case_xs_0 = _coconut.data_fields_tuple(_coconut.fields_of(Left)(_coconut_case_item_0))[0]  #69 (line in Coconut source)
            _coconut_case_ys_0 = _coconut.data_fields_tuple(_coconut.fields_of(Left)(_coconut_case_item_1))[0]  #69 (line in Coconut source)
            return Left([*_coconut_case_xs_0, *_coconut_case_ys_0])  #69 (line in Coconut source)
        if _coconut.isinstance(func, Left):  #70 (line in Coconut source)
            _coconut_case_xs_1 = _coconut.data_fields_tuple(_coconut.fields_of(Left)(func))[0]  #70 (line in Coconut source)
            return Left(_coconut_case_xs_1)  #70 (line in Coconut source)
        if _coconut.isinstance(x, Left):  #71 (line in Coconut source)
            _coconut_case_ys_1 = _coconut.data_fields_tuple(_coconut.fields_of(Left)(x))[0]  #71 (line in Coconut source)
            return Left(_coconut_case_ys_1)  #71 (line in Coconut source)
        _coconut_case_item_2 = func  #72 (line in Coconut source)
        _coconut_case_item_3 = x  #72 (line in Coconut source)
        if _coconut.bool():  #72 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, Right)  #72 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3, Right)  #72 (line in Coconut source)
            _coconut_case_func_0 = _coconut.data_fields_tuple(_coconut.fields_of(Right)(_coconut_case_item_2))[0]  #72 (line in Coconut source)
            _coconut_case_x_0 = _coconut.data_fields_tuple(_coconut.fields_of(Right)(_coconut_case_item_3))[0]  #72 (line in Coconut source)
            return Right(_coconut_case_func_0(_coconut_case_x_0))  #72 (line in Coconut source)


        raise _coconut.NotImplementedError  #64 (line in Coconut source)
else:  #64 (line in Coconut source)
    @_coconut_tco  #64 (line in Coconut source)
    @_coconut_match_params('2 func, x', {"func": 'Either[_coconut.typing.Sequence[str], T.Any]', "x": 'Either[_coconut.typing.Sequence[str], T.Any]', "return": 'Either[_coconut.typing.Sequence[str], T.Any]'})  #64 (line in Coconut source)
    def _applied(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #64 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #64 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #64 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #64 (line in Coconut source)
        if not TYPE_CHECKING:  #64 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_temp_1 = _coconut_sentinel  #64 (line in Coconut source)
        if not _coconut_match_check_0:  #69 (line in Coconut source)
            if not TYPE_CHECKING:  #69 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[0], Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left))) if _coconut_match_args_len == 2 else False  #69 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #69 (line in Coconut source)
                if _coconut_match_args_len == 2:  #69 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0]  #69 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[1]  #69 (line in Coconut source)
                    if ((not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_2, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)))) and (_coconut.isinstance(_coconut_match_temp_3, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left))):  #69 (line in Coconut source)
                        _coconut_match_temp_0 = _coconut_match_fields(_coconut_match_temp_2, Left, 'Left', 1)  # type: _coconut_matched_fields  #69 (line in Coconut source)
                        _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_3, Left, 'Left', 1)  # type: _coconut_matched_fields  #69 (line in Coconut source)
                        if (_coconut_match_temp_0 is not None) and (_coconut_match_temp_1 is not None):  #69 (line in Coconut source)
                            _coconut_match_set_name_xs = _coconut_match_temp_0[0]  #69 (line in Coconut source)
                            _coconut_match_set_name_ys = _coconut_match_temp_1[0]  #69 (line in Coconut source)
                            if not _coconut_match_kwargs:  #69 (line in Coconut source)
                                _coconut_match_check_0 = True  #69 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_0 is None:  #69 (line in Coconut source)
                            _coconut_match_check_0 = None  #69 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_2, Left, 'Left', 1, ())  #69 (line in Coconut source)
                if _coconut_match_check_0:  #69 (line in Coconut source)
                    xs = _coconut_match_set_name_xs  #69 (line in Coconut source)
                    ys = _coconut_match_set_name_ys  #69 (line in Coconut source)

                    return _coconut_tail_call_of(Left)([*xs, *ys])  #69 (line in Coconut source)

        if not _coconut_match_check_0:  #70 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #70 (line in Coconut source)
                if _coconut_match_args_len == 2:  #70 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0]  #70 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_4, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left))):  #70 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, Left, 'Left', 1) if TYPE_CHECKING or _coconut_match_temp_0 is not _coconut_match_temp_4 else _coconut_match_temp_4  # type: _coconut_matched_fields  #70 (line in Coconut source)
                        if _coconut_match_temp_5 is not None:  #70 (line in Coconut source)
                            _coconut_match_set_name_xs = _coconut_match_temp_5[0]  #70 (line in Coconut source)
                            if not _coconut_match_kwargs:  #70 (line in Coconut source)
                                _coconut_match_check_0 = True  #70 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_5 is None:  #70 (line in Coconut source)
                            _coconut_match_check_0 = None  #70 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_4, Left, 'Left', 1, ())  #70 (line in Coconut source)
                if _coconut_match_check_0:  #70 (line in Coconut source)
                    xs = _coconut_match_set_name_xs  #70 (line in Coconut source)

                    return _coconut_tail_call_of(Left)(xs)  #70 (line in Coconut source)

        if not _coconut_match_check_0:  #71 (line in Coconut source)
            if _coconut_match_args_len == 2:  #71 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[1]  #71 (line in Coconut source)
                if (not TYPE_CHECKING and _coconut_match_temp_1 is _coconut_match_temp_6 or _coconut.isinstance(_coconut_match_temp_6, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left))):  #71 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, Left, 'Left', 1) if TYPE_CHECKING or _coconut_match_temp_1 is not _coconut_match_temp_6 else _coconut_match_temp_6  # type: _coconut_matched_fields  #71 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #71 (line in Coconut source)
                        _coconut_match_set_name_ys = _coconut_match_temp_7[0]  #71 (line in Coconut source)
                        if not _coconut_match_kwargs:  #71 (line in Coconut source)
                            _coconut_match_check_0 = True  #71 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_7 is None:  #71 (line in Coconut source)
                        _coconut_match_check_0 = None  #71 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_6, Left, 'Left', 1, ())  #71 (line in Coconut source)
            if _coconut_match_check_0:  #71 (line in Coconut source)
                ys = _coconut_match_set_name_ys  #71 (line in Coconut source)

                return _coconut_tail_call_of(Left)(ys)  #71 (line in Coconut source)

        if not _coconut_match_check_0:  #72 (line in Coconut source)
            if _coconut_match_args_len == 2:  #72 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #72 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[1]  #72 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_8, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right))) and (_coconut.isinstance(_coconut_match_temp_9, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right))):  #72 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_fields(_coconut_match_temp_8, Right, 'Right', 1)  # type: _coconut_matched_fields  #72 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_9, Right, 'Right', 1)  # type: _coconut_matched_fields  #72 (line in Coconut source)
                    if (_coconut_match_temp_10 is not None) and (_coconut_match_temp_11 is not None):  #72 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_10[0]  #72 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_11[0]  #72 (line in Coconut source)
                        if not _coconut_match_kwargs:  #72 (line in Coconut source)
                            _coconut_match_check_0 = True  #72 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_10 is None:  #72 (line in Coconut source)
                        _coconut_match_check_0 = None  #72 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_8, Right, 'Right', 1, ())  #72 (line in Coconut source)
            if _coconut_match_check_0:  #72 (line in Coconut source)
                func = _coconut_match_set_name_func  #72 (line in Coconut source)
                x = _coconut_match_set_name_x  #72 (line in Coconut source)

                return _coconut_tail_call_of(Right)(func(x))  #72 (line in Coconut source)



        if not _coconut_match_check_0:  #64 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _applied', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #64 (line in Coconut source)




_EXAMPLE = FormInput.__pure__(())  #75 (line in Coconut source)


def _input(  #78 (line in Coconut source)
    field: Field[T.Any, T.Any],  #79 (line in Coconut source)
    name: str,  #80 (line in Coconut source)
    judge: _coconut.typing.Callable[[Either[T.Any, Maybe[T.Any]], _coconut.typing.Callable[[T.Any], str]], Either[_coconut.typing.Sequence[str], T.Any]]  #81 (line in Coconut source)
    ) -> FormInput[T.Any, T.Any]:  #82 (line in Coconut source)
    return FormInput(  #82 (line in Coconut source)
        lambda site, langs, env, files:  #83 (line in Coconut source)
        (bind)(  #85 (line in Coconut source)
        T.cast(  #83 (line in Coconut source)
            T.Any, field.fieldParse(env.get(name, []), files.get(name, []))),  #84 (line in Coconut source)
        (lambda found: pure(judge(found, _coconut_partial(renderMessage, site, langs))))))  #85 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_input)  #78 (line in Coconut source)


if TYPE_CHECKING:  #89 (line in Coconut source)
    @_coconut_tco  #89 (line in Coconut source)
    def _required(name: str, found: Either[T.Any, Maybe[T.Any]], render: _coconut.typing.Callable[[T.Any], str]) -> Either[_coconut.typing.Sequence[str], T.Any]:  #89 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #89 (line in Coconut source)
            if _coconut.isinstance(found, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #89 (line in Coconut source)
                pass  #89 (line in Coconut source)
            elif _coconut.isinstance(found, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #89 (line in Coconut source)
                _coconut.match_unhandled(found)  #89 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = _coconut.data_fields_tuple(_coconut.fields_of(Right)(found))[0]  #89 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing) or _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #89 (line in Coconut source)
                    pass  #89 (line in Coconut source)
                else:  #89 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_0)  #89 (line in Coconut source)
            else:  #89 (line in Coconut source)
                _coconut.match_must_be_total(found)  #89 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #95 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #96 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #96 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #97 (line in Coconut source)
        _coconut_case_fields_8 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #97 (line in Coconut source)
        if _coconut.isinstance(found, Left):  #95 (line in Coconut source)
            msg = _coconut.data_fields_tuple(_coconut.fields_of(Left)(found))[0]  #95 (line in Coconut source)
            return Left([render(msg),])  #95 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #96 (line in Coconut source)
        if _coconut.isinstance(found, Right) and _coconut.bool():  #96 (line in Coconut source)
            _coconut_case_item_4 = _coconut.data_fields_tuple(_coconut.fields_of(Right)(found))[0]  #96 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_4, _coconut_case_instance_0)  #96 (line in Coconut source)
            return Left([render(MsgInputNotFound(name)),])  #96 (line in Coconut source)
        if _coconut.isinstance(found, Right) and _coconut.bool():  #97 (line in Coconut source)
            _coconut_case_item_5 = _coconut.data_fields_tuple(_coconut.fields_of(Right)(found))[0]  #97 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_5, Just)  #97 (line in Coconut source)
            x = _coconut.data_fields_tuple(_coconut.fields_of(Just)(_coconut_case_item_5))[0]  #97 (line in Coconut source)
            return Right(x)  #97 (line in Coconut source)


        raise _coconut.NotImplementedError  #89 (line in Coconut source)
else:  #89 (line in Coconut source)
    @_coconut_tco  #89 (line in Coconut source)
    @_coconut_match_params('2 name, found, render', {"name": 'str', "found": 'Either[T.Any, Maybe[T.Any]]', "render": '_coconut.typing.Callable[[T.Any], str]', "return": 'Either[_coconut.typing.Sequence[str], T.Any]'})  #89 (line in Coconut source)
    def _required(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #89 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #89 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #89 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #89 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #89 (line in Coconut source)
        if not TYPE_CHECKING:  #89 (line in Coconut source)
            _coconut_match_temp_12 = _coconut_sentinel  #89 (line in Coconut source)
        if not _coconut_match_check_1:  #95 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #95 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("render" in _coconut_match_kwargs)):  #95 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[1]  #95 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("render")  #95 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_13, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #95 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_fields(_coconut_match_temp_13, Left, 'Left', 1)  # type: _coconut_matched_fields  #95 (line in Coconut source)
                    _coconut_match_set_name_render = _coconut_match_temp_14  #95 (line in Coconut source)
                    if _coconut_match_temp_15 is not None:  #95 (line in Coconut source)
                        _coconut_match_set_name_msg = _coconut_match_temp_15[0]  #95 (line in Coconut source)
                        if not _coconut_match_kwargs:  #95 (line in Coconut source)
                            _coconut_match_check_1 = True  #95 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_15 is None:  #95 (line in Coconut source)
                        _coconut_match_check_1 = None  #95 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_13, Left, 'Left', 1, ())  #95 (line in Coconut source)
            if _coconut_match_check_1:  #95 (line in Coconut source)
                msg = _coconut_match_set_name_msg  #95 (line in Coconut source)
                render = _coconut_match_set_name_render  #95 (line in Coconut source)

                return _coconut_tail_call_of(Left)([render(msg),])  #95 (line in Coconut source)

        if not _coconut_match_check_1:  #96 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #96 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("name" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("render" in _coconut_match_kwargs)):  #96 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_args[0]  #96 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[1]  #96 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("render")  #96 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_16, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #96 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_fields(_coconut_match_temp_16, Right, 'Right', 1)  # type: _coconut_matched_fields  #96 (line in Coconut source)
                    _coconut_match_set_name_render = _coconut_match_temp_17  #96 (line in Coconut source)
                    if _coconut_match_temp_12 is not None:  #96 (line in Coconut source)
                        _coconut_match_temp_18 = _coconut_match_temp_12[0]  #96 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_18, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #96 (line in Coconut source)
                            _coconut_match_temp_19 = _coconut_match_fields(_coconut_match_temp_18, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #96 (line in Coconut source)
                            if _coconut_match_temp_19 is not None:  #96 (line in Coconut source)
                                if not _coconut_match_kwargs:  #96 (line in Coconut source)
                                    _coconut_match_check_1 = True  #96 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_19 is None:  #96 (line in Coconut source)
                                _coconut_match_check_1 = None  #96 (line in Coconut source)
                                _coconut_match_left_out_1 = (_coconut_match_temp_18, Nothing, 'Nothing', 0, ())  #96 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_12 is None:  #96 (line in Coconut source)
                        _coconut_match_check_1 = None  #96 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_16, Right, 'Right', 1, ())  #96 (line in Coconut source)
            if _coconut_match_check_1:  #96 (line in Coconut source)
                name = _coconut_match_set_name_name  #96 (line in Coconut source)
                render = _coconut_match_set_name_render  #96 (line in Coconut source)

                return _coconut_tail_call_of(Left)([render(MsgInputNotFound(name)),])  #96 (line in Coconut source)

        if not _coconut_match_check_1:  #97 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #97 (line in Coconut source)
            if _coconut_match_args_len == 3:  #97 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[1]  #97 (line in Coconut source)
                if (not TYPE_CHECKING and _coconut_match_temp_12 is _coconut_match_temp_20 or _coconut.isinstance(_coconut_match_temp_20, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right))):  #97 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_fields(_coconut_match_temp_20, Right, 'Right', 1) if TYPE_CHECKING or _coconut_match_temp_12 is not _coconut_match_temp_20 else _coconut_match_temp_20  # type: _coconut_matched_fields  #97 (line in Coconut source)
                    if _coconut_match_temp_21 is not None:  #97 (line in Coconut source)
                        _coconut_match_temp_22 = _coconut_match_temp_21[0]  #97 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_22, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #97 (line in Coconut source)
                            _coconut_match_temp_23 = _coconut_match_fields(_coconut_match_temp_22, Just, 'Just', 1)  # type: _coconut_matched_fields  #97 (line in Coconut source)
                            if _coconut_match_temp_23 is not None:  #97 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_23[0]  #97 (line in Coconut source)
                                if not _coconut_match_kwargs:  #97 (line in Coconut source)
                                    _coconut_match_check_1 = True  #97 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_23 is None:  #97 (line in Coconut source)
                                _coconut_match_check_1 = None  #97 (line in Coconut source)
                                _coconut_match_left_out_1 = (_coconut_match_temp_22, Just, 'Just', 1, ())  #97 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_21 is None:  #97 (line in Coconut source)
                        _coconut_match_check_1 = None  #97 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_20, Right, 'Right', 1, ())  #97 (line in Coconut source)
            if _coconut_match_check_1:  #97 (line in Coconut source)
                x = _coconut_match_set_name_x  #97 (line in Coconut source)

                return _coconut_tail_call_of(Right)(x)  #97 (line in Coconut source)



        if not _coconut_match_check_1:  #89 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _required', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #89 (line in Coconut source)




_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #100 (line in Coconut source)

@_coconut_tco  #104 (line in Coconut source)
def ireq(field: Field[T.Any, _coconut_typevar_A_1], name: str) -> FormInput[T.Any, _coconut_typevar_A_1]:  #100 (line in Coconut source)
    """
    ireq :: (Monad m, RenderMessage (HandlerSite m) FormMessage) => Field m a -> Text -> FormInput m a
    -- a value that has to be there
    """  #104 (line in Coconut source)
    return _coconut_tail_call_of(_input)(field, name, _coconut_partial(_required, name))  #105 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ireq)  #100 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #108 (line in Coconut source)

@_coconut_tco  #111 (line in Coconut source)
def iopt(field: Field[T.Any, _coconut_typevar_A_2], name: str) -> FormInput[T.Any, Maybe[_coconut_typevar_A_2]]:  #108 (line in Coconut source)
    """
    iopt :: Monad m => Field m a -> Text -> FormInput m (Maybe a)
    """  #111 (line in Coconut source)
    return _coconut_tail_call_of(_input)(  #112 (line in Coconut source)
        field, name, lambda found, render: either(lambda msg: Left([render(msg),]), Right, found))  #113 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(iopt)  #108 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #118 (line in Coconut source)

@do  #117 (line in Coconut source)
@_coconut_lazy_annotated  #118 (line in Coconut source)
async def _run(  #118 (line in Coconut source)
    form: FormInput[T.Any, _coconut_typevar_A_3],  #119 (line in Coconut source)
    env: Env,  #120 (line in Coconut source)
    files: FileEnv  #121 (line in Coconut source)
    ) -> HandlerFor[T.Any, Either[_coconut.typing.Sequence[str], _coconut_typevar_A_3]]:  #122 (line in Coconut source)
    site = await getYesod  #123 (line in Coconut source)
    langs = await languages  #124 (line in Coconut source)
    return ((asTypeOf)(form, _EXAMPLE)).unFormInput(site, langs, env, files)  #125 (line in Coconut source)



_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #128 (line in Coconut source)

@_coconut_tco  #129 (line in Coconut source)
def _run_get(form: FormInput[T.Any, _coconut_typevar_A_4]) -> HandlerFor[T.Any, Either[_coconut.typing.Sequence[str], _coconut_typevar_A_4]]:  #128 (line in Coconut source)
    return _coconut_tail_call_of((bind))(T.cast(T.Any, getRequest),  #129 (line in Coconut source)
        (lambda req: _run(form, _grouped(req.reqGetParams), _coconut_frozendict())))  #130 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run_get)  #128 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #134 (line in Coconut source)

@_coconut_tco  #135 (line in Coconut source)
def _run_post(form: FormInput[T.Any, _coconut_typevar_A_5]) -> HandlerFor[T.Any, Either[_coconut.typing.Sequence[str], _coconut_typevar_A_5]]:  #134 (line in Coconut source)
    @_coconut_tco  #135 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #135 (line in Coconut source)
    def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #135 (line in Coconut source)
        if TYPE_CHECKING:  #135 (line in Coconut source)
            _coconut_match_set_name_params = _coconut.unmatched  #135 (line in Coconut source)
            _coconut_match_set_name_files = _coconut.unmatched  #135 (line in Coconut source)
            params = _coconut.unmatched  #136 (line in Coconut source)
            files = _coconut.unmatched  #136 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #136 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #135 (line in Coconut source)
        if not (_coconut_match_args_len == 1):  #135 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((params, files))', _coconut_match_args, _coconut_match_kwargs)  #135 (line in Coconut source)
        _coconut_match_temp_24 = _coconut_match_args[0]  #135 (line in Coconut source)
        if not (((_coconut.isinstance(_coconut_match_temp_24, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_24, _coconut.list) or _coconut.isinstance(_coconut_match_temp_24, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_24, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_24) == 2)):  #135 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((params, files))', _coconut_match_args, _coconut_match_kwargs)  #135 (line in Coconut source)
        _coconut_match_set_name_params = _coconut_match_temp_24[0]  #135 (line in Coconut source)
        _coconut_match_set_name_files = _coconut_match_temp_24[1]  #135 (line in Coconut source)
        if _coconut_match_kwargs:  #135 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((params, files))', _coconut_match_args, _coconut_match_kwargs)  #135 (line in Coconut source)
        params = _coconut_match_set_name_params  #135 (line in Coconut source)
        files = _coconut_match_set_name_files  #135 (line in Coconut source)
        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_24, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_24, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_24, _coconut.str_like_types)):  #135 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((params, files))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #135 (line in Coconut source)
        return _coconut_tail_call_of(_run)(form, _grouped(params), _grouped(files))  #136 (line in Coconut source)

    return _coconut_tail_call_of((bind))(T.cast(T.Any, runRequestBody), (_coconut_lambda_0))  #135 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run_post)  #134 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #140 (line in Coconut source)

@_coconut_tco  #143 (line in Coconut source)
def _or_invalid(  #140 (line in Coconut source)
    found: HandlerFor[T.Any, Either[_coconut.typing.Sequence[str], _coconut_typevar_A_6]]  #141 (line in Coconut source)
    ) -> HandlerFor[T.Any, _coconut_typevar_A_6]:  #142 (line in Coconut source)
    return _coconut_tail_call_of(liftHandler)((bind)(T.cast(T.Any, found), _coconut_partial(either, invalidArgs, pure)))  #143 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_or_invalid)  #140 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #146 (line in Coconut source)

@_coconut_tco  #149 (line in Coconut source)
def _as_result(  #146 (line in Coconut source)
    found: HandlerFor[T.Any, Either[_coconut.typing.Sequence[str], _coconut_typevar_A_7]]  #147 (line in Coconut source)
    ) -> HandlerFor[T.Any, FormResult[_coconut_typevar_A_7]]:  #148 (line in Coconut source)
    return _coconut_tail_call_of(liftHandler)(found.__fmap__(_coconut_lambda_partial(either,  #149 (line in Coconut source)
        lambda errors: FormFailure(errors), lambda x: FormSuccess(x))))  #150 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_as_result)  #146 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #154 (line in Coconut source)

@_coconut_tco  #159 (line in Coconut source)
def runInputGet(form: FormInput[T.Any, _coconut_typevar_A_8]) -> HandlerFor[T.Any, _coconut_typevar_A_8]:  #154 (line in Coconut source)
    """
    runInputGet :: MonadHandler m => FormInput m a -> m a
    -- from the page's query. If something's wrong, that's the request's answer
    --  (see invalidArgs).
    """  #159 (line in Coconut source)
    return _coconut_tail_call_of(_or_invalid)(_run_get(form))  #160 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runInputGet)  #154 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #163 (line in Coconut source)

@_coconut_tco  #168 (line in Coconut source)
def runInputGetResult(  #163 (line in Coconut source)
    form: FormInput[T.Any, _coconut_typevar_A_9]  #164 (line in Coconut source)
    ) -> HandlerFor[T.Any, FormResult[_coconut_typevar_A_9]]:  #165 (line in Coconut source)
    """
    runInputGetResult :: MonadHandler m => FormInput m a -> m (FormResult a)
    """  #168 (line in Coconut source)
    return _coconut_tail_call_of(_as_result)(_run_get(form))  #169 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runInputGetResult)  #163 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #172 (line in Coconut source)

@_coconut_tco  #175 (line in Coconut source)
def runInputPost(form: FormInput[T.Any, _coconut_typevar_A_10]) -> HandlerFor[T.Any, _coconut_typevar_A_10]:  #172 (line in Coconut source)
    """
    runInputPost :: MonadHandler m => FormInput m a -> m a
    """  #175 (line in Coconut source)
    return _coconut_tail_call_of(_or_invalid)(_run_post(form))  #176 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runInputPost)  #172 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #179 (line in Coconut source)

@_coconut_tco  #184 (line in Coconut source)
def runInputPostResult(  #179 (line in Coconut source)
    form: FormInput[T.Any, _coconut_typevar_A_11]  #180 (line in Coconut source)
    ) -> HandlerFor[T.Any, FormResult[_coconut_typevar_A_11]]:  #181 (line in Coconut source)
    """
    runInputPostResult :: MonadHandler m => FormInput m a -> m (FormResult a)
    """  #184 (line in Coconut source)
    return _coconut_tail_call_of(_as_result)(_run_post(form))  #185 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runInputPostResult)  #179 (line in Coconut source)


__all__ = [  #188 (line in Coconut source)
    "FormInput",  #189 (line in Coconut source)
    "runInputGet",  #190 (line in Coconut source)
    "runInputGetResult",  #191 (line in Coconut source)
    "runInputPost",  #192 (line in Coconut source)
    "runInputPostResult",  #193 (line in Coconut source)
    "ireq",  #194 (line in Coconut source)
    "iopt"]  #195 (line in Coconut source)
