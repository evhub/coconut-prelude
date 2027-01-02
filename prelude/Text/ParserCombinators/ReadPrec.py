#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x9450536c

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Text/ParserCombinators/ReadPrec.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Text.ParserCombinators.ReadPrec: ReadP parsers that know the operator
precedence of the context they're parsing in, which is how Read
instances decide where parentheses are needed.

A ReadPrec is a function from the current precedence (0 to 11) to a
ReadP. prec(n, p) only parses p in a context of precedence n or less,
step(p) parses p one level tighter (as the argument of a constructor or
an operator), and reset(p) goes back to precedence 0 (inside
parentheses or brackets). ReadPrec is a Functor, Applicative, Monad,
MonadFail, and Alternative, so it works with do notation and the generic
combinators:

    from prelude.Text.Read import *
    from prelude import operator *>, operator <$>
    data V(x)
    readV = parens(prec(10, expectP(Ident("V")) *> (V <$> step(readPrec))))
    readPrec_to_S(readV, 0)("(V 3)")  # [(V(3), "")]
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



if TYPE_CHECKING:  #21 (line in Coconut source)
    import typing as T  #21 (line in Coconut source)
else:  #21 (line in Coconut source)
    try:  #21 (line in Coconut source)
        T = _coconut.typing  #21 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #21 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #21 (line in Coconut source)

from prelude.base.classes import Monadic  #23 (line in Coconut source)
from prelude.base.classes import asTypeOf  #23 (line in Coconut source)
from prelude.base.classes import Polymorphic  #23 (line in Coconut source)
import prelude.Text.ParserCombinators.ReadP as _P  #24 (line in Coconut source)
from prelude.base.read import ReadS  #25 (line in Coconut source)
from prelude.Text.ParserCombinators.ReadP import ReadP  #26 (line in Coconut source)
from prelude.Text.ParserCombinators.ReadP import readP_to_S  #26 (line in Coconut source)
from prelude.Text.ParserCombinators.ReadP import readS_to_P  #26 (line in Coconut source)


#: type Prec = Int
if TYPE_CHECKING:  #30 (line in Coconut source)
    Prec = _coconut.TypeAliasType("Prec", 'int')  # type: _coconut.typing.TypeAlias  #30 (line in Coconut source)
else:  #30 (line in Coconut source)
    Prec = _coconut_type_alias('Prec', 'int', _coconut.globals())  #30 (line in Coconut source)


#: minPrec :: Prec
minPrec: Prec = 0  #33 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #33 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #36 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #43 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #45 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #51 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #60 (line in Coconut source)
if TYPE_CHECKING:  #36 (line in Coconut source)
    class _coconut_data_fields_ReadPrec(_coconut.typing.Tuple['_coconut.typing.Callable[[Prec], ReadP[_coconut_typevar_A_0]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #36 (line in Coconut source)
        __match_args__ = ('run',)  #36 (line in Coconut source)
        def __new__(cls, run: '_coconut.typing.Callable[[Prec], ReadP[_coconut_typevar_A_0]]'):  #36 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #36 (line in Coconut source)
        @_coconut.property  #36 (line in Coconut source)
        def run(self) -> '_coconut.typing.Callable[[Prec], ReadP[_coconut_typevar_A_0]]':  #36 (line in Coconut source)
            raise _coconut.NotImplementedError()  #36 (line in Coconut source)
else:  #36 (line in Coconut source)
    class _coconut_data_fields_ReadPrec(_coconut.NamedTuple("ReadPrec", [("run", '_coconut.typing.Callable[[Prec], ReadP[_coconut_typevar_A_0]]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #36 (line in Coconut source)
        __slots__ = ()  #36 (line in Coconut source)
class ReadPrec(_coconut_data_fields_ReadPrec[_coconut_typevar_A_0], Monadic[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #36 (line in Coconut source)
    """
    newtype ReadPrec a = P (Prec -> ReadP a)
    -- ReadPrec(run) wraps a function from the precedence of the context to
    --  the ReadP to parse with there
    """  #41 (line in Coconut source)
    __slots__ = ()  #36 (line in Coconut source)
    _coconut_is_data = True  #36 (line in Coconut source)
    __match_args__ = ('run',)  #36 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #36 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #36 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #36 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #36 (line in Coconut source)
    def __eq__(self, other):  #36 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #36 (line in Coconut source)
    def __hash__(self):  #36 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #36 (line in Coconut source)
    if not TYPE_CHECKING:  #36 (line in Coconut source)
        run: _coconut.typing.Callable[[Prec], ReadP[_coconut_typevar_A_0]]  #36 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #36 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #36 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #36 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #36 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #36 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (run,) = _coconut.data_field_getters(1)  #36 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #36 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #36 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #36 (line in Coconut source)
        __iter_getitem__ = None  #36 (line in Coconut source)

    @staticmethod  #42 (line in Coconut source)
    @_coconut_tco  #43 (line in Coconut source)
    def __pure__(x: _coconut_typevar_B_0) -> ReadPrec[_coconut_typevar_B_0]:  #43 (line in Coconut source)
        return _coconut_tail_call_of(lift)(ReadP.__pure__(x))  #43 (line in Coconut source)


    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_1]) -> ReadPrec[_coconut_typevar_B_1]:  #45 (line in Coconut source)
        return ReadPrec(lambda n: self.run(n).__fmap__(func))  #46 (line in Coconut source)


    def __ap__(self, other: T.Any) -> ReadPrec:  #48 (line in Coconut source)
        return T.cast(ReadPrec[T.Any], self).__bind__(lambda f: asReadPrec(other).__fmap__(f))  #49 (line in Coconut source)


    def __bind__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], ReadPrec[_coconut_typevar_B_2]]) -> ReadPrec[_coconut_typevar_B_2]:  #51 (line in Coconut source)
        return ReadPrec(lambda n: self.run(n).__bind__(lambda a: asReadPrec(func(a)).run(n)))  #52 (line in Coconut source)


    @staticmethod  #54 (line in Coconut source)
    def __fail__(msg: str) -> ReadPrec:  #55 (line in Coconut source)
        return pfail  #55 (line in Coconut source)


    @staticmethod  #57 (line in Coconut source)
    def __empty__() -> ReadPrec:  #58 (line in Coconut source)
        return pfail  #58 (line in Coconut source)


    @_coconut_tco  #60 (line in Coconut source)
    def __alt__(  #60 (line in Coconut source)
        self, other: ReadPrec[_coconut_typevar_B_3]) -> ReadPrec[_coconut.Union[_coconut_typevar_A_0, _coconut_typevar_B_3]]:  #61 (line in Coconut source)
        return _coconut_tail_call_of((choice2))(self, asReadPrec(other))  #61 (line in Coconut source)


    def __many__(self) -> ReadPrec:  #64 (line in Coconut source)
        return ReadPrec(lambda n: _P.many(self.run(n)))  #64 (line in Coconut source)


    def __some__(self) -> ReadPrec:  #66 (line in Coconut source)
        return ReadPrec(lambda n: _P.many1(self.run(n)))  #66 (line in Coconut source)


    def __repr__(self) -> str:  #68 (line in Coconut source)
        return "<ReadPrec>"  #68 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('run',))  #68 (line in Coconut source)

if TYPE_CHECKING:  #71 (line in Coconut source)
    @_coconut_tco  #71 (line in Coconut source)
    def asReadPrec(p: T.Any) -> ReadPrec:  #71 (line in Coconut source)
        """
    asReadPrec :: ReadPrec a -> ReadPrec a
    -- resolves placeholders like pure(x) and empty to ReadPrec, and lifts
    --  a ReadP
    """  #71 (line in Coconut source)

        if _coconut.isinstance(p, ReadPrec):  #78 (line in Coconut source)
            _coconut_case_p_0 = p  #78 (line in Coconut source)
            return _coconut_case_p_0  #78 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(ReadP, _coconut.typing.cast(ReadP, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #79 (line in Coconut source)
        if _coconut.is_instance(p, _coconut_case_instance_0):  #79 (line in Coconut source)
            _coconut_case_p_1 = p  #79 (line in Coconut source)
            return lift(_coconut_case_p_1)  #79 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(Polymorphic, _coconut.typing.cast(Polymorphic, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #80 (line in Coconut source)
        if _coconut.is_instance(p, _coconut_case_instance_1):  #80 (line in Coconut source)
            _coconut_case_p_2 = p  #80 (line in Coconut source)
            return T.cast(ReadPrec, (asTypeOf)(_coconut_case_p_2, pfail))  #80 (line in Coconut source)
        raise TypeError(f"expected a ReadPrec parser, got {p!r}")  #82 (line in Coconut source)


else:  #71 (line in Coconut source)
    @_coconut_tco  #71 (line in Coconut source)
    @_coconut_match_params('0 p', {"p": 'T.Any', "return": 'ReadPrec'})  #71 (line in Coconut source)
    def asReadPrec(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #71 (line in Coconut source)
        """
    asReadPrec :: ReadPrec a -> ReadPrec a
    -- resolves placeholders like pure(x) and empty to ReadPrec, and lifts
    --  a ReadP
    """  #71 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #71 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #71 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #71 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #71 (line in Coconut source)
        if not _coconut_match_check_0:  #78 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #78 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #78 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #78 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_0, ReadPrec):  #78 (line in Coconut source)
                    _coconut_match_set_name_p = _coconut_match_temp_0  #78 (line in Coconut source)
                    if not _coconut_match_kwargs:  #78 (line in Coconut source)
                        _coconut_match_check_0 = True  #78 (line in Coconut source)
            if _coconut_match_check_0:  #78 (line in Coconut source)
                p = _coconut_match_set_name_p  #78 (line in Coconut source)

                return p  #78 (line in Coconut source)

        if not _coconut_match_check_0:  #79 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #79 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #79 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #79 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_1, ReadP):  #79 (line in Coconut source)
                    _coconut_match_set_name_p = _coconut_match_temp_1  #79 (line in Coconut source)
                    if not _coconut_match_kwargs:  #79 (line in Coconut source)
                        _coconut_match_check_0 = True  #79 (line in Coconut source)
            if _coconut_match_check_0:  #79 (line in Coconut source)
                p = _coconut_match_set_name_p  #79 (line in Coconut source)

                return _coconut_tail_call_of(lift)(p)  #79 (line in Coconut source)

        if not _coconut_match_check_0:  #80 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #80 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #80 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #80 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_2, Polymorphic):  #80 (line in Coconut source)
                    _coconut_match_set_name_p = _coconut_match_temp_2  #80 (line in Coconut source)
                    if not _coconut_match_kwargs:  #80 (line in Coconut source)
                        _coconut_match_check_0 = True  #80 (line in Coconut source)
            if _coconut_match_check_0:  #80 (line in Coconut source)
                p = _coconut_match_set_name_p  #80 (line in Coconut source)

                return T.cast(ReadPrec, (asTypeOf)(p, pfail))  #80 (line in Coconut source)

        if not _coconut_match_check_0:  #81 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #81 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #81 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #81 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_3  #81 (line in Coconut source)
                if not _coconut_match_kwargs:  #81 (line in Coconut source)
                    _coconut_match_check_0 = True  #81 (line in Coconut source)
            if _coconut_match_check_0:  #81 (line in Coconut source)
                p = _coconut_match_set_name_p  #81 (line in Coconut source)

                raise TypeError(f"expected a ReadPrec parser, got {p!r}")  #82 (line in Coconut source)



        if _coconut_match_check_0 is False:  #71 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def asReadPrec', _coconut_match_args, _coconut_match_kwargs)  #71 (line in Coconut source)




_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #85 (line in Coconut source)

def lift(p: ReadP[_coconut_typevar_A_1]) -> ReadPrec[_coconut_typevar_A_1]:  #85 (line in Coconut source)
    """
    lift :: ReadP a -> ReadPrec a
    -- p, at any precedence
    """  #89 (line in Coconut source)
    return ReadPrec(lambda _: p)  #90 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lift)  #85 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #93 (line in Coconut source)

def prec(n: Prec, p: ReadPrec[_coconut_typevar_A_2]) -> ReadPrec[_coconut_typevar_A_2]:  #93 (line in Coconut source)
    """
    prec :: Prec -> ReadPrec a -> ReadPrec a
    -- p at precedence n, if the context's precedence is at most n (and
    --  nothing otherwise)
    """  #98 (line in Coconut source)
    return ReadPrec(lambda c: p.run(n) if c <= n else _P.pfail)  #99 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(prec)  #93 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #102 (line in Coconut source)

def step(p: ReadPrec[_coconut_typevar_A_3]) -> ReadPrec[_coconut_typevar_A_3]:  #102 (line in Coconut source)
    """
    step :: ReadPrec a -> ReadPrec a
    -- p at one more than the context's precedence
    """  #106 (line in Coconut source)
    return ReadPrec(lambda c: p.run(c + 1))  #107 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(step)  #102 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #110 (line in Coconut source)

def reset(p: ReadPrec[_coconut_typevar_A_4]) -> ReadPrec[_coconut_typevar_A_4]:  #110 (line in Coconut source)
    """
    reset :: ReadPrec a -> ReadPrec a
    -- p at minPrec, as inside parentheses
    """  #114 (line in Coconut source)
    return ReadPrec(lambda _: p.run(minPrec))  #115 (line in Coconut source)


#: get :: ReadPrec Char
if not TYPE_CHECKING: _coconut_lazy_annotate_def(reset)  #110 (line in Coconut source)


get: ReadPrec[str] = lift(_P.get)  #119 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #119 (line in Coconut source)

#: look :: ReadPrec String
look: ReadPrec[str] = lift(_P.look)  #122 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #122 (line in Coconut source)

#: pfail :: ReadPrec a
pfail: ReadPrec = lift(_P.pfail)  #125 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #125 (line in Coconut source)


def choice2(p: ReadPrec, q: ReadPrec) -> ReadPrec:  #128 (line in Coconut source)
    """
    (+++) :: ReadPrec a -> ReadPrec a -> ReadPrec a
    -- symmetric choice
    """  #132 (line in Coconut source)
    return ReadPrec(lambda n: _P.choice2(p.run(n), q.run(n)))  #133 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(choice2)  #128 (line in Coconut source)


def leftChoice(p: ReadPrec, q: ReadPrec) -> ReadPrec:  #136 (line in Coconut source)
    """
    (<++) :: ReadPrec a -> ReadPrec a -> ReadPrec a
    -- left-biased choice: q's parses only if p has none
    """  #140 (line in Coconut source)
    return ReadPrec(lambda n: _P.leftChoice(p.run(n), q.run(n)))  #141 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(leftChoice)  #136 (line in Coconut source)


_coconut_op_U2b_U2b_U2b = choice2  #146 (line in Coconut source)
_coconut_op_U3c_U2b_U2b = leftChoice  #147 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #150 (line in Coconut source)

def choice(ps: _coconut.typing.Iterable[ReadPrec[_coconut_typevar_A_5]]) -> ReadPrec[_coconut_typevar_A_5]:  #150 (line in Coconut source)
    """
    choice :: [ReadPrec a] -> ReadPrec a
    """  #153 (line in Coconut source)
    return reduce(choice2, ps, pfail)  #154 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(choice)  #150 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #157 (line in Coconut source)

@_coconut_tco  #160 (line in Coconut source)
def readPrec_to_P(p: ReadPrec[_coconut_typevar_A_6], n: Prec) -> ReadP[_coconut_typevar_A_6]:  #157 (line in Coconut source)
    """
    readPrec_to_P :: ReadPrec a -> (Int -> ReadP a)
    """  #160 (line in Coconut source)
    return _coconut_tail_call_of(asReadPrec(p).run)(n)  #161 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readPrec_to_P)  #157 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #164 (line in Coconut source)

def readP_to_Prec(func: _coconut.typing.Callable[[int], ReadP[_coconut_typevar_A_7]]) -> ReadPrec[_coconut_typevar_A_7]:  #164 (line in Coconut source)
    """
    readP_to_Prec :: (Int -> ReadP a) -> ReadPrec a
    """  #167 (line in Coconut source)
    return ReadPrec(func)  #168 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readP_to_Prec)  #164 (line in Coconut source)


def readPrec_to_S(p: ReadPrec, n: Prec) -> ReadS[T.Any]:  #171 (line in Coconut source)
    """
    readPrec_to_S :: ReadPrec a -> (Int -> ReadS a)
    """  #174 (line in Coconut source)
    return _coconut_partial(readP_to_S, readPrec_to_P(p, n))  #175 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readPrec_to_S)  #171 (line in Coconut source)


def readS_to_Prec(func: _coconut.typing.Callable[[Prec], ReadS[T.Any]]) -> ReadPrec:  #178 (line in Coconut source)
    """
    readS_to_Prec :: (Int -> ReadS a) -> ReadPrec a
    -- e.g. readS_to_Prec(n => readsPrec$(n)) reads any value Read knows
    """  #182 (line in Coconut source)
    return ReadPrec(lambda n: readS_to_P(func(n)))  #183 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readS_to_Prec)  #178 (line in Coconut source)


__all__ = [  #186 (line in Coconut source)
    "ReadPrec",  #187 (line in Coconut source)
    "Prec",  #188 (line in Coconut source)
    "minPrec",  #189 (line in Coconut source)
    "asReadPrec",  #190 (line in Coconut source)
    "lift",  #191 (line in Coconut source)
    "prec",  #192 (line in Coconut source)
    "step",  #193 (line in Coconut source)
    "reset",  #194 (line in Coconut source)
    "get",  #195 (line in Coconut source)
    "look",  #196 (line in Coconut source)
    "pfail",  #197 (line in Coconut source)
    "choice2",  #198 (line in Coconut source)
    "leftChoice",  #199 (line in Coconut source)
    "choice",  #200 (line in Coconut source)
    "readPrec_to_P",  #201 (line in Coconut source)
    "readP_to_Prec",  #202 (line in Coconut source)
    "readPrec_to_S",  #203 (line in Coconut source)
    "readS_to_Prec", "_coconut_op_U2b_U2b_U2b", "_coconut_op_U3c_U2b_U2b"]  #204 (line in Coconut source)
