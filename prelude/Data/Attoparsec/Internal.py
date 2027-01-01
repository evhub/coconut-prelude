#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x18091800

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../prelude-source/Data/Attoparsec/Internal.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Attoparsec.Internal: the parsers that Data.Attoparsec.Text and
Data.Attoparsec.ByteString share, and what runs them.

A parser is a tree of actions, which _run interprets with an explicit stack of
what's left to do, so long chains of binds don't overflow Python's stack. When
it runs out of input, it returns a Partial that holds that stack.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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



import re as _re  #10 (line in Coconut source)
if TYPE_CHECKING:  #11 (line in Coconut source)
    import typing as T  #11 (line in Coconut source)
else:  #11 (line in Coconut source)
    try:  #11 (line in Coconut source)
        T = _coconut.typing  #11 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #11 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #11 (line in Coconut source)

from prelude.base.classes import Monadic  #13 (line in Coconut source)
from prelude.base.classes import asTypeOf  #13 (line in Coconut source)
from prelude.base.classes import bind  #13 (line in Coconut source)
from prelude.base.classes import pure  #13 (line in Coconut source)
from prelude.base.io import IO  #14 (line in Coconut source)
from prelude.base.io import print  #14 (line in Coconut source)
from prelude.base.show import showParen  #15 (line in Coconut source)
from prelude.base.show import showString  #15 (line in Coconut source)
from prelude.base.show import showsPrec  #15 (line in Coconut source)
from prelude.base.show import ShowS  #15 (line in Coconut source)
from prelude.base.trampoline import Bind  #16 (line in Coconut source)
from prelude.base.types import Maybe  #17 (line in Coconut source)
from prelude.base.types import Just  #17 (line in Coconut source)
from prelude.base.types import nothing  #17 (line in Coconut source)
from prelude.base.types import Either  #17 (line in Coconut source)
from prelude.base.types import Left  #17 (line in Coconut source)
from prelude.base.types import Right  #17 (line in Coconut source)
from prelude.base.types import Unit  #17 (line in Coconut source)
from prelude.Data.Scientific import Scientific  #18 (line in Coconut source)
from prelude.Data.Scientific import _number  #18 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #21 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #29 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #31 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #35 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #43 (line in Coconut source)
_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #45 (line in Coconut source)
if TYPE_CHECKING:  #21 (line in Coconut source)
    class _coconut_data_fields_Parser(_coconut.typing.Tuple['T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #21 (line in Coconut source)
        __match_args__ = ('action',)  #21 (line in Coconut source)
        def __new__(cls, action: 'T.Any') -> 'Parser[_coconut.typing.Any]':  #21 (line in Coconut source)
            raise _coconut.NotImplementedError()  #21 (line in Coconut source)
        @_coconut.property  #21 (line in Coconut source)
        def action(self) -> 'T.Any':  #21 (line in Coconut source)
            raise _coconut.NotImplementedError()  #21 (line in Coconut source)
else:  #21 (line in Coconut source)
    class _coconut_data_fields_Parser(_coconut.NamedTuple("Parser", [("action", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #21 (line in Coconut source)
        __slots__ = ()  #21 (line in Coconut source)
class Parser(_coconut_data_fields_Parser[_coconut_typevar_A_0], Monadic[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #21 (line in Coconut source)
    """
    data Parser i a
    -- a parser of strs or of bytes. As an Alternative (or a Monoid),
    --  x `alt` y runs y from where x started if x fails, no matter how much
    --  x had read.
    """  #27 (line in Coconut source)
    __slots__ = ()  #21 (line in Coconut source)
    _coconut_is_data = True  #21 (line in Coconut source)
    __match_args__ = ('action',)  #21 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #21 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #21 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #21 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #21 (line in Coconut source)
    def __eq__(self, other):  #21 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #21 (line in Coconut source)
    def __hash__(self):  #21 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #21 (line in Coconut source)
    if not TYPE_CHECKING:  #21 (line in Coconut source)
        action: T.Any  #21 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #21 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #21 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #21 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #21 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #21 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (action,) = _coconut.data_field_getters(1)  #21 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #21 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #21 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #21 (line in Coconut source)
        __iter_getitem__ = None  #21 (line in Coconut source)

    @staticmethod  #28 (line in Coconut source)
    def __pure__(x: _coconut_typevar_B_0) -> Parser[_coconut_typevar_B_0]:  #29 (line in Coconut source)
        return Parser(_Return(x))  #29 (line in Coconut source)


    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_1]) -> Parser[_coconut_typevar_B_1]:  #31 (line in Coconut source)
        return Parser(  #31 (line in Coconut source)
            Bind(self, lambda x: Parser(_Return(func(x)))))  #32 (line in Coconut source)


    def __bind__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], Parser[_coconut_typevar_B_2]]) -> Parser[_coconut_typevar_B_2]:  #35 (line in Coconut source)
        return Parser(Bind(self, func))  #35 (line in Coconut source)


    @staticmethod  #37 (line in Coconut source)
    def __fail__(msg: str) -> Parser[T.Any]:  #38 (line in Coconut source)
        return Parser(_Fail("Failed reading: " + msg))  #38 (line in Coconut source)


    @staticmethod  #40 (line in Coconut source)
    @_coconut_tco  #41 (line in Coconut source)
    def __empty__() -> Parser[T.Any]:  #41 (line in Coconut source)
        return _coconut_tail_call_of(Parser.__fail__)("empty")  #41 (line in Coconut source)


    def __alt__(self, other: Parser[_coconut_typevar_B_3]) -> Parser[_coconut.Union[_coconut_typevar_A_0, _coconut_typevar_B_3]]:  #43 (line in Coconut source)
        return Parser(_Alt(self, other))  #43 (line in Coconut source)


    def __mappend__(self, other: Parser[_coconut_typevar_B_4]) -> Parser[_coconut.Union[_coconut_typevar_A_0, _coconut_typevar_B_4]]:  #45 (line in Coconut source)
        return Parser(  #45 (line in Coconut source)
            _Alt(self, other))  #46 (line in Coconut source)


    @staticmethod  #49 (line in Coconut source)
    @_coconut_tco  #50 (line in Coconut source)
    def __mempty__() -> Parser[T.Any]:  #50 (line in Coconut source)
        return _coconut_tail_call_of(Parser.__fail__)("mempty")  #50 (line in Coconut source)


    def __repr__(self) -> str:  #52 (line in Coconut source)
        return "<Parser>"  #52 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('action',))  #52 (line in Coconut source)

@_coconut_tco  #55 (line in Coconut source)
def asParser(p: T.Any) -> Parser[T.Any]:  #55 (line in Coconut source)
    """
    asParser :: Parser i a -> Parser i a
    -- resolves placeholders like pure(x) to Parser
    """  #59 (line in Coconut source)
    return _coconut_tail_call_of((asTypeOf))(p, _nullParser)  #60 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asParser)  #55 (line in Coconut source)


class _coconut_union_IResult(_coconut.union_base):  #63 (line in Coconut source)
    """
    data IResult i r = Fail i [String] String | Partial (i -> IResult i r) | Done i r
    -- the result of a parser: it failed (with the rest of the input, the
    --  names that <?> gave to what it was parsing, and a message), it needs
    --  more input (call resume with it, or with an empty str or bytes if
    --  there isn't any), or it's done (with the rest of the input)
    """  #70 (line in Coconut source)
    __slots__ = ()  #63 (line in Coconut source)
    if TYPE_CHECKING:  #63 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Fail], _coconut.typing.Type[Partial], _coconut.typing.Type[Done]], ...]]'  #63 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_IResult]]'  #63 (line in Coconut source)
    else:  #63 (line in Coconut source)
        _coconut_union_variants = ('Fail', 'Partial', 'Done')  #63 (line in Coconut source)

    if TYPE_CHECKING:  #76 (line in Coconut source)
        def __fmap__(self: IResult, func: _coconut.typing.Callable[[T.Any], T.Any]) -> IResult:  # pyright: ignore[reportGeneralTypeIssues]  #76 (line in Coconut source)

            if _coconut.isinstance(self, Done):  #78 (line in Coconut source)
                rest = self.rest  #78 (line in Coconut source)
                x = self.x  #78 (line in Coconut source)
                return Done(rest, func(x))  #78 (line in Coconut source)
            if _coconut.isinstance(self, Partial):  #79 (line in Coconut source)
                resume = self.resume  #79 (line in Coconut source)
                return Partial(_coconut_base_compose(resume, (_coconut.operator.methodcaller("__fmap__", func), 0, False)))  #79 (line in Coconut source)
            failed = self  #80 (line in Coconut source)
            return failed  #80 (line in Coconut source)

    else:  #76 (line in Coconut source)
        @_coconut_match_params('1 self, func', {"func": '_coconut.typing.Callable[[T.Any], T.Any]', "return": 'IResult'}, classdict=_coconut.locals())  #76 (line in Coconut source)
        def __fmap__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #76 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #76 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #76 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #76 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #76 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #76 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #76 (line in Coconut source)
            if not _coconut_match_check_0:  #78 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #78 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #78 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #78 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #78 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_0, Done):  #78 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is Done and _coconut.len(_coconut_match_temp_0) == 2 else _coconut_match_data_fields(_coconut_match_temp_0, Done, 'Done', 2)  #78 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_1  #78 (line in Coconut source)
                        if _coconut_match_temp_2 is not None:  #78 (line in Coconut source)
                            _coconut_match_set_name_rest = _coconut_match_temp_2[0]  #78 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_2[1]  #78 (line in Coconut source)
                            if not _coconut_match_kwargs:  #78 (line in Coconut source)
                                _coconut_match_check_0 = True  #78 (line in Coconut source)
                if _coconut_match_check_0:  #78 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #78 (line in Coconut source)
                    x = _coconut_match_set_name_x  #78 (line in Coconut source)
                    func = _coconut_match_set_name_func  #78 (line in Coconut source)

                    return Done(rest, func(x))  #78 (line in Coconut source)

            if not _coconut_match_check_0:  #79 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #79 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #79 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[0]  #79 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #79 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_3, Partial):  #79 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_temp_3 if _coconut_type(_coconut_match_temp_3) is Partial and _coconut.len(_coconut_match_temp_3) == 1 else _coconut_match_data_fields(_coconut_match_temp_3, Partial, 'Partial', 1)  #79 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_4  #79 (line in Coconut source)
                        if _coconut_match_temp_5 is not None:  #79 (line in Coconut source)
                            _coconut_match_set_name_resume = _coconut_match_temp_5[0]  #79 (line in Coconut source)
                            if not _coconut_match_kwargs:  #79 (line in Coconut source)
                                _coconut_match_check_0 = True  #79 (line in Coconut source)
                if _coconut_match_check_0:  #79 (line in Coconut source)
                    resume = _coconut_match_set_name_resume  #79 (line in Coconut source)
                    func = _coconut_match_set_name_func  #79 (line in Coconut source)

                    return Partial(_coconut_base_compose(resume, (_coconut.operator.methodcaller("__fmap__", func), 0, False)))  #79 (line in Coconut source)

            if not _coconut_match_check_0:  #80 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #80 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("failed" not in _coconut_match_kwargs):  #80 (line in Coconut source)
                    _coconut_match_set_name_failed = _coconut_match_args[0]  #80 (line in Coconut source)
                    if not _coconut_match_kwargs:  #80 (line in Coconut source)
                        _coconut_match_check_0 = True  #80 (line in Coconut source)
                if _coconut_match_check_0:  #80 (line in Coconut source)
                    failed = _coconut_match_set_name_failed  #80 (line in Coconut source)

                    return failed  #80 (line in Coconut source)


            if _coconut_match_check_0 is False:  #76 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __fmap__', _coconut_match_args, _coconut_match_kwargs)  #76 (line in Coconut source)




    if TYPE_CHECKING:  #82 (line in Coconut source)
        @_coconut_tco  #82 (line in Coconut source)
        def __showsPrec__(self: IResult, d: int) -> ShowS:  # pyright: ignore[reportGeneralTypeIssues]  #82 (line in Coconut source)

            if _coconut.isinstance(self, Partial):  #84 (line in Coconut source)
                return showParen(d > 10, showString("Partial _"))  #84 (line in Coconut source)
            result = self  #85 (line in Coconut source)
            _coconut_where_shown_0 = " ".join(  #86 (line in Coconut source)
                [type(result).__name__, *(showsPrec(11, x)("") for x in result)])  #87 (line in Coconut source)


            # What a Parser can hold (besides a Bind), for _run to interpret:


            return showParen(d > 10, showString(_coconut_where_shown_0))  #85 (line in Coconut source)

    else:  #82 (line in Coconut source)
        @_coconut_tco  #82 (line in Coconut source)
        @_coconut_match_params('1 self, d', {"d": 'int', "return": 'ShowS'}, classdict=_coconut.locals())  #82 (line in Coconut source)
        def __showsPrec__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #82 (line in Coconut source)

            _coconut_match_check_1 = False  # type: _coconut.bool  #82 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #82 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #82 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #82 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #82 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #82 (line in Coconut source)
            if not _coconut_match_check_1:  #84 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #84 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("d" in _coconut_match_kwargs)):  #84 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[0]  #84 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("d")  #84 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_6, Partial):  #84 (line in Coconut source)
                        _coconut_match_temp_8 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is Partial and _coconut.len(_coconut_match_temp_6) == 1 else _coconut_match_data_fields(_coconut_match_temp_6, Partial, 'Partial', 1)  #84 (line in Coconut source)
                        _coconut_match_set_name_d = _coconut_match_temp_7  #84 (line in Coconut source)
                        if _coconut_match_temp_8 is not None:  #84 (line in Coconut source)
                            if not _coconut_match_kwargs:  #84 (line in Coconut source)
                                _coconut_match_check_1 = True  #84 (line in Coconut source)
                if _coconut_match_check_1:  #84 (line in Coconut source)
                    d = _coconut_match_set_name_d  #84 (line in Coconut source)

                    return _coconut_tail_call_of(showParen)(d > 10, showString("Partial _"))  #84 (line in Coconut source)

            if not _coconut_match_check_1:  #85 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #85 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("result" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("d" in _coconut_match_kwargs)):  #85 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("result")  #85 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("d")  #85 (line in Coconut source)
                    _coconut_match_set_name_result = _coconut_match_temp_9  #85 (line in Coconut source)
                    _coconut_match_set_name_d = _coconut_match_temp_10  #85 (line in Coconut source)
                    if not _coconut_match_kwargs:  #85 (line in Coconut source)
                        _coconut_match_check_1 = True  #85 (line in Coconut source)
                if _coconut_match_check_1:  #85 (line in Coconut source)
                    result = _coconut_match_set_name_result  #85 (line in Coconut source)
                    d = _coconut_match_set_name_d  #85 (line in Coconut source)

                    _coconut_where_shown_0 = " ".join(  #86 (line in Coconut source)
                        [type(result).__name__, *(showsPrec(11, x)("") for x in result)])  #87 (line in Coconut source)





                    return _coconut_tail_call_of(showParen)(d > 10, showString(_coconut_where_shown_0))  #85 (line in Coconut source)


            if _coconut_match_check_1 is False:  #82 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __showsPrec__', _coconut_match_args, _coconut_match_kwargs)  #82 (line in Coconut source)




    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #63 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_IResult = _coconut.class_named(_coconut_py_str('IResult'))(_coconut_union_IResult)  #63 (line in Coconut source)
class Fail(_coconut_union_IResult, _coconut.NamedTuple("Fail", [("rest", 'T.Any'), ("contexts", 'T.List[str]'), ("msg", 'str')]), _coconut.union_variant):  #71 (line in Coconut source)
    __slots__ = ()  #71 (line in Coconut source)
    _coconut_is_data = True  #71 (line in Coconut source)
    __match_args__ = ('rest', 'contexts', 'msg')  #71 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #71 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #71 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #71 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #71 (line in Coconut source)
    def __eq__(self, other):  #71 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #71 (line in Coconut source)
    def __hash__(self):  #71 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #71 (line in Coconut source)
    if not TYPE_CHECKING:  #71 (line in Coconut source)
        rest: T.Any  #71 (line in Coconut source)
        contexts: T.List[str]  #71 (line in Coconut source)
        msg: str  #71 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #71 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #71 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #71 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #71 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #71 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (rest, contexts, msg,) = _coconut.data_field_getters(3)  #71 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #71 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('rest', 'contexts', 'msg'))  #71 (line in Coconut source)
class Partial(_coconut_union_IResult, _coconut.NamedTuple("Partial", [("resume", '_coconut.typing.Callable[[T.Any], T.Any]')]), _coconut.union_variant):  #72 (line in Coconut source)
    __slots__ = ()  #72 (line in Coconut source)
    _coconut_is_data = True  #72 (line in Coconut source)
    __match_args__ = ('resume',)  #72 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #72 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #72 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #72 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #72 (line in Coconut source)
    def __eq__(self, other):  #72 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #72 (line in Coconut source)
    def __hash__(self):  #72 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #72 (line in Coconut source)
    if not TYPE_CHECKING:  #72 (line in Coconut source)
        resume: _coconut.typing.Callable[[T.Any], T.Any]  #72 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #72 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #72 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #72 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #72 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #72 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (resume,) = _coconut.data_field_getters(1)  #72 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #72 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('resume',))  #72 (line in Coconut source)
class Done(_coconut_union_IResult, _coconut.NamedTuple("Done", [("rest", 'T.Any'), ("x", 'T.Any')]), _coconut.union_variant):  #73 (line in Coconut source)
    __slots__ = ()  #73 (line in Coconut source)
    _coconut_is_data = True  #73 (line in Coconut source)
    __match_args__ = ('rest', 'x')  #73 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #73 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #73 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #73 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #73 (line in Coconut source)
    def __eq__(self, other):  #73 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #73 (line in Coconut source)
    def __hash__(self):  #73 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #73 (line in Coconut source)
    if not TYPE_CHECKING:  #73 (line in Coconut source)
        rest: T.Any  #73 (line in Coconut source)
        x: T.Any  #73 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #73 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #73 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #73 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #73 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #73 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (rest, x,) = _coconut.data_field_getters(2)  #73 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #73 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('rest', 'x'))  #73 (line in Coconut source)

if TYPE_CHECKING:  #63 (line in Coconut source)
    IResult: _coconut.typing.TypeAlias = Fail | Partial | Done  #63 (line in Coconut source)
else:  #63 (line in Coconut source)
    _coconut_union_IResult.__union_variants__ = (Fail, Partial, Done)  #63 (line in Coconut source)
    _coconut_union_IResult.__union__ = _coconut_union_IResult  #63 (line in Coconut source)
    IResult = _coconut_union_IResult  #63 (line in Coconut source)

class _Return(_coconut.collections.namedtuple("_Return", ('x',))):  #94 (line in Coconut source)
    """pure(x)."""  #95 (line in Coconut source)


    __slots__ = ()  #94 (line in Coconut source)
    _coconut_is_data = True  #94 (line in Coconut source)
    __match_args__ = ('x',)  #94 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #94 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #94 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #94 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #94 (line in Coconut source)
    def __eq__(self, other):  #94 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #94 (line in Coconut source)
    def __hash__(self):  #94 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #94 (line in Coconut source)
    if not TYPE_CHECKING:  #94 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #94 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #94 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #94 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #94 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #94 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #94 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #94 (line in Coconut source)

class _Fail(_coconut.collections.namedtuple("_Fail", ('msg',))):  #98 (line in Coconut source)
    """Fails with msg."""  #99 (line in Coconut source)


    __slots__ = ()  #98 (line in Coconut source)
    _coconut_is_data = True  #98 (line in Coconut source)
    __match_args__ = ('msg',)  #98 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #98 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #98 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #98 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #98 (line in Coconut source)
    def __eq__(self, other):  #98 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #98 (line in Coconut source)
    def __hash__(self):  #98 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #98 (line in Coconut source)
    if not TYPE_CHECKING:  #98 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #98 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #98 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #98 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #98 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #98 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (msg,) = _coconut.data_field_getters(1)  #98 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #98 (line in Coconut source)

class _Read(_coconut.collections.namedtuple("_Read", ('step',))):  #102 (line in Coconut source)
    """
    Reads some input: step(buf, start, done) returns Right((result, new
    start)), Left(an error message), or, if it needs more than what's in
    buf[start:], a step to go on with (which it shouldn't do if done), or a
    _Wait with one.
    """  #108 (line in Coconut source)


    __slots__ = ()  #102 (line in Coconut source)
    _coconut_is_data = True  #102 (line in Coconut source)
    __match_args__ = ('step',)  #102 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #102 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #102 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #102 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #102 (line in Coconut source)
    def __eq__(self, other):  #102 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #102 (line in Coconut source)
    def __hash__(self):  #102 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #102 (line in Coconut source)
    if not TYPE_CHECKING:  #102 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #102 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #102 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #102 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #102 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #102 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (step,) = _coconut.data_field_getters(1)  #102 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #102 (line in Coconut source)

class _Wait(_coconut.collections.namedtuple("_Wait", ('size', 'step'))):  #111 (line in Coconut source)
    """A step that can't go on until there are size elements to read, so that the pieces until then can be joined at once."""  #112 (line in Coconut source)


    __slots__ = ()  #111 (line in Coconut source)
    _coconut_is_data = True  #111 (line in Coconut source)
    __match_args__ = ('size', 'step')  #111 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #111 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #111 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #111 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #111 (line in Coconut source)
    def __eq__(self, other):  #111 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #111 (line in Coconut source)
    def __hash__(self):  #111 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #111 (line in Coconut source)
    if not TYPE_CHECKING:  #111 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #111 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #111 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #111 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #111 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #111 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (size, step,) = _coconut.data_field_getters(2)  #111 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #111 (line in Coconut source)

class _Alt(_coconut.collections.namedtuple("_Alt", ('first', 'second'))):  #115 (line in Coconut source)
    """first `alt` second."""  #116 (line in Coconut source)


    __slots__ = ()  #115 (line in Coconut source)
    _coconut_is_data = True  #115 (line in Coconut source)
    __match_args__ = ('first', 'second')  #115 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #115 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #115 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #115 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #115 (line in Coconut source)
    def __eq__(self, other):  #115 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #115 (line in Coconut source)
    def __hash__(self):  #115 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #115 (line in Coconut source)
    if not TYPE_CHECKING:  #115 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #115 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #115 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #115 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #115 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #115 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (first, second,) = _coconut.data_field_getters(2)  #115 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #115 (line in Coconut source)

class _Named(_coconut.collections.namedtuple("_Named", ('name', 'p'))):  #119 (line in Coconut source)
    """p <?> name."""  #120 (line in Coconut source)


    __slots__ = ()  #119 (line in Coconut source)
    _coconut_is_data = True  #119 (line in Coconut source)
    __match_args__ = ('name', 'p')  #119 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #119 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #119 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #119 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #119 (line in Coconut source)
    def __eq__(self, other):  #119 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #119 (line in Coconut source)
    def __hash__(self):  #119 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #119 (line in Coconut source)
    if not TYPE_CHECKING:  #119 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #119 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #119 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #119 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #119 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #119 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, p,) = _coconut.data_field_getters(2)  #119 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #119 (line in Coconut source)

class _LookAhead(_coconut.collections.namedtuple("_LookAhead", ('p',))):  #123 (line in Coconut source)
    """Runs p, and goes back to where it started."""  #124 (line in Coconut source)


    __slots__ = ()  #123 (line in Coconut source)
    _coconut_is_data = True  #123 (line in Coconut source)
    __match_args__ = ('p',)  #123 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #123 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #123 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #123 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #123 (line in Coconut source)
    def __eq__(self, other):  #123 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #123 (line in Coconut source)
    def __hash__(self):  #123 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #123 (line in Coconut source)
    if not TYPE_CHECKING:  #123 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #123 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #123 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #123 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #123 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #123 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (p,) = _coconut.data_field_getters(1)  #123 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #123 (line in Coconut source)

class _Match(_coconut.collections.namedtuple("_Match", ('p',))):  #127 (line in Coconut source)
    """Runs p, and gives the input that it read as well."""  #128 (line in Coconut source)


    # The interpreter. The input is a buffer, which starts at position base of the
    #  whole input; pos counts from there too. The frames are what's left to do, as
    #  a linked list, (frame, rest) or (): a function from a Bind, or one of the
    #  data types below.


    __slots__ = ()  #127 (line in Coconut source)
    _coconut_is_data = True  #127 (line in Coconut source)
    __match_args__ = ('p',)  #127 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #127 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #127 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #127 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #127 (line in Coconut source)
    def __eq__(self, other):  #127 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #127 (line in Coconut source)
    def __hash__(self):  #127 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #127 (line in Coconut source)
    if not TYPE_CHECKING:  #127 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #127 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #127 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #127 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #127 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #127 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (p,) = _coconut.data_field_getters(1)  #127 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #127 (line in Coconut source)

class _Input(_coconut.collections.namedtuple("_Input", ('buf', 'base', 'done'))):  #137 (line in Coconut source)
    __slots__ = ()  #137 (line in Coconut source)
    _coconut_is_data = True  #137 (line in Coconut source)
    __match_args__ = ('buf', 'base', 'done')  #137 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #137 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #137 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #137 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #137 (line in Coconut source)
    def __eq__(self, other):  #137 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #137 (line in Coconut source)
    def __hash__(self):  #137 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #137 (line in Coconut source)
    if not TYPE_CHECKING:  #137 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #137 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #137 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #137 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #137 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #137 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (buf, base, done,) = _coconut.data_field_getters(3)  #137 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #137 (line in Coconut source)



class _Or(_coconut.collections.namedtuple("_Or", ('second', 'pos'))):  #140 (line in Coconut source)
    """If this fails, runs second from pos."""  #141 (line in Coconut source)


    __slots__ = ()  #140 (line in Coconut source)
    _coconut_is_data = True  #140 (line in Coconut source)
    __match_args__ = ('second', 'pos')  #140 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #140 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #140 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #140 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #140 (line in Coconut source)
    def __eq__(self, other):  #140 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #140 (line in Coconut source)
    def __hash__(self):  #140 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #140 (line in Coconut source)
    if not TYPE_CHECKING:  #140 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #140 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #140 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #140 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #140 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #140 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (second, pos,) = _coconut.data_field_getters(2)  #140 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #140 (line in Coconut source)

class _Back(_coconut.collections.namedtuple("_Back", ('pos',))):  #144 (line in Coconut source)
    """Goes back to pos."""  #145 (line in Coconut source)


    __slots__ = ()  #144 (line in Coconut source)
    _coconut_is_data = True  #144 (line in Coconut source)
    __match_args__ = ('pos',)  #144 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #144 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #144 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #144 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #144 (line in Coconut source)
    def __eq__(self, other):  #144 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #144 (line in Coconut source)
    def __hash__(self):  #144 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #144 (line in Coconut source)
    if not TYPE_CHECKING:  #144 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #144 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #144 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #144 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #144 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #144 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (pos,) = _coconut.data_field_getters(1)  #144 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #144 (line in Coconut source)

class _Matched(_coconut.collections.namedtuple("_Matched", ('pos',))):  #148 (line in Coconut source)
    """Adds the input since pos to the result."""  #149 (line in Coconut source)


    __slots__ = ()  #148 (line in Coconut source)
    _coconut_is_data = True  #148 (line in Coconut source)
    __match_args__ = ('pos',)  #148 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #148 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #148 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #148 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #148 (line in Coconut source)
    def __eq__(self, other):  #148 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #148 (line in Coconut source)
    def __hash__(self):  #148 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #148 (line in Coconut source)
    if not TYPE_CHECKING:  #148 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #148 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #148 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #148 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #148 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #148 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (pos,) = _coconut.data_field_getters(1)  #148 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #148 (line in Coconut source)

class _Name(_coconut.collections.namedtuple("_Name", ('name',))):  #152 (line in Coconut source)
    """Adds name to an error's contexts."""  #153 (line in Coconut source)


    __slots__ = ()  #152 (line in Coconut source)
    _coconut_is_data = True  #152 (line in Coconut source)
    __match_args__ = ('name',)  #152 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #152 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #152 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #152 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #152 (line in Coconut source)
    def __eq__(self, other):  #152 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #152 (line in Coconut source)
    def __hash__(self):  #152 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #152 (line in Coconut source)
    if not TYPE_CHECKING:  #152 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #152 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #152 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #152 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #152 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #152 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name,) = _coconut.data_field_getters(1)  #152 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #152 (line in Coconut source)

@_coconut_tco  #156 (line in Coconut source)
def _run(p: Parser[T.Any], inp: _Input, pos: int, frames: T.Any) -> IResult:  #156 (line in Coconut source)
    while True:  #156 (line in Coconut source)
        _coconut_case_match_to_0 = p.action  #157 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #158 (line in Coconut source)
        if TYPE_CHECKING:  #158 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #158 (line in Coconut source)
            _coconut_match_set_name_inner = _coconut.unmatched  #158 (line in Coconut source)
            _coconut_match_set_name_func = _coconut.unmatched  #158 (line in Coconut source)
            inner = _coconut.unmatched  #158 (line in Coconut source)
            func = _coconut.unmatched  #158 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Bind if TYPE_CHECKING or _coconut_type(Bind) is _coconut_type else _coconut_checkable(Bind)):  #158 (line in Coconut source)
            _coconut_match_temp_11 = _coconut_match_fields(_coconut_case_match_to_0, Bind, 'Bind', 2)  # type: _coconut_matched_fields  #158 (line in Coconut source)
            if _coconut_match_temp_11 is not None:  #158 (line in Coconut source)
                _coconut_match_set_name_inner = _coconut_match_temp_11[0]  #158 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_11[1]  #158 (line in Coconut source)
                _coconut_case_match_check_0 = True  #158 (line in Coconut source)
        if _coconut_case_match_check_0:  #158 (line in Coconut source)
            inner = _coconut_match_set_name_inner  #158 (line in Coconut source)
            func = _coconut_match_set_name_func  #158 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #158 (line in Coconut source)
            try:  #159 (line in Coconut source)
                _coconut_tre_check_0 = _run is _coconut_recursive_func_0  #159 (line in Coconut source)
            except _coconut.NameError:  #159 (line in Coconut source)
                _coconut_tre_check_0 = False  #159 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #159 (line in Coconut source)
                (p, inp, pos, frames,) = (asParser(inner), inp, pos, (func, frames),)  #159 (line in Coconut source)
                continue  #159 (line in Coconut source)
            else:  #159 (line in Coconut source)
                return _coconut_tail_call_of(_run)(asParser(inner), inp, pos, (func, frames))  #159 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #160 (line in Coconut source)
            if TYPE_CHECKING:  #160 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #160 (line in Coconut source)
                _coconut_match_set_name_step = _coconut.unmatched  #160 (line in Coconut source)
                step = _coconut.unmatched  #160 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Read):  #160 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is _Read and _coconut.len(_coconut_case_match_to_0) == 1 else _coconut_match_data_fields(_coconut_case_match_to_0, _Read, '_Read', 1)  #160 (line in Coconut source)
                if _coconut_match_temp_12 is not None:  #160 (line in Coconut source)
                    _coconut_match_set_name_step = _coconut_match_temp_12[0]  #160 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #160 (line in Coconut source)
            if _coconut_case_match_check_0:  #160 (line in Coconut source)
                step = _coconut_match_set_name_step  #160 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #160 (line in Coconut source)
                return _coconut_tail_call_of(_step)(step, inp, pos, frames)  #161 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #162 (line in Coconut source)
            if TYPE_CHECKING:  #162 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #162 (line in Coconut source)
                _coconut_match_set_name_x = _coconut.unmatched  #162 (line in Coconut source)
                x = _coconut.unmatched  #162 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Return):  #162 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is _Return and _coconut.len(_coconut_case_match_to_0) == 1 else _coconut_match_data_fields(_coconut_case_match_to_0, _Return, '_Return', 1)  #162 (line in Coconut source)
                if _coconut_match_temp_13 is not None:  #162 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_13[0]  #162 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #162 (line in Coconut source)
            if _coconut_case_match_check_0:  #162 (line in Coconut source)
                x = _coconut_match_set_name_x  #162 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #162 (line in Coconut source)
                return _coconut_tail_call_of(_succeed)(x, inp, pos, frames)  #163 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #164 (line in Coconut source)
            if TYPE_CHECKING:  #164 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #164 (line in Coconut source)
                _coconut_match_set_name_first = _coconut.unmatched  #164 (line in Coconut source)
                _coconut_match_set_name_second = _coconut.unmatched  #164 (line in Coconut source)
                first = _coconut.unmatched  #164 (line in Coconut source)
                second = _coconut.unmatched  #164 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Alt):  #164 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is _Alt and _coconut.len(_coconut_case_match_to_0) == 2 else _coconut_match_data_fields(_coconut_case_match_to_0, _Alt, '_Alt', 2)  #164 (line in Coconut source)
                if _coconut_match_temp_14 is not None:  #164 (line in Coconut source)
                    _coconut_match_set_name_first = _coconut_match_temp_14[0]  #164 (line in Coconut source)
                    _coconut_match_set_name_second = _coconut_match_temp_14[1]  #164 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #164 (line in Coconut source)
            if _coconut_case_match_check_0:  #164 (line in Coconut source)
                first = _coconut_match_set_name_first  #164 (line in Coconut source)
                second = _coconut_match_set_name_second  #164 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #164 (line in Coconut source)
                try:  #165 (line in Coconut source)
                    _coconut_tre_check_0 = _run is _coconut_recursive_func_0  #165 (line in Coconut source)
                except _coconut.NameError:  #165 (line in Coconut source)
                    _coconut_tre_check_0 = False  #165 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #165 (line in Coconut source)
                    (p, inp, pos, frames,) = (asParser(first), inp, pos, (_Or(second, pos), frames),)  #165 (line in Coconut source)
                    continue  #165 (line in Coconut source)
                else:  #165 (line in Coconut source)
                    return _coconut_tail_call_of(_run)(asParser(first), inp, pos, (_Or(second, pos), frames))  #165 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #166 (line in Coconut source)
            if TYPE_CHECKING:  #166 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #166 (line in Coconut source)
                _coconut_match_set_name_name = _coconut.unmatched  #166 (line in Coconut source)
                _coconut_match_set_name_named = _coconut.unmatched  #166 (line in Coconut source)
                name = _coconut.unmatched  #166 (line in Coconut source)
                named = _coconut.unmatched  #166 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Named):  #166 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is _Named and _coconut.len(_coconut_case_match_to_0) == 2 else _coconut_match_data_fields(_coconut_case_match_to_0, _Named, '_Named', 2)  #166 (line in Coconut source)
                if _coconut_match_temp_15 is not None:  #166 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_match_temp_15[0]  #166 (line in Coconut source)
                    _coconut_match_set_name_named = _coconut_match_temp_15[1]  #166 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #166 (line in Coconut source)
            if _coconut_case_match_check_0:  #166 (line in Coconut source)
                name = _coconut_match_set_name_name  #166 (line in Coconut source)
                named = _coconut_match_set_name_named  #166 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #166 (line in Coconut source)
                try:  #167 (line in Coconut source)
                    _coconut_tre_check_0 = _run is _coconut_recursive_func_0  #167 (line in Coconut source)
                except _coconut.NameError:  #167 (line in Coconut source)
                    _coconut_tre_check_0 = False  #167 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #167 (line in Coconut source)
                    (p, inp, pos, frames,) = (asParser(named), inp, pos, (_Name(name), frames),)  #167 (line in Coconut source)
                    continue  #167 (line in Coconut source)
                else:  #167 (line in Coconut source)
                    return _coconut_tail_call_of(_run)(asParser(named), inp, pos, (_Name(name), frames))  #167 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #168 (line in Coconut source)
            if TYPE_CHECKING:  #168 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #168 (line in Coconut source)
                _coconut_match_set_name_msg = _coconut.unmatched  #168 (line in Coconut source)
                msg = _coconut.unmatched  #168 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Fail):  #168 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is _Fail and _coconut.len(_coconut_case_match_to_0) == 1 else _coconut_match_data_fields(_coconut_case_match_to_0, _Fail, '_Fail', 1)  #168 (line in Coconut source)
                if _coconut_match_temp_16 is not None:  #168 (line in Coconut source)
                    _coconut_match_set_name_msg = _coconut_match_temp_16[0]  #168 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #168 (line in Coconut source)
            if _coconut_case_match_check_0:  #168 (line in Coconut source)
                msg = _coconut_match_set_name_msg  #168 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #168 (line in Coconut source)
                return _coconut_tail_call_of(_give_up)([], msg, inp, pos, frames)  #169 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #170 (line in Coconut source)
            if TYPE_CHECKING:  #170 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #170 (line in Coconut source)
                _coconut_match_set_name_ahead = _coconut.unmatched  #170 (line in Coconut source)
                ahead = _coconut.unmatched  #170 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _LookAhead):  #170 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is _LookAhead and _coconut.len(_coconut_case_match_to_0) == 1 else _coconut_match_data_fields(_coconut_case_match_to_0, _LookAhead, '_LookAhead', 1)  #170 (line in Coconut source)
                if _coconut_match_temp_17 is not None:  #170 (line in Coconut source)
                    _coconut_match_set_name_ahead = _coconut_match_temp_17[0]  #170 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #170 (line in Coconut source)
            if _coconut_case_match_check_0:  #170 (line in Coconut source)
                ahead = _coconut_match_set_name_ahead  #170 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #170 (line in Coconut source)
                try:  #171 (line in Coconut source)
                    _coconut_tre_check_0 = _run is _coconut_recursive_func_0  #171 (line in Coconut source)
                except _coconut.NameError:  #171 (line in Coconut source)
                    _coconut_tre_check_0 = False  #171 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #171 (line in Coconut source)
                    (p, inp, pos, frames,) = (asParser(ahead), inp, pos, (_Back(pos), frames),)  #171 (line in Coconut source)
                    continue  #171 (line in Coconut source)
                else:  #171 (line in Coconut source)
                    return _coconut_tail_call_of(_run)(asParser(ahead), inp, pos, (_Back(pos), frames))  #171 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #172 (line in Coconut source)
            if TYPE_CHECKING:  #172 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #172 (line in Coconut source)
                _coconut_match_set_name_matched = _coconut.unmatched  #172 (line in Coconut source)
                matched = _coconut.unmatched  #172 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Match):  #172 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is _Match and _coconut.len(_coconut_case_match_to_0) == 1 else _coconut_match_data_fields(_coconut_case_match_to_0, _Match, '_Match', 1)  #172 (line in Coconut source)
                if _coconut_match_temp_18 is not None:  #172 (line in Coconut source)
                    _coconut_match_set_name_matched = _coconut_match_temp_18[0]  #172 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #172 (line in Coconut source)
            if _coconut_case_match_check_0:  #172 (line in Coconut source)
                matched = _coconut_match_set_name_matched  #172 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #172 (line in Coconut source)
                try:  #173 (line in Coconut source)
                    _coconut_tre_check_0 = _run is _coconut_recursive_func_0  #173 (line in Coconut source)
                except _coconut.NameError:  #173 (line in Coconut source)
                    _coconut_tre_check_0 = False  #173 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #173 (line in Coconut source)
                    (p, inp, pos, frames,) = (asParser(matched), inp, pos, (_Matched(pos), frames),)  #173 (line in Coconut source)
                    continue  #173 (line in Coconut source)
                else:  #173 (line in Coconut source)
                    return _coconut_tail_call_of(_run)(asParser(matched), inp, pos, (_Matched(pos), frames))  #173 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #174 (line in Coconut source)
            raise TypeError(f"not a Parser: {p!r}")  #175 (line in Coconut source)
        return None  #156 (line in Coconut source)

_coconut_recursive_func_0 = _run  #156 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run)  #156 (line in Coconut source)


@_coconut_tco  #178 (line in Coconut source)
def _step(step: T.Any, inp: _Input, pos: int, frames: T.Any) -> IResult:  #178 (line in Coconut source)
    _coconut_case_match_to_1 = step(inp.buf, pos - inp.base, inp.done)  #179 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #180 (line in Coconut source)
    if TYPE_CHECKING:  #180 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #180 (line in Coconut source)
        _coconut_match_set_name_x = _coconut.unmatched  #180 (line in Coconut source)
        _coconut_match_set_name_new_start = _coconut.unmatched  #180 (line in Coconut source)
        x = _coconut.unmatched  #180 (line in Coconut source)
        new_start = _coconut.unmatched  #180 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #180 (line in Coconut source)
        _coconut_match_temp_19 = _coconut_match_fields(_coconut_case_match_to_1, Right, 'Right', 1)  # type: _coconut_matched_fields  #180 (line in Coconut source)
        if _coconut_match_temp_19 is not None:  #180 (line in Coconut source)
            _coconut_match_temp_20 = _coconut_match_temp_19[0]  #180 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_20, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_20, _coconut.list) or _coconut.isinstance(_coconut_match_temp_20, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_20, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_20) == 2):  #180 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_20[0]  #180 (line in Coconut source)
                _coconut_match_set_name_new_start = _coconut_match_temp_20[1]  #180 (line in Coconut source)
                _coconut_case_match_check_1 = True  #180 (line in Coconut source)
    if _coconut_case_match_check_1:  #180 (line in Coconut source)
        x = _coconut_match_set_name_x  #180 (line in Coconut source)
        new_start = _coconut_match_set_name_new_start  #180 (line in Coconut source)
    if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_20, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_20, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_20, _coconut.str_like_types)):  #180 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case Right((x, new_start))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #180 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #180 (line in Coconut source)
        return _coconut_tail_call_of(_succeed)(x, inp, inp.base + new_start, frames)  #181 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #182 (line in Coconut source)
        if TYPE_CHECKING:  #182 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #182 (line in Coconut source)
            _coconut_match_set_name_msg = _coconut.unmatched  #182 (line in Coconut source)
            msg = _coconut.unmatched  #182 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #182 (line in Coconut source)
            _coconut_match_temp_21 = _coconut_match_fields(_coconut_case_match_to_1, Left, 'Left', 1)  # type: _coconut_matched_fields  #182 (line in Coconut source)
            if _coconut_match_temp_21 is not None:  #182 (line in Coconut source)
                _coconut_match_set_name_msg = _coconut_match_temp_21[0]  #182 (line in Coconut source)
                _coconut_case_match_check_1 = True  #182 (line in Coconut source)
        if _coconut_case_match_check_1:  #182 (line in Coconut source)
            msg = _coconut_match_set_name_msg  #182 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #182 (line in Coconut source)
            return _coconut_tail_call_of(_give_up)([], msg, inp, pos, frames)  #183 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #184 (line in Coconut source)
        if TYPE_CHECKING:  #184 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #184 (line in Coconut source)
        _coconut_case_match_check_1 = True  #184 (line in Coconut source)
        if _coconut_case_match_check_1 and not (inp.done):  #184 (line in Coconut source)
            _coconut_case_match_check_1 = False  #184 (line in Coconut source)

        if _coconut_case_match_check_1 is True:  #184 (line in Coconut source)
            if TYPE_CHECKING:  #184 (line in Coconut source)
                assert inp.done  #184 (line in Coconut source)
            return _coconut_tail_call_of(_give_up)([], "not enough input", inp, pos, frames)  #185 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #186 (line in Coconut source)
        if TYPE_CHECKING:  #186 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #186 (line in Coconut source)
            _coconut_match_set_name_size = _coconut.unmatched  #186 (line in Coconut source)
            _coconut_match_set_name_later = _coconut.unmatched  #186 (line in Coconut source)
            size = _coconut.unmatched  #186 (line in Coconut source)
            later = _coconut.unmatched  #186 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, _Wait):  #186 (line in Coconut source)
            _coconut_match_temp_22 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is _Wait and _coconut.len(_coconut_case_match_to_1) == 2 else _coconut_match_data_fields(_coconut_case_match_to_1, _Wait, '_Wait', 2)  #186 (line in Coconut source)
            if _coconut_match_temp_22 is not None:  #186 (line in Coconut source)
                _coconut_match_set_name_size = _coconut_match_temp_22[0]  #186 (line in Coconut source)
                _coconut_match_set_name_later = _coconut_match_temp_22[1]  #186 (line in Coconut source)
                _coconut_case_match_check_1 = True  #186 (line in Coconut source)
        if _coconut_case_match_check_1:  #186 (line in Coconut source)
            size = _coconut_match_set_name_size  #186 (line in Coconut source)
            later = _coconut_match_set_name_later  #186 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #186 (line in Coconut source)
            waiting = _trimmed(inp, pos, frames)  #187 (line in Coconut source)
            return Partial(  #188 (line in Coconut source)
                _coconut_partial(_gather,  #189 (line in Coconut source)
                    later,  #190 (line in Coconut source)
                    waiting,  #191 (line in Coconut source)
                    pos,  #192 (line in Coconut source)
                    frames,  #193 (line in Coconut source)
                    size - len(waiting.buf) + pos - waiting.base, ()))  #194 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #198 (line in Coconut source)
        if TYPE_CHECKING:  #198 (line in Coconut source)
            more = _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #198 (line in Coconut source)
            assert not _coconut.isinstance(_coconut_case_match_to_1, (_coconut.unhandled_data_type(Left, 1)[0] or Left, _Wait))  #198 (line in Coconut source)
        more = _coconut_case_match_to_1  #198 (line in Coconut source)
        return Partial(_coconut_partial(_resume, more, _trimmed(inp, pos, frames), pos, frames))  #199 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_step)  #178 (line in Coconut source)


def _trimmed(inp: _Input, pos: int, frames: T.Any) -> _Input:  #202 (line in Coconut source)
    """Drops the input that's been read, unless something could go back to it."""  #203 (line in Coconut source)
    return inp if _goes_back(frames) else _Input(inp.buf[pos - inp.base:], pos, inp.done)  #204 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_trimmed)  #202 (line in Coconut source)


@_coconut_tco  #207 (line in Coconut source)
def _goes_back(frames: T.Any) -> bool:  #207 (line in Coconut source)
    while True:  #207 (line in Coconut source)
        _coconut_case_match_to_2 = frames  #208 (line in Coconut source)
        _coconut_case_match_check_2 = False  # type: _coconut.bool  #209 (line in Coconut source)
        if not TYPE_CHECKING:  #209 (line in Coconut source)
            _coconut_case_fact_0 = _coconut.len(_coconut_case_match_to_2) if (_coconut.isinstance(_coconut_case_match_to_2, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_2, "ndim", 1) != 0)) else -1  #209 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #209 (line in Coconut source)
            if TYPE_CHECKING:  #209 (line in Coconut source)
                _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #209 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_2,)))  #209 (line in Coconut source)
                _coconut_match_temp_23 = _coconut.unmatched  #209 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_2, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_2, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_2) == 2):  #209 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_case_match_to_2[0]  #209 (line in Coconut source)
                _coconut_case_match_check_2 = True  #209 (line in Coconut source)
            if _coconut_case_match_check_2:  #209 (line in Coconut source)
                _coconut_case_match_check_2 = False  #209 (line in Coconut source)
                if not _coconut_case_match_check_2:  #209 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_23, _Or):  #209 (line in Coconut source)
                        _coconut_match_temp_24 = _coconut_match_temp_23 if _coconut_type(_coconut_match_temp_23) is _Or and _coconut.len(_coconut_match_temp_23) == 2 else _coconut_match_data_fields(_coconut_match_temp_23, _Or, '_Or', 2)  #209 (line in Coconut source)
                        if _coconut_match_temp_24 is not None:  #209 (line in Coconut source)
                            _coconut_case_match_check_2 = True  #209 (line in Coconut source)

                if not _coconut_case_match_check_2:  #209 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_temp_23  #209 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_25, _Back):  #209 (line in Coconut source)
                        _coconut_match_temp_26 = _coconut_match_temp_25 if _coconut_type(_coconut_match_temp_25) is _Back and _coconut.len(_coconut_match_temp_25) == 1 else _coconut_match_data_fields(_coconut_match_temp_25, _Back, '_Back', 1)  #209 (line in Coconut source)
                        if _coconut_match_temp_26 is not None:  #209 (line in Coconut source)
                            _coconut_case_match_check_2 = True  #209 (line in Coconut source)

                if not _coconut_case_match_check_2:  #209 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_temp_23  #209 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_27, _Matched):  #209 (line in Coconut source)
                        _coconut_match_temp_28 = _coconut_match_temp_27 if _coconut_type(_coconut_match_temp_27) is _Matched and _coconut.len(_coconut_match_temp_27) == 1 else _coconut_match_data_fields(_coconut_match_temp_27, _Matched, '_Matched', 1)  #209 (line in Coconut source)
                        if _coconut_match_temp_28 is not None:  #209 (line in Coconut source)
                            _coconut_case_match_check_2 = True  #209 (line in Coconut source)

            if _coconut_case_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_2, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_2, _coconut.str_like_types)):  #209 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (_Or(_, _) | _Back(_) | _Matched(_), _)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #209 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #209 (line in Coconut source)
            return True  #210 (line in Coconut source)
        if _coconut_case_match_check_2 is False:  #211 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #211 (line in Coconut source)
                if TYPE_CHECKING:  #211 (line in Coconut source)
                    _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #211 (line in Coconut source)
                    _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_2,)))  #211 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut.unmatched  #211 (line in Coconut source)
                    rest = _coconut.unmatched  #211 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_case_match_to_2, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_2, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_2) == 2):  #211 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_case_match_to_2[1]  #211 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #211 (line in Coconut source)
                if _coconut_case_match_check_2:  #211 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #211 (line in Coconut source)
                if _coconut_case_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_2, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_2, _coconut.str_like_types)):  #211 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (_, rest)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #211 (line in Coconut source)
            if _coconut_case_match_check_2 is True:  #211 (line in Coconut source)
                try:  #212 (line in Coconut source)
                    _coconut_tre_check_0 = _goes_back is _coconut_recursive_func_1  #212 (line in Coconut source)
                except _coconut.NameError:  #212 (line in Coconut source)
                    _coconut_tre_check_0 = False  #212 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #212 (line in Coconut source)
                    (frames,) = (rest,)  #212 (line in Coconut source)
                    continue  #212 (line in Coconut source)
                else:  #212 (line in Coconut source)
                    return _coconut_tail_call_of(_goes_back)(rest)  #212 (line in Coconut source)

        if _coconut_case_match_check_2 is False:  #213 (line in Coconut source)
            return False  #214 (line in Coconut source)
        return None  #207 (line in Coconut source)

_coconut_recursive_func_1 = _goes_back  #207 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_goes_back)  #207 (line in Coconut source)


@_coconut_tco  #217 (line in Coconut source)
def _resume(  #217 (line in Coconut source)
    step: T.Any,  #218 (line in Coconut source)
    inp: _Input,  #219 (line in Coconut source)
    pos: int,  #220 (line in Coconut source)
    frames: T.Any,  #221 (line in Coconut source)
    chunk: _coconut.typing.Union[str, bytes]  #222 (line in Coconut source)
    ) -> IResult:  #223 (line in Coconut source)
    return _coconut_tail_call_of(_step)(step, _Input(inp.buf + chunk, inp.base, not chunk), pos, frames)  #224 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_resume)  #217 (line in Coconut source)


@_coconut_tco  #227 (line in Coconut source)
def _gather(  #227 (line in Coconut source)
    step: T.Any,  #228 (line in Coconut source)
    inp: _Input,  #229 (line in Coconut source)
    pos: int,  #230 (line in Coconut source)
    frames: T.Any,  #231 (line in Coconut source)
    missing: float,  #232 (line in Coconut source)
    pieces: T.Any,  #233 (line in Coconut source)
    chunk: T.Any  #234 (line in Coconut source)
    ) -> IResult:  #235 (line in Coconut source)
    """Collects pieces (a linked list, last one first) until none are missing."""  #236 (line in Coconut source)
    if chunk and len(chunk) < missing:  #237 (line in Coconut source)
        return Partial(  #238 (line in Coconut source)
            _coconut_partial(_gather, step, inp, pos, frames, missing - len(chunk), (chunk, pieces)))  #239 (line in Coconut source)
    arrived = [inp.buf, *reversed(list(unfold(lambda cell: cell or None, pieces))), chunk]  #241 (line in Coconut source)
    return _coconut_tail_call_of(_step)(step, _Input(chunk[:0].join(arrived), inp.base, not chunk), pos, frames)  #242 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_gather)  #227 (line in Coconut source)


@_coconut_tco  #245 (line in Coconut source)
def _succeed(x: T.Any, inp: _Input, pos: int, frames: T.Any) -> IResult:  #245 (line in Coconut source)
    while True:  #245 (line in Coconut source)
        _coconut_case_match_to_3 = frames  #246 (line in Coconut source)
        _coconut_case_match_check_3 = False  # type: _coconut.bool  #247 (line in Coconut source)
        if not TYPE_CHECKING:  #247 (line in Coconut source)
            _coconut_case_fact_1 = _coconut.len(_coconut_case_match_to_3) if (_coconut.isinstance(_coconut_case_match_to_3, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_3, "ndim", 1) != 0)) else -1  #247 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_1 == 2:  #247 (line in Coconut source)
            if TYPE_CHECKING:  #247 (line in Coconut source)
                _coconut_case_match_to_3_orig = _coconut_case_match_to_3  #247 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_3,)))  #247 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut.unmatched  #247 (line in Coconut source)
                _coconut_match_temp_29 = _coconut.unmatched  #247 (line in Coconut source)
                rest = _coconut.unmatched  #247 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_3, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_3, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_3) == 2):  #247 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_case_match_to_3[0]  #247 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_case_match_to_3[1]  #247 (line in Coconut source)
                _coconut_case_match_check_3 = True  #247 (line in Coconut source)
            if _coconut_case_match_check_3:  #247 (line in Coconut source)
                _coconut_case_match_check_3 = False  #247 (line in Coconut source)
                if not _coconut_case_match_check_3:  #247 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_29, _Or):  #247 (line in Coconut source)
                        _coconut_match_temp_30 = _coconut_match_temp_29 if _coconut_type(_coconut_match_temp_29) is _Or and _coconut.len(_coconut_match_temp_29) == 2 else _coconut_match_data_fields(_coconut_match_temp_29, _Or, '_Or', 2)  #247 (line in Coconut source)
                        if _coconut_match_temp_30 is not None:  #247 (line in Coconut source)
                            _coconut_case_match_check_3 = True  #247 (line in Coconut source)

                if not _coconut_case_match_check_3:  #247 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_temp_29  #247 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_31, _Name):  #247 (line in Coconut source)
                        _coconut_match_temp_32 = _coconut_match_temp_31 if _coconut_type(_coconut_match_temp_31) is _Name and _coconut.len(_coconut_match_temp_31) == 1 else _coconut_match_data_fields(_coconut_match_temp_31, _Name, '_Name', 1)  #247 (line in Coconut source)
                        if _coconut_match_temp_32 is not None:  #247 (line in Coconut source)
                            _coconut_case_match_check_3 = True  #247 (line in Coconut source)

            if _coconut_case_match_check_3:  #247 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #247 (line in Coconut source)
            if _coconut_case_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_3, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_3, _coconut.str_like_types)):  #247 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (_Or(_, _) | _Name(_), rest)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #247 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #247 (line in Coconut source)
            try:  #248 (line in Coconut source)
                _coconut_tre_check_0 = _succeed is _coconut_recursive_func_2  #248 (line in Coconut source)
            except _coconut.NameError:  #248 (line in Coconut source)
                _coconut_tre_check_0 = False  #248 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #248 (line in Coconut source)
                (x, inp, pos, frames,) = (x, inp, pos, rest,)  #248 (line in Coconut source)
                continue  #248 (line in Coconut source)
            else:  #248 (line in Coconut source)
                return _coconut_tail_call_of(_succeed)(x, inp, pos, rest)  #248 (line in Coconut source)

        if _coconut_case_match_check_3 is False:  #249 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1 == 2:  #249 (line in Coconut source)
                if TYPE_CHECKING:  #249 (line in Coconut source)
                    _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #249 (line in Coconut source)
                    _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_3,)))  #249 (line in Coconut source)
                    _coconut_match_set_name_start = _coconut.unmatched  #249 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut.unmatched  #249 (line in Coconut source)
                    start = _coconut.unmatched  #249 (line in Coconut source)
                    rest = _coconut.unmatched  #249 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_case_match_to_3, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_3, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_3) == 2):  #249 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_case_match_to_3[0]  #249 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_case_match_to_3[1]  #249 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_33, _Back):  #249 (line in Coconut source)
                        _coconut_match_temp_34 = _coconut_match_temp_33 if _coconut_type(_coconut_match_temp_33) is _Back and _coconut.len(_coconut_match_temp_33) == 1 else _coconut_match_data_fields(_coconut_match_temp_33, _Back, '_Back', 1)  #249 (line in Coconut source)
                        if _coconut_match_temp_34 is not None:  #249 (line in Coconut source)
                            _coconut_match_set_name_start = _coconut_match_temp_34[0]  #249 (line in Coconut source)
                            _coconut_case_match_check_3 = True  #249 (line in Coconut source)
                if _coconut_case_match_check_3:  #249 (line in Coconut source)
                    start = _coconut_match_set_name_start  #249 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #249 (line in Coconut source)
                if _coconut_case_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_3, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_3, _coconut.str_like_types)):  #249 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (_Back(start), rest)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #249 (line in Coconut source)
            if _coconut_case_match_check_3 is True:  #249 (line in Coconut source)
                try:  #250 (line in Coconut source)
                    _coconut_tre_check_0 = _succeed is _coconut_recursive_func_2  #250 (line in Coconut source)
                except _coconut.NameError:  #250 (line in Coconut source)
                    _coconut_tre_check_0 = False  #250 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #250 (line in Coconut source)
                    (x, inp, pos, frames,) = (x, inp, start, rest,)  #250 (line in Coconut source)
                    continue  #250 (line in Coconut source)
                else:  #250 (line in Coconut source)
                    return _coconut_tail_call_of(_succeed)(x, inp, start, rest)  #250 (line in Coconut source)

        if _coconut_case_match_check_3 is False:  #251 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1 == 2:  #251 (line in Coconut source)
                if TYPE_CHECKING:  #251 (line in Coconut source)
                    _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #251 (line in Coconut source)
                    _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_3,)))  #251 (line in Coconut source)
                    _coconut_match_set_name_start = _coconut.unmatched  #251 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut.unmatched  #251 (line in Coconut source)
                    start = _coconut.unmatched  #251 (line in Coconut source)
                    rest = _coconut.unmatched  #251 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_case_match_to_3, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_3, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_3) == 2):  #251 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_case_match_to_3[0]  #251 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_case_match_to_3[1]  #251 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_35, _Matched):  #251 (line in Coconut source)
                        _coconut_match_temp_36 = _coconut_match_temp_35 if _coconut_type(_coconut_match_temp_35) is _Matched and _coconut.len(_coconut_match_temp_35) == 1 else _coconut_match_data_fields(_coconut_match_temp_35, _Matched, '_Matched', 1)  #251 (line in Coconut source)
                        if _coconut_match_temp_36 is not None:  #251 (line in Coconut source)
                            _coconut_match_set_name_start = _coconut_match_temp_36[0]  #251 (line in Coconut source)
                            _coconut_case_match_check_3 = True  #251 (line in Coconut source)
                if _coconut_case_match_check_3:  #251 (line in Coconut source)
                    start = _coconut_match_set_name_start  #251 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #251 (line in Coconut source)
                if _coconut_case_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_3, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_3, _coconut.str_like_types)):  #251 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (_Matched(start), rest)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #251 (line in Coconut source)
            if _coconut_case_match_check_3 is True:  #251 (line in Coconut source)
                try:  #252 (line in Coconut source)
                    _coconut_tre_check_0 = _succeed is _coconut_recursive_func_2  #252 (line in Coconut source)
                except _coconut.NameError:  #252 (line in Coconut source)
                    _coconut_tre_check_0 = False  #252 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #252 (line in Coconut source)
                    (x, inp, pos, frames,) = (  #252 (line in Coconut source)
                        (inp.buf[start - inp.base:pos - inp.base], x), inp, pos, rest,)  #253 (line in Coconut source)
                    continue  #252 (line in Coconut source)
                else:  #252 (line in Coconut source)
                    return _coconut_tail_call_of(_succeed)(  #252 (line in Coconut source)
                        (inp.buf[start - inp.base:pos - inp.base], x), inp, pos, rest)  #253 (line in Coconut source)

        if _coconut_case_match_check_3 is False:  #255 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1 == 2:  #255 (line in Coconut source)
                if TYPE_CHECKING:  #255 (line in Coconut source)
                    _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #255 (line in Coconut source)
                    _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_3,)))  #255 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut.unmatched  #255 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut.unmatched  #255 (line in Coconut source)
                    func = _coconut.unmatched  #255 (line in Coconut source)
                    rest = _coconut.unmatched  #255 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_case_match_to_3, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_3, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_3) == 2):  #255 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_case_match_to_3[0]  #255 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_case_match_to_3[1]  #255 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #255 (line in Coconut source)
                if _coconut_case_match_check_3:  #255 (line in Coconut source)
                    func = _coconut_match_set_name_func  #255 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #255 (line in Coconut source)
                if _coconut_case_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_3, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_3, _coconut.str_like_types)):  #255 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (func, rest)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #255 (line in Coconut source)
            if _coconut_case_match_check_3 is True:  #255 (line in Coconut source)
                return _coconut_tail_call_of(_run)(asParser(func(x)), inp, pos, rest)  #256 (line in Coconut source)
        if _coconut_case_match_check_3 is False:  #257 (line in Coconut source)
            return Done(inp.buf[pos - inp.base:], x)  #258 (line in Coconut source)
        return None  #245 (line in Coconut source)

_coconut_recursive_func_2 = _succeed  #245 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_succeed)  #245 (line in Coconut source)


@_coconut_tco  #261 (line in Coconut source)
def _give_up(  #261 (line in Coconut source)
    contexts: T.List[str],  #262 (line in Coconut source)
    msg: str,  #263 (line in Coconut source)
    inp: _Input,  #264 (line in Coconut source)
    pos: int,  #265 (line in Coconut source)
    frames: T.Any  #266 (line in Coconut source)
    ) -> IResult:  #267 (line in Coconut source)
    while True:  #261 (line in Coconut source)
        _coconut_case_match_to_4 = frames  #268 (line in Coconut source)
        _coconut_case_match_check_4 = False  # type: _coconut.bool  #269 (line in Coconut source)
        if not TYPE_CHECKING:  #269 (line in Coconut source)
            _coconut_case_fact_2 = _coconut.len(_coconut_case_match_to_4) if (_coconut.isinstance(_coconut_case_match_to_4, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_4, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_4, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_4, "ndim", 1) != 0)) else -1  #269 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_2 == 2:  #269 (line in Coconut source)
            if TYPE_CHECKING:  #269 (line in Coconut source)
                _coconut_case_match_to_4_orig = _coconut_case_match_to_4  #269 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_4,)))  #269 (line in Coconut source)
                _coconut_match_set_name_second = _coconut.unmatched  #269 (line in Coconut source)
                _coconut_match_set_name_start = _coconut.unmatched  #269 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut.unmatched  #269 (line in Coconut source)
                second = _coconut.unmatched  #269 (line in Coconut source)
                start = _coconut.unmatched  #269 (line in Coconut source)
                rest = _coconut.unmatched  #269 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_4, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_4, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_4, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_4, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_4) == 2):  #269 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_case_match_to_4[0]  #269 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_case_match_to_4[1]  #269 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_37, _Or):  #269 (line in Coconut source)
                    _coconut_match_temp_38 = _coconut_match_temp_37 if _coconut_type(_coconut_match_temp_37) is _Or and _coconut.len(_coconut_match_temp_37) == 2 else _coconut_match_data_fields(_coconut_match_temp_37, _Or, '_Or', 2)  #269 (line in Coconut source)
                    if _coconut_match_temp_38 is not None:  #269 (line in Coconut source)
                        _coconut_match_set_name_second = _coconut_match_temp_38[0]  #269 (line in Coconut source)
                        _coconut_match_set_name_start = _coconut_match_temp_38[1]  #269 (line in Coconut source)
                        _coconut_case_match_check_4 = True  #269 (line in Coconut source)
            if _coconut_case_match_check_4:  #269 (line in Coconut source)
                second = _coconut_match_set_name_second  #269 (line in Coconut source)
                start = _coconut_match_set_name_start  #269 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #269 (line in Coconut source)
            if _coconut_case_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_4, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_4, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_4, _coconut.str_like_types)):  #269 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (_Or(second, start), rest)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #269 (line in Coconut source)
        if _coconut_case_match_check_4 is True:  #269 (line in Coconut source)
            return _coconut_tail_call_of(_run)(asParser(second), inp, start, rest)  #270 (line in Coconut source)
        if _coconut_case_match_check_4 is False:  #271 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_2 == 2:  #271 (line in Coconut source)
                if TYPE_CHECKING:  #271 (line in Coconut source)
                    _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #271 (line in Coconut source)
                    _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_4,)))  #271 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut.unmatched  #271 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut.unmatched  #271 (line in Coconut source)
                    name = _coconut.unmatched  #271 (line in Coconut source)
                    rest = _coconut.unmatched  #271 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_case_match_to_4, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_4, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_4, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_4, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_4) == 2):  #271 (line in Coconut source)
                    _coconut_match_temp_39 = _coconut_case_match_to_4[0]  #271 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_case_match_to_4[1]  #271 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_39, _Name):  #271 (line in Coconut source)
                        _coconut_match_temp_40 = _coconut_match_temp_39 if _coconut_type(_coconut_match_temp_39) is _Name and _coconut.len(_coconut_match_temp_39) == 1 else _coconut_match_data_fields(_coconut_match_temp_39, _Name, '_Name', 1)  #271 (line in Coconut source)
                        if _coconut_match_temp_40 is not None:  #271 (line in Coconut source)
                            _coconut_match_set_name_name = _coconut_match_temp_40[0]  #271 (line in Coconut source)
                            _coconut_case_match_check_4 = True  #271 (line in Coconut source)
                if _coconut_case_match_check_4:  #271 (line in Coconut source)
                    name = _coconut_match_set_name_name  #271 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #271 (line in Coconut source)
                if _coconut_case_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_4, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_4, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_4, _coconut.str_like_types)):  #271 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (_Name(name), rest)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #271 (line in Coconut source)
            if _coconut_case_match_check_4 is True:  #271 (line in Coconut source)
                try:  #272 (line in Coconut source)
                    _coconut_tre_check_0 = _give_up is _coconut_recursive_func_3  #272 (line in Coconut source)
                except _coconut.NameError:  #272 (line in Coconut source)
                    _coconut_tre_check_0 = False  #272 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #272 (line in Coconut source)
                    (contexts, msg, inp, pos, frames,) = ([name,] + contexts, msg, inp, pos, rest,)  #272 (line in Coconut source)
                    continue  #272 (line in Coconut source)
                else:  #272 (line in Coconut source)
                    return _coconut_tail_call_of(_give_up)([name,] + contexts, msg, inp, pos, rest)  #272 (line in Coconut source)

        if _coconut_case_match_check_4 is False:  #273 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_2 == 2:  #273 (line in Coconut source)
                if TYPE_CHECKING:  #273 (line in Coconut source)
                    _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #273 (line in Coconut source)
                    _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_4,)))  #273 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut.unmatched  #273 (line in Coconut source)
                    rest = _coconut.unmatched  #273 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_case_match_to_4, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_4, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_4, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_4, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_4) == 2):  #273 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_case_match_to_4[1]  #273 (line in Coconut source)
                    _coconut_case_match_check_4 = True  #273 (line in Coconut source)
                if _coconut_case_match_check_4:  #273 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #273 (line in Coconut source)
                if _coconut_case_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_4, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_4, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_4, _coconut.str_like_types)):  #273 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (_, rest)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #273 (line in Coconut source)
            if _coconut_case_match_check_4 is True:  #273 (line in Coconut source)
                try:  #274 (line in Coconut source)
                    _coconut_tre_check_0 = _give_up is _coconut_recursive_func_3  #274 (line in Coconut source)
                except _coconut.NameError:  #274 (line in Coconut source)
                    _coconut_tre_check_0 = False  #274 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #274 (line in Coconut source)
                    (contexts, msg, inp, pos, frames,) = (contexts, msg, inp, pos, rest,)  #274 (line in Coconut source)
                    continue  #274 (line in Coconut source)
                else:  #274 (line in Coconut source)
                    return _coconut_tail_call_of(_give_up)(contexts, msg, inp, pos, rest)  #274 (line in Coconut source)

        if _coconut_case_match_check_4 is False:  #275 (line in Coconut source)
            return Fail(inp.buf[pos - inp.base:], contexts, msg)  #276 (line in Coconut source)
        return None  #261 (line in Coconut source)

_coconut_recursive_func_3 = _give_up  #261 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_give_up)  #261 (line in Coconut source)


_nullParser: Parser[None] = Parser(_Return(None))  #279 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #279 (line in Coconut source)


# Running parsers:


@_coconut_tco  #285 (line in Coconut source)
def parse(p: Parser[T.Any], s: _coconut.typing.Union[str, bytes]) -> IResult:  #285 (line in Coconut source)
    """
    parse :: Parser a -> i -> Result a
    -- runs a parser on the first piece of its input; give the Partial that
    --  it returns the next one with feed, or an empty one at the end
    """  #290 (line in Coconut source)
    return _coconut_tail_call_of(_run)(asParser(p), _Input(s, 0, False), 0, ())  #291 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parse)  #285 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #294 (line in Coconut source)

@_coconut_tco  #299 (line in Coconut source)
def parseOnly(p: Parser[_coconut_typevar_A_1], s: _coconut.typing.Union[str, bytes]) -> Either[str, _coconut_typevar_A_1]:  #294 (line in Coconut source)
    """
    parseOnly :: Parser a -> i -> Either String a
    -- runs a parser on all of its input. It doesn't have to read all of it:
    --  end the parser with endOfInput to make sure that it does.
    """  #299 (line in Coconut source)
    return _coconut_tail_call_of(eitherResult)(_run(asParser(p), _Input(s, 0, True), 0, ()))  #300 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseOnly)  #294 (line in Coconut source)


if TYPE_CHECKING:  #303 (line in Coconut source)
    @_coconut_tco  #303 (line in Coconut source)
    def feed(result: IResult, s: _coconut.typing.Union[str, bytes]) -> IResult:  #303 (line in Coconut source)
        """
    feed :: Monoid i => IResult i r -> i -> IResult i r
    -- gives a result more input, which is empty at the end of the input
    """  #303 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #303 (line in Coconut source)
            if _coconut.isinstance(result, Partial) or _coconut.isinstance(result, Done) or _coconut.isinstance(result, Fail):  #303 (line in Coconut source)
                pass  #303 (line in Coconut source)
            else:  #303 (line in Coconut source)
                _coconut.match_must_be_total(result)  #303 (line in Coconut source)
        if _coconut.isinstance(result, Partial):  #309 (line in Coconut source)
            resume = result.resume  #309 (line in Coconut source)
            return resume(s)  #309 (line in Coconut source)
        if _coconut.isinstance(result, Done):  #310 (line in Coconut source)
            _coconut_case_rest_0 = result.rest  #310 (line in Coconut source)
            x = result.x  #310 (line in Coconut source)
            return Done(_coconut_case_rest_0 + s, x)  #310 (line in Coconut source)
        if _coconut.isinstance(result, Fail):  #311 (line in Coconut source)
            _coconut_case_rest_1 = result.rest  #311 (line in Coconut source)
            contexts = result.contexts  #311 (line in Coconut source)
            msg = result.msg  #311 (line in Coconut source)
            return Fail(_coconut_case_rest_1 + s, contexts, msg)  #311 (line in Coconut source)


        raise _coconut.NotImplementedError  #303 (line in Coconut source)
else:  #303 (line in Coconut source)
    @_coconut_tco  #303 (line in Coconut source)
    @_coconut_match_params('1 result, s', {"result": 'IResult', "s": '_coconut.typing.Union[str, bytes]', "return": 'IResult'})  #303 (line in Coconut source)
    def feed(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #303 (line in Coconut source)
        """
    feed :: Monoid i => IResult i r -> i -> IResult i r
    -- gives a result more input, which is empty at the end of the input
    """  #303 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #303 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #303 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #303 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #303 (line in Coconut source)
        if not _coconut_match_check_2:  #309 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #309 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("s" in _coconut_match_kwargs)):  #309 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_args[0]  #309 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("s")  #309 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_41, Partial):  #309 (line in Coconut source)
                    _coconut_match_temp_43 = _coconut_match_temp_41 if _coconut_type(_coconut_match_temp_41) is Partial and _coconut.len(_coconut_match_temp_41) == 1 else _coconut_match_data_fields(_coconut_match_temp_41, Partial, 'Partial', 1)  #309 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_42  #309 (line in Coconut source)
                    if _coconut_match_temp_43 is not None:  #309 (line in Coconut source)
                        _coconut_match_set_name_resume = _coconut_match_temp_43[0]  #309 (line in Coconut source)
                        if not _coconut_match_kwargs:  #309 (line in Coconut source)
                            _coconut_match_check_2 = True  #309 (line in Coconut source)
            if _coconut_match_check_2:  #309 (line in Coconut source)
                resume = _coconut_match_set_name_resume  #309 (line in Coconut source)
                s = _coconut_match_set_name_s  #309 (line in Coconut source)

                return _coconut_tail_call_of(resume)(s)  #309 (line in Coconut source)

        if not _coconut_match_check_2:  #310 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #310 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("s" in _coconut_match_kwargs)):  #310 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_match_args[0]  #310 (line in Coconut source)
                _coconut_match_temp_45 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("s")  #310 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_44, Done):  #310 (line in Coconut source)
                    _coconut_match_temp_46 = _coconut_match_temp_44 if _coconut_type(_coconut_match_temp_44) is Done and _coconut.len(_coconut_match_temp_44) == 2 else _coconut_match_data_fields(_coconut_match_temp_44, Done, 'Done', 2)  #310 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_45  #310 (line in Coconut source)
                    if _coconut_match_temp_46 is not None:  #310 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_46[0]  #310 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_46[1]  #310 (line in Coconut source)
                        if not _coconut_match_kwargs:  #310 (line in Coconut source)
                            _coconut_match_check_2 = True  #310 (line in Coconut source)
            if _coconut_match_check_2:  #310 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #310 (line in Coconut source)
                x = _coconut_match_set_name_x  #310 (line in Coconut source)
                s = _coconut_match_set_name_s  #310 (line in Coconut source)

                return Done(rest + s, x)  #310 (line in Coconut source)

        if not _coconut_match_check_2:  #311 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #311 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("s" in _coconut_match_kwargs)):  #311 (line in Coconut source)
                _coconut_match_temp_47 = _coconut_match_args[0]  #311 (line in Coconut source)
                _coconut_match_temp_48 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("s")  #311 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_47, Fail):  #311 (line in Coconut source)
                    _coconut_match_temp_49 = _coconut_match_temp_47 if _coconut_type(_coconut_match_temp_47) is Fail and _coconut.len(_coconut_match_temp_47) == 3 else _coconut_match_data_fields(_coconut_match_temp_47, Fail, 'Fail', 3)  #311 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_48  #311 (line in Coconut source)
                    if _coconut_match_temp_49 is not None:  #311 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_49[0]  #311 (line in Coconut source)
                        _coconut_match_set_name_contexts = _coconut_match_temp_49[1]  #311 (line in Coconut source)
                        _coconut_match_set_name_msg = _coconut_match_temp_49[2]  #311 (line in Coconut source)
                        if not _coconut_match_kwargs:  #311 (line in Coconut source)
                            _coconut_match_check_2 = True  #311 (line in Coconut source)
            if _coconut_match_check_2:  #311 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #311 (line in Coconut source)
                contexts = _coconut_match_set_name_contexts  #311 (line in Coconut source)
                msg = _coconut_match_set_name_msg  #311 (line in Coconut source)
                s = _coconut_match_set_name_s  #311 (line in Coconut source)

                return Fail(rest + s, contexts, msg)  #311 (line in Coconut source)



        if _coconut_match_check_2 is False:  #303 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def feed', _coconut_match_args, _coconut_match_kwargs)  #303 (line in Coconut source)




@_coconut_tco  #314 (line in Coconut source)
def parseWith(refill: T.Any, p: Parser[T.Any], s: _coconut.typing.Union[str, bytes]) -> T.Any:  #314 (line in Coconut source)
    """
    parseWith :: Monad m => m i -> Parser a -> i -> m (Result a)
    -- runs refill for another piece of input whenever it's needed, which
    --  should give an empty one at the end
    """  #319 (line in Coconut source)
    return _coconut_tail_call_of(_refilled)(refill, parse(p, s))  #320 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseWith)  #314 (line in Coconut source)


if TYPE_CHECKING:  #323 (line in Coconut source)
    @_coconut_tco  #323 (line in Coconut source)
    def _refilled(refill: T.Any, result: IResult) -> T.Any:  #323 (line in Coconut source)

        if _coconut.isinstance(result, Partial):  #325 (line in Coconut source)
            resume = result.resume  #325 (line in Coconut source)
            return (bind)(refill, (_coconut_base_compose(resume, (_coconut_partial(_refilled, refill), 0, False))))  #325 (line in Coconut source)
        return pure(result)  #326 (line in Coconut source)


else:  #323 (line in Coconut source)
    @_coconut_tco  #323 (line in Coconut source)
    @_coconut_match_params('0 refill, result', {"refill": 'T.Any', "result": 'IResult', "return": 'T.Any'})  #323 (line in Coconut source)
    def _refilled(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #323 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #323 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #323 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #323 (line in Coconut source)
        if not _coconut_match_check_3:  #325 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("refill" not in _coconut_match_kwargs):  #325 (line in Coconut source)
                _coconut_match_set_name_refill = _coconut_match_args[0]  #325 (line in Coconut source)
                _coconut_match_temp_50 = _coconut_match_args[1]  #325 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_50, Partial):  #325 (line in Coconut source)
                    _coconut_match_temp_51 = _coconut_match_temp_50 if _coconut_type(_coconut_match_temp_50) is Partial and _coconut.len(_coconut_match_temp_50) == 1 else _coconut_match_data_fields(_coconut_match_temp_50, Partial, 'Partial', 1)  #325 (line in Coconut source)
                    if _coconut_match_temp_51 is not None:  #325 (line in Coconut source)
                        _coconut_match_set_name_resume = _coconut_match_temp_51[0]  #325 (line in Coconut source)
                        if not _coconut_match_kwargs:  #325 (line in Coconut source)
                            _coconut_match_check_3 = True  #325 (line in Coconut source)
            if _coconut_match_check_3:  #325 (line in Coconut source)
                refill = _coconut_match_set_name_refill  #325 (line in Coconut source)
                resume = _coconut_match_set_name_resume  #325 (line in Coconut source)

                return _coconut_tail_call_of((bind))(refill, (_coconut_base_compose(resume, (_coconut_partial(_refilled, refill), 0, False))))  #325 (line in Coconut source)

        if not _coconut_match_check_3:  #326 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("result" in _coconut_match_kwargs)):  #326 (line in Coconut source)
                _coconut_match_temp_52 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("result")  #326 (line in Coconut source)
                _coconut_match_set_name_result = _coconut_match_temp_52  #326 (line in Coconut source)
                if not _coconut_match_kwargs:  #326 (line in Coconut source)
                    _coconut_match_check_3 = True  #326 (line in Coconut source)
            if _coconut_match_check_3:  #326 (line in Coconut source)
                result = _coconut_match_set_name_result  #326 (line in Coconut source)

                return _coconut_tail_call_of(pure)(result)  #326 (line in Coconut source)



        if _coconut_match_check_3 is False:  #323 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _refilled', _coconut_match_args, _coconut_match_kwargs)  #323 (line in Coconut source)




@_coconut_tco  #329 (line in Coconut source)
def parseTest(p: Parser[T.Any], s: _coconut.typing.Union[str, bytes]) -> IO[Unit]:  #329 (line in Coconut source)
    """
    parseTest :: Show a => Parser a -> i -> IO ()
    -- prints the result of a parser
    """  #333 (line in Coconut source)
    return _coconut_tail_call_of(print)(parse(p, s))  #334 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseTest)  #329 (line in Coconut source)


if TYPE_CHECKING:  #337 (line in Coconut source)
    @_coconut_tco  #337 (line in Coconut source)
    def maybeResult(result: IResult) -> Maybe[T.Any]:  #337 (line in Coconut source)
        """
    maybeResult :: Result r -> Maybe r
    -- (a Partial counts as a failure)
    """  #337 (line in Coconut source)

        if _coconut.isinstance(result, Done):  #343 (line in Coconut source)
            x = result.x  #343 (line in Coconut source)
            return Just(x)  #343 (line in Coconut source)
        return nothing  #344 (line in Coconut source)


else:  #337 (line in Coconut source)
    @_coconut_tco  #337 (line in Coconut source)
    @_coconut_match_params('1 result', {"result": 'IResult', "return": 'Maybe[T.Any]'})  #337 (line in Coconut source)
    def maybeResult(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #337 (line in Coconut source)
        """
    maybeResult :: Result r -> Maybe r
    -- (a Partial counts as a failure)
    """  #337 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #337 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #337 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #337 (line in Coconut source)
        if not _coconut_match_check_4:  #343 (line in Coconut source)
            if _coconut_match_args_len == 1:  #343 (line in Coconut source)
                _coconut_match_temp_53 = _coconut_match_args[0]  #343 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_53, Done):  #343 (line in Coconut source)
                    _coconut_match_temp_54 = _coconut_match_temp_53 if _coconut_type(_coconut_match_temp_53) is Done and _coconut.len(_coconut_match_temp_53) == 2 else _coconut_match_data_fields(_coconut_match_temp_53, Done, 'Done', 2)  #343 (line in Coconut source)
                    if _coconut_match_temp_54 is not None:  #343 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_54[1]  #343 (line in Coconut source)
                        if not _coconut_match_kwargs:  #343 (line in Coconut source)
                            _coconut_match_check_4 = True  #343 (line in Coconut source)
            if _coconut_match_check_4:  #343 (line in Coconut source)
                x = _coconut_match_set_name_x  #343 (line in Coconut source)

                return _coconut_tail_call_of(Just)(x)  #343 (line in Coconut source)

        if not _coconut_match_check_4:  #344 (line in Coconut source)
            if _coconut_match_args_len == 1:  #344 (line in Coconut source)
                if not _coconut_match_kwargs:  #344 (line in Coconut source)
                    _coconut_match_check_4 = True  #344 (line in Coconut source)
            if _coconut_match_check_4:  #344 (line in Coconut source)

                return nothing  #344 (line in Coconut source)



        if _coconut_match_check_4 is False:  #337 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def maybeResult', _coconut_match_args, _coconut_match_kwargs)  #337 (line in Coconut source)




if TYPE_CHECKING:  #347 (line in Coconut source)
    @_coconut_tco  #347 (line in Coconut source)
    def eitherResult(result: IResult) -> Either[str, T.Any]:  #347 (line in Coconut source)
        """
    eitherResult :: Result r -> Either String r
    -- (a Partial counts as a failure)
    """  #347 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #347 (line in Coconut source)
            if _coconut.isinstance(result, Done) or _coconut.isinstance(result, Fail) or _coconut.isinstance(result, Partial):  #347 (line in Coconut source)
                pass  #347 (line in Coconut source)
            else:  #347 (line in Coconut source)
                _coconut.match_must_be_total(result)  #347 (line in Coconut source)
        if _coconut.isinstance(result, Done):  #353 (line in Coconut source)
            x = result.x  #353 (line in Coconut source)
            return Right(x)  #353 (line in Coconut source)
        if _coconut.isinstance(result, Fail) and _coconut.isinstance(result.contexts, _coconut.abc.Sequence) and not _coconut.isinstance(result.contexts, (_coconut.str, _coconut.bytes)) and _coconut.len(result.contexts) == 0 and _coconut.bool():  #354 (line in Coconut source)
            _coconut_case_msg_0 = result.msg  #354 (line in Coconut source)
            return Left(_coconut_case_msg_0)  #354 (line in Coconut source)
        if _coconut.isinstance(result, Fail):  #355 (line in Coconut source)
            contexts = result.contexts  #355 (line in Coconut source)
            _coconut_case_msg_1 = result.msg  #355 (line in Coconut source)
            return Left(" > ".join(contexts) + ": " + _coconut_case_msg_1)  #355 (line in Coconut source)
        if _coconut.isinstance(result, Partial):  #356 (line in Coconut source)
            return Left("Result: incomplete input")  #356 (line in Coconut source)


        raise _coconut.NotImplementedError  #347 (line in Coconut source)
else:  #347 (line in Coconut source)
    @_coconut_tco  #347 (line in Coconut source)
    @_coconut_match_params('1 result', {"result": 'IResult', "return": 'Either[str, T.Any]'})  #347 (line in Coconut source)
    def eitherResult(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #347 (line in Coconut source)
        """
    eitherResult :: Result r -> Either String r
    -- (a Partial counts as a failure)
    """  #347 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #347 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #347 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #347 (line in Coconut source)
        if not _coconut_match_check_5:  #353 (line in Coconut source)
            if _coconut_match_args_len == 1:  #353 (line in Coconut source)
                _coconut_match_temp_55 = _coconut_match_args[0]  #353 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_55, Done):  #353 (line in Coconut source)
                    _coconut_match_temp_56 = _coconut_match_temp_55 if _coconut_type(_coconut_match_temp_55) is Done and _coconut.len(_coconut_match_temp_55) == 2 else _coconut_match_data_fields(_coconut_match_temp_55, Done, 'Done', 2)  #353 (line in Coconut source)
                    if _coconut_match_temp_56 is not None:  #353 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_56[1]  #353 (line in Coconut source)
                        if not _coconut_match_kwargs:  #353 (line in Coconut source)
                            _coconut_match_check_5 = True  #353 (line in Coconut source)
            if _coconut_match_check_5:  #353 (line in Coconut source)
                x = _coconut_match_set_name_x  #353 (line in Coconut source)

                return _coconut_tail_call_of(Right)(x)  #353 (line in Coconut source)

        if not _coconut_match_check_5:  #354 (line in Coconut source)
            if not TYPE_CHECKING:  #354 (line in Coconut source)
                _coconut_case_fact_3 = (_coconut.isinstance(_coconut_match_args[0], Fail)) if _coconut_match_args_len == 1 else False  #354 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_3:  #354 (line in Coconut source)
                if _coconut_match_args_len == 1:  #354 (line in Coconut source)
                    _coconut_match_temp_57 = _coconut_match_args[0]  #354 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_57, Fail)):  #354 (line in Coconut source)
                        _coconut_match_temp_58 = _coconut_match_temp_57 if _coconut_type(_coconut_match_temp_57) is Fail and _coconut.len(_coconut_match_temp_57) == 3 else _coconut_match_data_fields(_coconut_match_temp_57, Fail, 'Fail', 3)  #354 (line in Coconut source)
                        if _coconut_match_temp_58 is not None:  #354 (line in Coconut source)
                            _coconut_match_temp_59 = _coconut_match_temp_58[1]  #354 (line in Coconut source)
                            _coconut_match_set_name_msg = _coconut_match_temp_58[2]  #354 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_match_temp_59, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_59, _coconut.list) or _coconut.isinstance(_coconut_match_temp_59, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_59, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_59) == 0):  #354 (line in Coconut source)
                                if not _coconut_match_kwargs:  #354 (line in Coconut source)
                                    _coconut_match_check_5 = True  #354 (line in Coconut source)
                if _coconut_match_check_5:  #354 (line in Coconut source)
                    msg = _coconut_match_set_name_msg  #354 (line in Coconut source)
                    if _coconut_match_check_5 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_59, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_59, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_59, _coconut.str_like_types)):  #354 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(Fail(_, [], msg))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #354 (line in Coconut source)

                    return _coconut_tail_call_of(Left)(msg)  #354 (line in Coconut source)

        if not _coconut_match_check_5:  #355 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_3:  #355 (line in Coconut source)
                if _coconut_match_args_len == 1:  #355 (line in Coconut source)
                    _coconut_match_temp_60 = _coconut_match_args[0]  #355 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_60, Fail)):  #355 (line in Coconut source)
                        _coconut_match_temp_61 = _coconut_match_temp_60 if _coconut_type(_coconut_match_temp_60) is Fail and _coconut.len(_coconut_match_temp_60) == 3 else _coconut_match_data_fields(_coconut_match_temp_60, Fail, 'Fail', 3)  #355 (line in Coconut source)
                        if _coconut_match_temp_61 is not None:  #355 (line in Coconut source)
                            _coconut_match_set_name_contexts = _coconut_match_temp_61[1]  #355 (line in Coconut source)
                            _coconut_match_set_name_msg = _coconut_match_temp_61[2]  #355 (line in Coconut source)
                            if not _coconut_match_kwargs:  #355 (line in Coconut source)
                                _coconut_match_check_5 = True  #355 (line in Coconut source)
                if _coconut_match_check_5:  #355 (line in Coconut source)
                    contexts = _coconut_match_set_name_contexts  #355 (line in Coconut source)
                    msg = _coconut_match_set_name_msg  #355 (line in Coconut source)

                    return _coconut_tail_call_of(Left)(" > ".join(contexts) + ": " + msg)  #355 (line in Coconut source)

        if not _coconut_match_check_5:  #356 (line in Coconut source)
            if _coconut_match_args_len == 1:  #356 (line in Coconut source)
                _coconut_match_temp_62 = _coconut_match_args[0]  #356 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_62, Partial):  #356 (line in Coconut source)
                    _coconut_match_temp_63 = _coconut_match_temp_62 if _coconut_type(_coconut_match_temp_62) is Partial and _coconut.len(_coconut_match_temp_62) == 1 else _coconut_match_data_fields(_coconut_match_temp_62, Partial, 'Partial', 1)  #356 (line in Coconut source)
                    if _coconut_match_temp_63 is not None:  #356 (line in Coconut source)
                        if not _coconut_match_kwargs:  #356 (line in Coconut source)
                            _coconut_match_check_5 = True  #356 (line in Coconut source)
            if _coconut_match_check_5:  #356 (line in Coconut source)

                return _coconut_tail_call_of(Left)("Result: incomplete input")  #356 (line in Coconut source)



        if _coconut_match_check_5 is False:  #347 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def eitherResult', _coconut_match_args, _coconut_match_kwargs)  #347 (line in Coconut source)




if TYPE_CHECKING:  #359 (line in Coconut source)
    @_coconut_tco  #359 (line in Coconut source)
    def compareResults(result1: IResult, result2: IResult) -> Maybe[bool]:  #359 (line in Coconut source)
        """
    compareResults :: (Eq i, Eq r) => IResult i r -> IResult i r -> Maybe Bool
    -- whether two results are the same, or Nothing for two Partials
    """  #359 (line in Coconut source)

        if _coconut.isinstance(result1, Partial) and _coconut.isinstance(result2, Partial):  #365 (line in Coconut source)
            return nothing  #365 (line in Coconut source)
        return Just(result1 == result2)  #366 (line in Coconut source)


# Reading input. A step that needs more gives itself to go on with, or a
#  version of itself that remembers what it's looked at already.


else:  #359 (line in Coconut source)
    @_coconut_tco  #359 (line in Coconut source)
    @_coconut_match_params('0 result1, result2', {"result1": 'IResult', "result2": 'IResult', "return": 'Maybe[bool]'})  #359 (line in Coconut source)
    def compareResults(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #359 (line in Coconut source)
        """
    compareResults :: (Eq i, Eq r) => IResult i r -> IResult i r -> Maybe Bool
    -- whether two results are the same, or Nothing for two Partials
    """  #359 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #359 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #359 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #359 (line in Coconut source)
        if not _coconut_match_check_6:  #365 (line in Coconut source)
            if _coconut_match_args_len == 2:  #365 (line in Coconut source)
                _coconut_match_temp_64 = _coconut_match_args[0]  #365 (line in Coconut source)
                _coconut_match_temp_65 = _coconut_match_args[1]  #365 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_64, Partial)) and (_coconut.isinstance(_coconut_match_temp_65, Partial)):  #365 (line in Coconut source)
                    _coconut_match_temp_66 = _coconut_match_temp_64 if _coconut_type(_coconut_match_temp_64) is Partial and _coconut.len(_coconut_match_temp_64) == 1 else _coconut_match_data_fields(_coconut_match_temp_64, Partial, 'Partial', 1)  #365 (line in Coconut source)
                    _coconut_match_temp_67 = _coconut_match_temp_65 if _coconut_type(_coconut_match_temp_65) is Partial and _coconut.len(_coconut_match_temp_65) == 1 else _coconut_match_data_fields(_coconut_match_temp_65, Partial, 'Partial', 1)  #365 (line in Coconut source)
                    if (_coconut_match_temp_66 is not None) and (_coconut_match_temp_67 is not None):  #365 (line in Coconut source)
                        if not _coconut_match_kwargs:  #365 (line in Coconut source)
                            _coconut_match_check_6 = True  #365 (line in Coconut source)
            if _coconut_match_check_6:  #365 (line in Coconut source)

                return nothing  #365 (line in Coconut source)

        if not _coconut_match_check_6:  #366 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("result1" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("result2" in _coconut_match_kwargs)):  #366 (line in Coconut source)
                _coconut_match_temp_68 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("result1")  #366 (line in Coconut source)
                _coconut_match_temp_69 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("result2")  #366 (line in Coconut source)
                _coconut_match_set_name_result1 = _coconut_match_temp_68  #366 (line in Coconut source)
                _coconut_match_set_name_result2 = _coconut_match_temp_69  #366 (line in Coconut source)
                if not _coconut_match_kwargs:  #366 (line in Coconut source)
                    _coconut_match_check_6 = True  #366 (line in Coconut source)
            if _coconut_match_check_6:  #366 (line in Coconut source)
                result1 = _coconut_match_set_name_result1  #366 (line in Coconut source)
                result2 = _coconut_match_set_name_result2  #366 (line in Coconut source)

                return _coconut_tail_call_of(Just)(result1 == result2)  #366 (line in Coconut source)







        if _coconut_match_check_6 is False:  #359 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def compareResults', _coconut_match_args, _coconut_match_kwargs)  #359 (line in Coconut source)




_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #373 (line in Coconut source)

def _reader(step: T.Any) -> Parser[_coconut_typevar_A_2]:  #373 (line in Coconut source)
    return Parser(_Read(step))  #373 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_reader)  #373 (line in Coconut source)


@_coconut_tco  #376 (line in Coconut source)
def _take_if(  #376 (line in Coconut source)
    pred: _coconut.typing.Callable[[T.Any], bool],  #377 (line in Coconut source)
    msg: str,  #378 (line in Coconut source)
    convert: _coconut.typing.Callable[[T.Any], T.Any],  #379 (line in Coconut source)
    buf: T.Any,  #380 (line in Coconut source)
    start: int,  #381 (line in Coconut source)
    done: bool  #382 (line in Coconut source)
    ) -> T.Any:  #383 (line in Coconut source)
    if start >= len(buf):  #384 (line in Coconut source)
        return _coconut_partial(_take_if, pred, msg, convert)  #385 (line in Coconut source)
    x = convert(buf[start])  #386 (line in Coconut source)
    if pred(x):  #387 (line in Coconut source)
        return _coconut_tail_call_of(Right)((x, start + 1))  #387 (line in Coconut source)
    return _coconut_tail_call_of(Left)(msg)  #387 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_take_if)  #376 (line in Coconut source)


@_coconut_tco  #390 (line in Coconut source)
def _element(  #390 (line in Coconut source)
    pred: _coconut.typing.Callable[[T.Any], bool],  #391 (line in Coconut source)
    name: str,  #392 (line in Coconut source)
    convert: _coconut.typing.Callable[[T.Any], T.Any]=ident  #393 (line in Coconut source)
    ) -> Parser[T.Any]:  #394 (line in Coconut source)
    """The next character or byte, if pred holds for what convert makes of it."""  #395 (line in Coconut source)
    return _coconut_tail_call_of(_reader)(_coconut_partial(_take_if, pred, "Failed reading: " + name, convert))  #396 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_element)  #390 (line in Coconut source)


@_coconut_tco  #399 (line in Coconut source)
def satisfyElem(pred: _coconut.typing.Callable[[T.Any], bool]) -> Parser[T.Any]:  #399 (line in Coconut source)
    """
    satisfyElem :: Chunk t => (ChunkElem t -> Bool) -> Parser t (ChunkElem t)
    -- the next character of a str, or the next byte (as an int) of bytes
    """  #403 (line in Coconut source)
    return _coconut_tail_call_of(_reader)(_coconut_partial(_take_if, pred, "satisfyElem", ident))  #404 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(satisfyElem)  #399 (line in Coconut source)


@_coconut_tco  #407 (line in Coconut source)
def _peek(convert: _coconut.typing.Callable[[T.Any], T.Any], buf: T.Any, start: int, done: bool) -> T.Any:  #407 (line in Coconut source)
    if start < len(buf):  #408 (line in Coconut source)
        return _coconut_tail_call_of(Right)((Just(convert(buf[start])), start))  #408 (line in Coconut source)
    if done:  #409 (line in Coconut source)
        return _coconut_tail_call_of(Right)((nothing, start))  #409 (line in Coconut source)
    return _coconut_partial(_peek, convert)  #410 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_peek)  #407 (line in Coconut source)


@_coconut_tco  #414 (line in Coconut source)
def _peek_now(convert: _coconut.typing.Callable[[T.Any], T.Any], buf: T.Any, start: int, done: bool) -> T.Any:  #414 (line in Coconut source)
    if start < len(buf):  #415 (line in Coconut source)
        return _coconut_tail_call_of(Right)((convert(buf[start]), start))  #415 (line in Coconut source)
    return _coconut_partial(_peek_now, convert)  #415 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_peek_now)  #414 (line in Coconut source)


@_coconut_tco  #418 (line in Coconut source)
def _take_step(n: int, buf: T.Any, start: int, done: bool) -> T.Any:  #418 (line in Coconut source)
    if start + n <= len(buf):  #420 (line in Coconut source)
        return _coconut_tail_call_of(Right)((buf[start:start + n], start + n))  #419 (line in Coconut source)
    return _Wait(n, _coconut_partial(_take_step, n))  #421 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_take_step)  #418 (line in Coconut source)


@_coconut_tco  #425 (line in Coconut source)
def take(n: int) -> Parser[T.Any]:  #425 (line in Coconut source)
    """
    take :: Int -> Parser i
    -- exactly n characters or bytes
    """  #429 (line in Coconut source)
    return _coconut_tail_call_of(_reader)(_coconut_partial(_take_step, max(n, 0)))  #430 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(take)  #425 (line in Coconut source)


@_coconut_tco  #433 (line in Coconut source)
def _string_step(s: T.Any, buf: T.Any, start: int, done: bool) -> T.Any:  #433 (line in Coconut source)
    found = buf[start:start + len(s)]  #434 (line in Coconut source)
    if found == s:  #435 (line in Coconut source)
        return _coconut_tail_call_of(Right)((found, start + len(s)))  #436 (line in Coconut source)
    if len(found) < len(s) and s.startswith(found):  #439 (line in Coconut source)
        return _coconut_partial(_string_step, s)  #438 (line in Coconut source)
    return _coconut_tail_call_of(Left)("string")  #440 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_string_step)  #433 (line in Coconut source)


_coconut_typevar_S_0 = _coconut.typing.TypeVar("_coconut_typevar_S_0", 'str', 'bytes', infer_variance=True)  #444 (line in Coconut source)

@_coconut_tco  #448 (line in Coconut source)
def string(s: _coconut_typevar_S_0) -> Parser[_coconut_typevar_S_0]:  #444 (line in Coconut source)
    """
    string :: i -> Parser i
    -- s itself; if it isn't there, none of the input is read
    """  #448 (line in Coconut source)
    return _coconut_tail_call_of(_reader)(_coconut_partial(_string_step, s))  #449 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(string)  #444 (line in Coconut source)


@_coconut_tco  #452 (line in Coconut source)
def _span_end(pred: _coconut.typing.Callable[[T.Any], bool], buf: T.Any, i: int) -> int:  #452 (line in Coconut source)
    while True:  #452 (line in Coconut source)
        if i >= len(buf) or not pred(buf[i]):  #453 (line in Coconut source)
            return i  #454 (line in Coconut source)
        try:  #455 (line in Coconut source)
            _coconut_tre_check_0 = _span_end is _coconut_recursive_func_4  #455 (line in Coconut source)
        except _coconut.NameError:  #455 (line in Coconut source)
            _coconut_tre_check_0 = False  #455 (line in Coconut source)
        if not TYPE_CHECKING and _coconut_tre_check_0:  #455 (line in Coconut source)
            (pred, buf, i,) = (pred, buf, i + 1,)  #455 (line in Coconut source)
            continue  #455 (line in Coconut source)
        else:  #455 (line in Coconut source)
            return _coconut_tail_call_of(_span_end)(pred, buf, i + 1)  #455 (line in Coconut source)
        return None  #452 (line in Coconut source)


_coconut_recursive_func_4 = _span_end  #452 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_span_end)  #452 (line in Coconut source)


@_coconut_tco  #458 (line in Coconut source)
def _span(  #458 (line in Coconut source)
    pred: _coconut.typing.Callable[[T.Any], bool],  #459 (line in Coconut source)
    least: int,  #460 (line in Coconut source)
    msg: str,  #461 (line in Coconut source)
    seen: int,  #462 (line in Coconut source)
    buf: T.Any,  #463 (line in Coconut source)
    start: int,  #464 (line in Coconut source)
    done: bool  #465 (line in Coconut source)
    ) -> T.Any:  #466 (line in Coconut source)
    """The longest run for which pred holds, the first seen elements of which are known to be in it."""  #467 (line in Coconut source)
    end = _span_end(pred, buf, start + seen)  #468 (line in Coconut source)
    if end == len(buf) and not done:  #469 (line in Coconut source)
        return _coconut_partial(_span, pred, least, msg, end - start)  #470 (line in Coconut source)
    if end - start >= least:  #471 (line in Coconut source)
        return _coconut_tail_call_of(Right)((buf[start:end], end))  #472 (line in Coconut source)
    return _coconut_tail_call_of(Left)("not enough input" if end == len(buf) else msg)  #473 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_span)  #458 (line in Coconut source)


@_coconut_tco  #476 (line in Coconut source)
def _take_while(pred: _coconut.typing.Callable[[T.Any], bool]) -> Parser[T.Any]:  #476 (line in Coconut source)
    return _coconut_tail_call_of(_reader)(_coconut_partial(_span, pred, 0, "", 0))  #476 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_take_while)  #476 (line in Coconut source)


@_coconut_tco  #479 (line in Coconut source)
def _take_while1(pred: _coconut.typing.Callable[[T.Any], bool]) -> Parser[T.Any]:  #479 (line in Coconut source)
    return _coconut_tail_call_of(_reader)(_coconut_partial(  #479 (line in Coconut source)
        _span, pred, 1, "Failed reading: takeWhile1", 0))  #480 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_take_while1)  #479 (line in Coconut source)


@_coconut_tco  #484 (line in Coconut source)
def _including(  #484 (line in Coconut source)
    pred: _coconut.typing.Callable[[T.Any], bool],  #485 (line in Coconut source)
    seen: int,  #486 (line in Coconut source)
    buf: T.Any,  #487 (line in Coconut source)
    start: int,  #488 (line in Coconut source)
    done: bool  #489 (line in Coconut source)
    ) -> T.Any:  #490 (line in Coconut source)
    end = _span_end(pred, buf, start + seen)  #491 (line in Coconut source)
    if end < len(buf):  #492 (line in Coconut source)
        return _coconut_tail_call_of(Right)((buf[start:end + 1], end + 1))  #493 (line in Coconut source)
    if done:  #496 (line in Coconut source)
        return _coconut_tail_call_of(Left)("Failed reading: takeWhileIncluding reached end of input")  #495 (line in Coconut source)
    return _coconut_partial(_including, pred, end - start)  #497 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_including)  #484 (line in Coconut source)


@_coconut_tco  #501 (line in Coconut source)
def _scan(  #501 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any, T.Any], Maybe[T.Any]],  #502 (line in Coconut source)
    state: T.Any,  #503 (line in Coconut source)
    seen: int,  #504 (line in Coconut source)
    buf: T.Any,  #505 (line in Coconut source)
    start: int,  #506 (line in Coconut source)
    done: bool  #507 (line in Coconut source)
    ) -> T.Any:  #508 (line in Coconut source)
    while True:  #501 (line in Coconut source)
        if start + seen == len(buf):  #509 (line in Coconut source)
            if done:  #512 (line in Coconut source)
                return _coconut_tail_call_of(Right)(((buf[start:], state), len(buf)))  #511 (line in Coconut source)
            return _coconut_partial(_scan, func, state, seen)  #513 (line in Coconut source)
        _coconut_case_match_to_5 = func(state, buf[start + seen])  #515 (line in Coconut source)
        _coconut_case_match_check_5 = False  # type: _coconut.bool  #516 (line in Coconut source)
        if TYPE_CHECKING:  #516 (line in Coconut source)
            _coconut_match_set_name_new_state = _coconut.unmatched  #516 (line in Coconut source)
            new_state = _coconut.unmatched  #516 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_5, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #516 (line in Coconut source)
            _coconut_match_temp_70 = _coconut_match_fields(_coconut_case_match_to_5, Just, 'Just', 1)  # type: _coconut_matched_fields  #516 (line in Coconut source)
            if _coconut_match_temp_70 is not None:  #516 (line in Coconut source)
                _coconut_match_set_name_new_state = _coconut_match_temp_70[0]  #516 (line in Coconut source)
                _coconut_case_match_check_5 = True  #516 (line in Coconut source)
        if _coconut_case_match_check_5:  #516 (line in Coconut source)
            new_state = _coconut_match_set_name_new_state  #516 (line in Coconut source)
        if _coconut_case_match_check_5 is True:  #516 (line in Coconut source)
            try:  #517 (line in Coconut source)
                _coconut_tre_check_0 = _scan is _coconut_recursive_func_5  #517 (line in Coconut source)
            except _coconut.NameError:  #517 (line in Coconut source)
                _coconut_tre_check_0 = False  #517 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #517 (line in Coconut source)
                (func, state, seen, buf, start, done,) = (func, new_state, seen + 1, buf, start, done,)  #517 (line in Coconut source)
                continue  #517 (line in Coconut source)
            else:  #517 (line in Coconut source)
                return _coconut_tail_call_of(_scan)(func, new_state, seen + 1, buf, start, done)  #517 (line in Coconut source)

        if _coconut_case_match_check_5 is False:  #518 (line in Coconut source)
            return _coconut_tail_call_of(Right)(((buf[start:start + seen], state), start + seen))  #519 (line in Coconut source)
        return None  #501 (line in Coconut source)

_coconut_recursive_func_5 = _scan  #501 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_scan)  #501 (line in Coconut source)


@_coconut_tco  #522 (line in Coconut source)
def _scanner(  #522 (line in Coconut source)
    state: T.Any,  #523 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any, T.Any], Maybe[T.Any]]  #524 (line in Coconut source)
    ) -> Parser[(_coconut.typing.Tuple[T.Any, T.Any])]:  #525 (line in Coconut source)
    return _coconut_tail_call_of(_reader)(_coconut_partial(_scan, func, state, 0))  #526 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_scanner)  #522 (line in Coconut source)


@_coconut_tco  #529 (line in Coconut source)
def _rest(buf: T.Any, start: int, done: bool) -> T.Any:  #529 (line in Coconut source)
    if done:  #530 (line in Coconut source)
        return _coconut_tail_call_of(Right)((buf[start:], len(buf)))  #530 (line in Coconut source)
    return _Wait(float("inf"), _rest)  #530 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_rest)  #529 (line in Coconut source)


@_coconut_tco  #534 (line in Coconut source)
def _chunk(buf: T.Any, start: int, done: bool) -> T.Any:  #534 (line in Coconut source)
    if start < len(buf):  #536 (line in Coconut source)
        return _coconut_tail_call_of(Right)((Just(buf[start:]), start))  #535 (line in Coconut source)
    if done:  #538 (line in Coconut source)
        return _coconut_tail_call_of(Right)((nothing, start))  #537 (line in Coconut source)
    return _chunk  #539 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_chunk)  #534 (line in Coconut source)


@_coconut_tco  #543 (line in Coconut source)
def _end(buf: T.Any, start: int, done: bool) -> T.Any:  #543 (line in Coconut source)
    if start < len(buf):  #544 (line in Coconut source)
        return _coconut_tail_call_of(Left)("endOfInput")  #544 (line in Coconut source)
    if done:  #544 (line in Coconut source)
        return _coconut_tail_call_of(Right)(((), start))  #544 (line in Coconut source)
    return _end  #544 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_end)  #543 (line in Coconut source)


@_coconut_tco  #547 (line in Coconut source)
def _at_end(buf: T.Any, start: int, done: bool) -> T.Any:  #547 (line in Coconut source)
    if start < len(buf) or done:  #548 (line in Coconut source)
        return _coconut_tail_call_of(Right)((start == len(buf), start))  #548 (line in Coconut source)
    return _at_end  #548 (line in Coconut source)


#: endOfInput :: Chunk t => Parser t ()
#: -- succeeds only if there's no more input
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_at_end)  #547 (line in Coconut source)


endOfInput: Parser[Unit] = _reader(_end)  #553 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #553 (line in Coconut source)

#: atEnd :: Chunk t => Parser t Bool
#: -- whether there's no more input
atEnd: Parser[bool] = _reader(_at_end)  #557 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #557 (line in Coconut source)


# Combinators:


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #563 (line in Coconut source)

def match_(p: Parser[_coconut_typevar_A_3]) -> Parser[(_coconut.typing.Tuple[T.Any, _coconut_typevar_A_3])]:  #563 (line in Coconut source)
    """
    match :: Parser a -> Parser (i, a)
    -- p's result, after the input that it read
    """  #567 (line in Coconut source)
    return Parser(_Match(p))  #568 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(match_)  #563 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #571 (line in Coconut source)

def lookAhead(p: Parser[_coconut_typevar_A_4]) -> Parser[_coconut_typevar_A_4]:  #571 (line in Coconut source)
    """
    lookAhead :: Parser i a -> Parser i a
    -- runs p without reading any input
    """  #575 (line in Coconut source)
    return Parser(_LookAhead(p))  #576 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookAhead)  #571 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #579 (line in Coconut source)

def lazy(thunk: _coconut.typing.Callable[[], Parser[_coconut_typevar_A_5]]) -> Parser[_coconut_typevar_A_5]:  #579 (line in Coconut source)
    """
    lazy :: (() -> Parser i a) -> Parser i a
    -- the parser that thunk() returns, built only when it runs, for grammars
    --  that refer to themselves:
    --
    --      value = lazy(() => number <|> between_brackets(value))
    """  #586 (line in Coconut source)
    return Parser(Bind(_nullParser, lambda _: thunk()))  #587 (line in Coconut source)




if not TYPE_CHECKING: _coconut_lazy_annotate_def(lazy)  #579 (line in Coconut source)


def _coconut_op_U3c_U3f_U3e(p: Parser[T.Any], name: str) -> Parser[T.Any]:  #593 (line in Coconut source)
    """
    (<?>) :: Parser i a -> String -> Parser i a
    -- says what p parses, for error messages
    """  #597 (line in Coconut source)
    return Parser(_Named(name, p))  #598 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U3f_U3e)  #593 (line in Coconut source)


def _class_members(spec: str) -> T.FrozenSet[str]:  #601 (line in Coconut source)
    return frozenset(_expanded(spec, ()))  #601 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_class_members)  #601 (line in Coconut source)


@_coconut_tco  #604 (line in Coconut source)
def _expanded(spec: str, chars: T.Tuple[str, ...]) -> T.Tuple[str, ...]:  #604 (line in Coconut source)
    while True:  #604 (line in Coconut source)
        if len(spec) >= 3 and spec[1] == "-":  #605 (line in Coconut source)
            try:  #606 (line in Coconut source)
                _coconut_tre_check_0 = _expanded is _coconut_recursive_func_6  #606 (line in Coconut source)
            except _coconut.NameError:  #606 (line in Coconut source)
                _coconut_tre_check_0 = False  #606 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #606 (line in Coconut source)
                (spec, chars,) = (  #606 (line in Coconut source)
                    spec[3:], (*chars, *map(chr, range(ord(spec[0]), ord(spec[2]) + 1))),)  #607 (line in Coconut source)
                continue  #606 (line in Coconut source)
            else:  #606 (line in Coconut source)
                return _coconut_tail_call_of(_expanded)(  #606 (line in Coconut source)
                    spec[3:], (*chars, *map(chr, range(ord(spec[0]), ord(spec[2]) + 1))))  #607 (line in Coconut source)

        if spec:  #609 (line in Coconut source)
            try:  #609 (line in Coconut source)
                _coconut_tre_check_0 = _expanded is _coconut_recursive_func_6  #609 (line in Coconut source)
            except _coconut.NameError:  #609 (line in Coconut source)
                _coconut_tre_check_0 = False  #609 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #609 (line in Coconut source)
                (spec, chars,) = (spec[1:], (*chars, spec[0]),)  #609 (line in Coconut source)
                continue  #609 (line in Coconut source)
            else:  #609 (line in Coconut source)
                return _coconut_tail_call_of(_expanded)(spec[1:], (*chars, spec[0]))  #609 (line in Coconut source)
        return chars  #609 (line in Coconut source)
        return None  #604 (line in Coconut source)






_coconut_recursive_func_6 = _expanded  #604 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_expanded)  #604 (line in Coconut source)


# Numbers. The pattern for a number that might go on in the next piece of
#  input is the same as the one for a number, but any part of it can be missing.
@_coconut_tco  #616 (line in Coconut source)
def _number_step(  #616 (line in Coconut source)
    syntax: T.Any,  #617 (line in Coconut source)
    unfinished: T.Any,  #618 (line in Coconut source)
    buf: T.Any,  #619 (line in Coconut source)
    start: int,  #620 (line in Coconut source)
    done: bool  #621 (line in Coconut source)
    ) -> T.Any:  #622 (line in Coconut source)
    if not done and unfinished.match(buf, start):  #623 (line in Coconut source)
        return _coconut_partial(_number_step, syntax, unfinished)  #624 (line in Coconut source)
    m = syntax.match(buf, start)  #625 (line in Coconut source)
    if m is None:  #626 (line in Coconut source)
        return _coconut_tail_call_of(Left)(  #627 (line in Coconut source)
            "not enough input" if start == len(buf) else "Failed reading: takeWhile1")  #628 (line in Coconut source)
    return _coconut_tail_call_of(Right)((m.groups(""), m.end()))  #630 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_number_step)  #616 (line in Coconut source)


_syntax = r"([0-9]+)(?:\.([0-9]*))?(?:[eE]([+-]?[0-9]+))?"  #633 (line in Coconut source)
_unfinished = r"[0-9]*(?:\.[0-9]*)?(?:[eE][+-]?[0-9]*)?\Z"  #634 (line in Coconut source)

_unsigned_str = _reader(_coconut_partial(_number_step, _re.compile(_syntax), _re.compile(_unfinished)))  #636 (line in Coconut source)
_unsigned_bytes = _reader(_coconut_partial(_number_step, _re.compile(_syntax.encode()), _re.compile(_unfinished.encode()))).__fmap__(  #637 (line in Coconut source)
    lambda parts: [part.decode() if (_coconut.isinstance)(part, bytes) else part for part in parts])  #638 (line in Coconut source)


@_coconut_tco  #642 (line in Coconut source)
def _number_parser(  #642 (line in Coconut source)
    unsigned: Parser[T.Any],  #643 (line in Coconut source)
    convert: _coconut.typing.Callable[[T.Any], T.Any]  #644 (line in Coconut source)
    ) -> Parser[Scientific]:  #645 (line in Coconut source)
    """scientific, given a parser of a number's parts, and how to make a str of an element of the input."""  #646 (line in Coconut source)
    _coconut_where_sign_0 = _element((_coconut_complex_partial(_coconut_in, {1: ("+", "-")}, 2, ())), "satisfy", convert).__alt__(  #648 (line in Coconut source)
        Parser.__pure__(""))  #649 (line in Coconut source)


    return _coconut_tail_call_of(_coconut_where_sign_0.__bind__)(lambda s: unsigned.__fmap__(lambda parts: _number(s, *parts)))  #647 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_number_parser)  #642 (line in Coconut source)


def _int_or_float(x: Scientific) -> _coconut.typing.Union[int, float]:  #653 (line in Coconut source)
    return int(x) if x.base10Exponent >= 0 else float(x)  #654 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_int_or_float)  #653 (line in Coconut source)


@_coconut_tco  #657 (line in Coconut source)
def _signed(  #657 (line in Coconut source)
    minus: Parser[T.Any],  #658 (line in Coconut source)
    plus: Parser[T.Any],  #659 (line in Coconut source)
    p: Parser[T.Any]  #660 (line in Coconut source)
    ) -> Parser[T.Any]:  #661 (line in Coconut source)
    return _coconut_tail_call_of(minus.__bind__(lambda _: asParser(p).__fmap__((_coconut_minus)))  #662 (line in Coconut source)
        .__alt__(plus.__bind__(lambda _: p))  #664 (line in Coconut source)
        .__alt__)(p)  #665 (line in Coconut source)


# Input that's an iterable of pieces:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_signed)  #657 (line in Coconut source)


if TYPE_CHECKING:  #672 (line in Coconut source)
    Pieces = _coconut.TypeAliasType("Pieces", '_coconut.typing.Union[str, bytes, _coconut.typing.Iterable[(_coconut.typing.Union[str, bytes])]]')  # type: _coconut.typing.TypeAlias  #672 (line in Coconut source)
else:  #672 (line in Coconut source)
    Pieces = _coconut_type_alias('Pieces', '_coconut.typing.Union[str, bytes, _coconut.typing.Iterable[(_coconut.typing.Union[str, bytes])]]', _coconut.globals())  #672 (line in Coconut source)



@_coconut_tco  #675 (line in Coconut source)
def _parse_pieces(nil: _coconut.typing.Union[str, bytes], p: Parser[T.Any], s: Pieces) -> IResult:  #675 (line in Coconut source)
    """Runs p on as many pieces as it needs; in the result, the rest of the input is the same kind of thing as s."""  #676 (line in Coconut source)
    if (_coconut.isinstance)(s, (str, bytes)):  #677 (line in Coconut source)
        return _coconut_tail_call_of(_fed)(parse(p, s), iter(()), nil)  #678 (line in Coconut source)
    # (an empty piece would mean that the input has ended)
    pieces = (piece for piece in s if piece)  #680 (line in Coconut source)
    result = _fed(parse(p, next(pieces, nil)), pieces, nil)  #681 (line in Coconut source)
    return _coconut_tail_call_of(_with_rest)(lambda rest: _coconut_chain(_coconut_lazy_list(_coconut_func() for _coconut_func in (lambda: (rest,), _coconut_eager_thunk(lambda: pieces)))) if rest else pieces, result)  #682 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_pieces)  #675 (line in Coconut source)


@_coconut_tco  #685 (line in Coconut source)
def _fed(result: IResult, pieces: T.Iterator[T.Any], nil: _coconut.typing.Union[str, bytes]) -> IResult:  #685 (line in Coconut source)
    while True:  #685 (line in Coconut source)
        if (_coconut.isinstance)(result, Partial):  #686 (line in Coconut source)
            try:  #687 (line in Coconut source)
                _coconut_tre_check_0 = _fed is _coconut_recursive_func_7  #687 (line in Coconut source)
            except _coconut.NameError:  #687 (line in Coconut source)
                _coconut_tre_check_0 = False  #687 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #687 (line in Coconut source)
                (result, pieces, nil,) = (result.resume(next(pieces, nil)), pieces, nil,)  #687 (line in Coconut source)
                continue  #687 (line in Coconut source)
            else:  #687 (line in Coconut source)
                return _coconut_tail_call_of(_fed)(result.resume(next(pieces, nil)), pieces, nil)  #687 (line in Coconut source)

        return result  #688 (line in Coconut source)
        return None  #685 (line in Coconut source)


_coconut_recursive_func_7 = _fed  #685 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fed)  #685 (line in Coconut source)


if TYPE_CHECKING:  #691 (line in Coconut source)
    def _with_rest(func: _coconut.typing.Callable[[T.Any], T.Any], result: IResult) -> IResult:  #691 (line in Coconut source)

        if _coconut.isinstance(result, Done):  #693 (line in Coconut source)
            _coconut_case_rest_2 = result.rest  #693 (line in Coconut source)
            x = result.x  #693 (line in Coconut source)
            return Done(func(_coconut_case_rest_2), x)  #693 (line in Coconut source)
        if _coconut.isinstance(result, Fail):  #694 (line in Coconut source)
            _coconut_case_rest_3 = result.rest  #694 (line in Coconut source)
            contexts = result.contexts  #694 (line in Coconut source)
            msg = result.msg  #694 (line in Coconut source)
            return Fail(func(_coconut_case_rest_3), contexts, msg)  #694 (line in Coconut source)
        return result  #695 (line in Coconut source)


else:  #691 (line in Coconut source)
    @_coconut_match_params('0 func, result', {"func": '_coconut.typing.Callable[[T.Any], T.Any]', "result": 'IResult', "return": 'IResult'})  #691 (line in Coconut source)
    def _with_rest(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #691 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #691 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #691 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #691 (line in Coconut source)
        if not _coconut_match_check_7:  #693 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #693 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #693 (line in Coconut source)
                _coconut_match_temp_71 = _coconut_match_args[1]  #693 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_71, Done):  #693 (line in Coconut source)
                    _coconut_match_temp_72 = _coconut_match_temp_71 if _coconut_type(_coconut_match_temp_71) is Done and _coconut.len(_coconut_match_temp_71) == 2 else _coconut_match_data_fields(_coconut_match_temp_71, Done, 'Done', 2)  #693 (line in Coconut source)
                    if _coconut_match_temp_72 is not None:  #693 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_72[0]  #693 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_72[1]  #693 (line in Coconut source)
                        if not _coconut_match_kwargs:  #693 (line in Coconut source)
                            _coconut_match_check_7 = True  #693 (line in Coconut source)
            if _coconut_match_check_7:  #693 (line in Coconut source)
                func = _coconut_match_set_name_func  #693 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #693 (line in Coconut source)
                x = _coconut_match_set_name_x  #693 (line in Coconut source)

                return Done(func(rest), x)  #693 (line in Coconut source)

        if not _coconut_match_check_7:  #694 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #694 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #694 (line in Coconut source)
                _coconut_match_temp_73 = _coconut_match_args[1]  #694 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_73, Fail):  #694 (line in Coconut source)
                    _coconut_match_temp_74 = _coconut_match_temp_73 if _coconut_type(_coconut_match_temp_73) is Fail and _coconut.len(_coconut_match_temp_73) == 3 else _coconut_match_data_fields(_coconut_match_temp_73, Fail, 'Fail', 3)  #694 (line in Coconut source)
                    if _coconut_match_temp_74 is not None:  #694 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_74[0]  #694 (line in Coconut source)
                        _coconut_match_set_name_contexts = _coconut_match_temp_74[1]  #694 (line in Coconut source)
                        _coconut_match_set_name_msg = _coconut_match_temp_74[2]  #694 (line in Coconut source)
                        if not _coconut_match_kwargs:  #694 (line in Coconut source)
                            _coconut_match_check_7 = True  #694 (line in Coconut source)
            if _coconut_match_check_7:  #694 (line in Coconut source)
                func = _coconut_match_set_name_func  #694 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #694 (line in Coconut source)
                contexts = _coconut_match_set_name_contexts  #694 (line in Coconut source)
                msg = _coconut_match_set_name_msg  #694 (line in Coconut source)

                return Fail(func(rest), contexts, msg)  #694 (line in Coconut source)

        if not _coconut_match_check_7:  #695 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("result" in _coconut_match_kwargs)):  #695 (line in Coconut source)
                _coconut_match_temp_75 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("result")  #695 (line in Coconut source)
                _coconut_match_set_name_result = _coconut_match_temp_75  #695 (line in Coconut source)
                if not _coconut_match_kwargs:  #695 (line in Coconut source)
                    _coconut_match_check_7 = True  #695 (line in Coconut source)
            if _coconut_match_check_7:  #695 (line in Coconut source)
                result = _coconut_match_set_name_result  #695 (line in Coconut source)

                return result  #695 (line in Coconut source)



        if _coconut_match_check_7 is False:  #691 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _with_rest', _coconut_match_args, _coconut_match_kwargs)  #691 (line in Coconut source)




__all__ = [  #698 (line in Coconut source)
    "Parser",  #699 (line in Coconut source)
    "asParser",  #700 (line in Coconut source)
    "IResult",  #701 (line in Coconut source)
    "parse",  #702 (line in Coconut source)
    "parseOnly",  #703 (line in Coconut source)
    "feed",  #704 (line in Coconut source)
    "parseWith",  #705 (line in Coconut source)
    "parseTest",  #706 (line in Coconut source)
    "maybeResult",  #707 (line in Coconut source)
    "eitherResult",  #708 (line in Coconut source)
    "compareResults",  #709 (line in Coconut source)
    "satisfyElem",  #710 (line in Coconut source)
    "take",  #711 (line in Coconut source)
    "string",  #712 (line in Coconut source)
    "endOfInput",  #713 (line in Coconut source)
    "atEnd",  #714 (line in Coconut source)
    "match_",  #715 (line in Coconut source)
    "lookAhead",  #716 (line in Coconut source)
    "lazy", "_coconut_op_U3c_U3f_U3e"]  #717 (line in Coconut source)
