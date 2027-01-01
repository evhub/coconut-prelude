#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x87badc7e

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../prelude-source/Data/Serialize/Get.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Serialize.Get: a monad for decoding binary data (the cereal package).

It's Data.Binary.Get's Get, so their decoders can be used together, but
running one here gives an Either rather than raising an error:

    @do
    async def packet() -> Get[(int; bytes)]:
        kind = await getWord8
        payload = await getNested(getWord16be, remaining `bind` getBytes)
        return pure((kind, payload))

    runGet(packet(), b"\\x01\\x00\\x03abc") == Right((1, b"abc"))
    runGet(packet(), b"\\x01\\x00")  # Left("too few bytes\\nFrom:\\tdemandInput\\n\\n")

runGetPartial decodes input that arrives in pieces. (Then remaining and isEmpty
wait for the end of the input, where cereal's look only at the current piece.)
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



if TYPE_CHECKING:  #20 (line in Coconut source)
    import typing as T  #20 (line in Coconut source)
else:  #20 (line in Coconut source)
    try:  #20 (line in Coconut source)
        T = _coconut.typing  #20 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #20 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #20 (line in Coconut source)

from prelude.base.types import Unit  #22 (line in Coconut source)
from prelude.base.types import Maybe  #22 (line in Coconut source)
from prelude.base.types import Just  #22 (line in Coconut source)
from prelude.base.types import nothing  #22 (line in Coconut source)
from prelude.base.types import Either  #22 (line in Coconut source)
from prelude.base.types import Left  #22 (line in Coconut source)
from prelude.base.types import Right  #22 (line in Coconut source)
from prelude.Data.Array import Array  #23 (line in Coconut source)
from prelude.Data.Array import listArray  #23 (line in Coconut source)
from prelude.Data.Binary import _get_many  #24 (line in Coconut source)
from prelude.Data.Binary.Get import Decoder  #25 (line in Coconut source)
from prelude.Data.Binary.Get import Get  #25 (line in Coconut source)
from prelude.Data.Binary.Get import asGet  #25 (line in Coconut source)
from prelude.Data.Binary.Get import bytesRead  #25 (line in Coconut source)
from prelude.Data.Binary.Get import getInt16be  #25 (line in Coconut source)
from prelude.Data.Binary.Get import getInt16le  #25 (line in Coconut source)
from prelude.Data.Binary.Get import getInt32be  #25 (line in Coconut source)
from prelude.Data.Binary.Get import getInt32le  #25 (line in Coconut source)
from prelude.Data.Binary.Get import getInt64be  #25 (line in Coconut source)
from prelude.Data.Binary.Get import getInt64le  #25 (line in Coconut source)
from prelude.Data.Binary.Get import getInt8  #25 (line in Coconut source)
from prelude.Data.Binary.Get import getWord16be  #25 (line in Coconut source)
from prelude.Data.Binary.Get import getWord16host  #25 (line in Coconut source)
from prelude.Data.Binary.Get import getWord16le  #25 (line in Coconut source)
from prelude.Data.Binary.Get import getWord32be  #25 (line in Coconut source)
from prelude.Data.Binary.Get import getWord32host  #25 (line in Coconut source)
from prelude.Data.Binary.Get import getWord32le  #25 (line in Coconut source)
from prelude.Data.Binary.Get import getWord64be  #25 (line in Coconut source)
from prelude.Data.Binary.Get import getWord64host  #25 (line in Coconut source)
from prelude.Data.Binary.Get import getWord64le  #25 (line in Coconut source)
from prelude.Data.Binary.Get import getWord8  #25 (line in Coconut source)
from prelude.Data.Binary.Get import getWordhost  #25 (line in Coconut source)
from prelude.Data.Binary.Get import isEmpty  #25 (line in Coconut source)
from prelude.Data.Binary.Get import isolate  #25 (line in Coconut source)
from prelude.Data.Binary.Get import label  #25 (line in Coconut source)
from prelude.Data.Binary.Get import lookAhead  #25 (line in Coconut source)
from prelude.Data.Binary.Get import lookAheadE  #25 (line in Coconut source)
from prelude.Data.Binary.Get import lookAheadM  #25 (line in Coconut source)
from prelude.Data.Binary.Get import remaining  #25 (line in Coconut source)
from prelude.Data.Binary.Get import skip  #25 (line in Coconut source)
from prelude.Data.Binary.Get import Done as _Decoded  #57 (line in Coconut source)
from prelude.Data.Binary.Get import Fail as _Failed  #57 (line in Coconut source)
from prelude.Data.Binary.Get import Partial as _Waiting  #57 (line in Coconut source)
from prelude.Data.Binary.Get import pushChunk  #57 (line in Coconut source)
from prelude.Data.Binary.Get import runGetIncremental  #57 (line in Coconut source)
from prelude.Data.Binary.Get import runGetOrFail  #57 (line in Coconut source)
from prelude.Data.Binary.Get import _Read  #57 (line in Coconut source)
from prelude.Data.Binary.Get import _take  #57 (line in Coconut source)
from prelude.Data.Sequence import Seq  #67 (line in Coconut source)
from prelude.Data.Tree import Node  #68 (line in Coconut source)
from prelude.Data.Tree import Tree  #68 (line in Coconut source)


# Running decoders:


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #74 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #84 (line in Coconut source)
if TYPE_CHECKING:  #74 (line in Coconut source)
    class _coconut_type_first_Result(_coconut.type_first['Result']): pass  # pyright: ignore[reportMissingTypeArgument]  #74 (line in Coconut source)
class _coconut_union_Result(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_A_0]):  #74 (line in Coconut source)
    """
    data Result r = Fail String ByteString | Partial (ByteString -> Result r) | Done r ByteString
    -- the state of a decoder: finished, with the input it didn't use, or
    --  waiting for the next piece of input (b"" if there isn't any)
    """  #79 (line in Coconut source)
    __slots__ = ()  #74 (line in Coconut source)
    if TYPE_CHECKING:  #74 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_Result[_coconut.typing.Any]], ...]]'  #74 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Result[_coconut.typing.Any]]]'  #74 (line in Coconut source)
    else:  #74 (line in Coconut source)
        _coconut_union_variants = ('Fail', 'Partial', 'Done')  #74 (line in Coconut source)

    if TYPE_CHECKING:  #84 (line in Coconut source)
        def __fmap__(self: _coconut.typing.Union[Fail[_coconut_typevar_A_0], Partial[_coconut_typevar_A_0], Done[_coconut_typevar_A_0]], func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_0]) -> Result[_coconut_typevar_B_0]:  # pyright: ignore[reportGeneralTypeIssues]  #84 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #84 (line in Coconut source)
                if _coconut.isinstance(self, Fail) or _coconut.isinstance(self, Partial) or _coconut.isinstance(self, Done):  #84 (line in Coconut source)
                    pass  #84 (line in Coconut source)
                else:  #84 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #84 (line in Coconut source)
            if _coconut.isinstance(self, Fail):  #86 (line in Coconut source)
                msg = self.msg  #86 (line in Coconut source)
                _coconut_case_rest_0 = self.rest  #86 (line in Coconut source)
                return Fail(msg, _coconut_case_rest_0)  #86 (line in Coconut source)
            if _coconut.isinstance(self, Partial):  #87 (line in Coconut source)
                resume = self.resume  #87 (line in Coconut source)
                return Partial(_coconut_base_compose(resume, (_coconut.operator.methodcaller("__fmap__", func), 0, False)))  #87 (line in Coconut source)
            if _coconut.isinstance(self, Done):  #88 (line in Coconut source)
                x = self.value  #88 (line in Coconut source)
                _coconut_case_rest_1 = self.rest  #88 (line in Coconut source)
                return Done(func(x), _coconut_case_rest_1)  #88 (line in Coconut source)


            raise _coconut.NotImplementedError  #84 (line in Coconut source)
    else:  #84 (line in Coconut source)
        @_coconut_match_params('1 self, func')  #84 (line in Coconut source)
        def __fmap__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #84 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #84 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #84 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #84 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #84 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #84 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #84 (line in Coconut source)
            if not _coconut_match_check_0:  #86 (line in Coconut source)
                if _coconut_match_args_len == 2:  #86 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #86 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_0, Fail):  #86 (line in Coconut source)
                        _coconut_match_temp_1 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is Fail and _coconut.len(_coconut_match_temp_0) == 2 else _coconut_match_data_fields(_coconut_match_temp_0, Fail, 'Fail', 2)  #86 (line in Coconut source)
                        if _coconut_match_temp_1 is not None:  #86 (line in Coconut source)
                            _coconut_match_set_name_msg = _coconut_match_temp_1[0]  #86 (line in Coconut source)
                            _coconut_match_set_name_rest = _coconut_match_temp_1[1]  #86 (line in Coconut source)
                            if not _coconut_match_kwargs:  #86 (line in Coconut source)
                                _coconut_match_check_0 = True  #86 (line in Coconut source)
                if _coconut_match_check_0:  #86 (line in Coconut source)
                    msg = _coconut_match_set_name_msg  #86 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #86 (line in Coconut source)

                    return Fail(msg, rest)  #86 (line in Coconut source)

            if not _coconut_match_check_0:  #87 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #87 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #87 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0]  #87 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #87 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_2, Partial):  #87 (line in Coconut source)
                        _coconut_match_temp_4 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is Partial and _coconut.len(_coconut_match_temp_2) == 1 else _coconut_match_data_fields(_coconut_match_temp_2, Partial, 'Partial', 1)  #87 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_3  #87 (line in Coconut source)
                        if _coconut_match_temp_4 is not None:  #87 (line in Coconut source)
                            _coconut_match_set_name_resume = _coconut_match_temp_4[0]  #87 (line in Coconut source)
                            if not _coconut_match_kwargs:  #87 (line in Coconut source)
                                _coconut_match_check_0 = True  #87 (line in Coconut source)
                if _coconut_match_check_0:  #87 (line in Coconut source)
                    resume = _coconut_match_set_name_resume  #87 (line in Coconut source)
                    func = _coconut_match_set_name_func  #87 (line in Coconut source)

                    return Partial(_coconut_base_compose(resume, (_coconut.operator.methodcaller("__fmap__", func), 0, False)))  #87 (line in Coconut source)

            if not _coconut_match_check_0:  #88 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #88 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #88 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[0]  #88 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #88 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_5, Done):  #88 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_temp_5 if _coconut_type(_coconut_match_temp_5) is Done and _coconut.len(_coconut_match_temp_5) == 2 else _coconut_match_data_fields(_coconut_match_temp_5, Done, 'Done', 2)  #88 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_6  #88 (line in Coconut source)
                        if _coconut_match_temp_7 is not None:  #88 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_7[0]  #88 (line in Coconut source)
                            _coconut_match_set_name_rest = _coconut_match_temp_7[1]  #88 (line in Coconut source)
                            if not _coconut_match_kwargs:  #88 (line in Coconut source)
                                _coconut_match_check_0 = True  #88 (line in Coconut source)
                if _coconut_match_check_0:  #88 (line in Coconut source)
                    x = _coconut_match_set_name_x  #88 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #88 (line in Coconut source)
                    func = _coconut_match_set_name_func  #88 (line in Coconut source)

                    return Done(func(x), rest)  #88 (line in Coconut source)



            if _coconut_match_check_0 is False:  #84 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __fmap__[B]', _coconut_match_args, _coconut_match_kwargs)  #84 (line in Coconut source)




    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #74 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Result = _coconut.class_named(_coconut_py_str('Result'))(_coconut_union_Result)  #74 (line in Coconut source)
if TYPE_CHECKING:  #80 (line in Coconut source)
    class _coconut_data_tuple_Fail(_coconut.typing.Tuple['str', 'bytes'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #80 (line in Coconut source)
        pass  #80 (line in Coconut source)
    class _coconut_data_fields_Fail(_coconut_type_first_Result, _coconut_data_tuple_Fail[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #80 (line in Coconut source)
        __match_args__ = ('msg', 'rest')  #80 (line in Coconut source)
        def __new__(cls, msg: 'str', rest: 'bytes') -> 'Fail[_coconut.typing.Any]':  #80 (line in Coconut source)
            raise _coconut.NotImplementedError()  #80 (line in Coconut source)
        @_coconut.property  #80 (line in Coconut source)
        def msg(self) -> 'str':  #80 (line in Coconut source)
            raise _coconut.NotImplementedError()  #80 (line in Coconut source)
        @_coconut.property  #80 (line in Coconut source)
        def rest(self) -> 'bytes':  #80 (line in Coconut source)
            raise _coconut.NotImplementedError()  #80 (line in Coconut source)
else:  #80 (line in Coconut source)
    class _coconut_data_fields_Fail(_coconut.NamedTuple("Fail", [("msg", 'str'), ("rest", 'bytes')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #80 (line in Coconut source)
        __slots__ = ()  #80 (line in Coconut source)
class Fail(_coconut_union_Result[_coconut_typevar_A_0], _coconut_data_fields_Fail[_coconut_typevar_A_0], _coconut.union_variant):  #80 (line in Coconut source)
    __slots__ = ()  #80 (line in Coconut source)
    _coconut_is_data = True  #80 (line in Coconut source)
    __match_args__ = ('msg', 'rest')  #80 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #80 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #80 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #80 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #80 (line in Coconut source)
    def __eq__(self, other):  #80 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #80 (line in Coconut source)
    def __hash__(self):  #80 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #80 (line in Coconut source)
    if not TYPE_CHECKING:  #80 (line in Coconut source)
        msg: str  #80 (line in Coconut source)
        rest: bytes  #80 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #80 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #80 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #80 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #80 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #80 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #80 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (msg, rest,) = _coconut.data_field_getters(2)  #80 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #80 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('msg', 'rest'))  #80 (line in Coconut source)
if TYPE_CHECKING:  #81 (line in Coconut source)
    class _coconut_data_tuple_Partial(_coconut.typing.Tuple['_coconut.typing.Callable[[bytes], Result[_coconut_typevar_A_0]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #81 (line in Coconut source)
        pass  #81 (line in Coconut source)
    class _coconut_data_fields_Partial(_coconut_type_first_Result, _coconut_data_tuple_Partial[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #81 (line in Coconut source)
        __match_args__ = ('resume',)  #81 (line in Coconut source)
        def __new__(cls, resume: '_coconut.typing.Callable[[bytes], Result[_coconut_typevar_A_0]]'):  #81 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #81 (line in Coconut source)
        @_coconut.property  #81 (line in Coconut source)
        def resume(self) -> '_coconut.typing.Callable[[bytes], Result[_coconut_typevar_A_0]]':  #81 (line in Coconut source)
            raise _coconut.NotImplementedError()  #81 (line in Coconut source)
else:  #81 (line in Coconut source)
    class _coconut_data_fields_Partial(_coconut.NamedTuple("Partial", [("resume", '_coconut.typing.Callable[[bytes], Result[_coconut_typevar_A_0]]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #81 (line in Coconut source)
        __slots__ = ()  #81 (line in Coconut source)
class Partial(_coconut_union_Result[_coconut_typevar_A_0], _coconut_data_fields_Partial[_coconut_typevar_A_0], _coconut.union_variant):  #81 (line in Coconut source)
    __slots__ = ()  #81 (line in Coconut source)
    _coconut_is_data = True  #81 (line in Coconut source)
    __match_args__ = ('resume',)  #81 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #81 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #81 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #81 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #81 (line in Coconut source)
    def __eq__(self, other):  #81 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #81 (line in Coconut source)
    def __hash__(self):  #81 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #81 (line in Coconut source)
    if not TYPE_CHECKING:  #81 (line in Coconut source)
        resume: _coconut.typing.Callable[[bytes], Result[_coconut_typevar_A_0]]  #81 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #81 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #81 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #81 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #81 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #81 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #81 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (resume,) = _coconut.data_field_getters(1)  #81 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #81 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('resume',))  #81 (line in Coconut source)
if TYPE_CHECKING:  #82 (line in Coconut source)
    class _coconut_data_tuple_Done(_coconut.typing.Tuple['_coconut_typevar_A_0', 'bytes'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #82 (line in Coconut source)
        pass  #82 (line in Coconut source)
    class _coconut_data_fields_Done(_coconut_type_first_Result, _coconut_data_tuple_Done[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #82 (line in Coconut source)
        __match_args__ = ('value', 'rest')  #82 (line in Coconut source)
        def __new__(cls, value: '_coconut_typevar_A_0', rest: 'bytes'):  #82 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #82 (line in Coconut source)
        @_coconut.property  #82 (line in Coconut source)
        def value(self) -> '_coconut_typevar_A_0':  #82 (line in Coconut source)
            raise _coconut.NotImplementedError()  #82 (line in Coconut source)
        @_coconut.property  #82 (line in Coconut source)
        def rest(self) -> 'bytes':  #82 (line in Coconut source)
            raise _coconut.NotImplementedError()  #82 (line in Coconut source)
else:  #82 (line in Coconut source)
    class _coconut_data_fields_Done(_coconut.NamedTuple("Done", [("value", '_coconut_typevar_A_0'), ("rest", 'bytes')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #82 (line in Coconut source)
        __slots__ = ()  #82 (line in Coconut source)
class Done(_coconut_union_Result[_coconut_typevar_A_0], _coconut_data_fields_Done[_coconut_typevar_A_0], _coconut.union_variant):  #82 (line in Coconut source)
    __slots__ = ()  #82 (line in Coconut source)
    _coconut_is_data = True  #82 (line in Coconut source)
    __match_args__ = ('value', 'rest')  #82 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #82 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #82 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #82 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #82 (line in Coconut source)
    def __eq__(self, other):  #82 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #82 (line in Coconut source)
    def __hash__(self):  #82 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #82 (line in Coconut source)
    if not TYPE_CHECKING:  #82 (line in Coconut source)
        value: _coconut_typevar_A_0  #82 (line in Coconut source)
        rest: bytes  #82 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #82 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #82 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #82 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #82 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #82 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #82 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (value, rest,) = _coconut.data_field_getters(2)  #82 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #82 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('value', 'rest'))  #82 (line in Coconut source)
if TYPE_CHECKING:  #74 (line in Coconut source)
    _coconut_never_type_Result: _coconut.typing.TypeAlias = _coconut.Annotated[_coconut.typing.NoReturn, _coconut.type_first['_coconut.typing.Tuple[_coconut_data_tuple_Fail[_coconut.typing.Any], _coconut_data_tuple_Partial[_coconut.typing.Any], _coconut_data_tuple_Done[_coconut.typing.Any]]']]  # pyright: ignore[reportMissingTypeArgument]  #74 (line in Coconut source)
    Result: _coconut.typing.TypeAlias = _coconut.typing.Union[_coconut_never_type_Result, Fail[_coconut_typevar_A_0], Partial[_coconut_typevar_A_0], Done[_coconut_typevar_A_0]]  #74 (line in Coconut source)
else:  #74 (line in Coconut source)
    _coconut_union_Result.__union_variants__ = (Fail, Partial, Done)  #74 (line in Coconut source)
    _coconut_union_Result.__union__ = _coconut_union_Result  #74 (line in Coconut source)
    Result = _coconut_union_Result  #74 (line in Coconut source)

def _message(msg: str) -> str:  #91 (line in Coconut source)
    """cereal's form of an error message, given binary's, which has the labels on lines after it."""  #92 (line in Coconut source)
    _coconut_where_lines_0 = msg.split("\n")  #94 (line in Coconut source)
    _coconut_where_short_0 = _coconut_where_lines_0[0] == "not enough bytes"  #95 (line in Coconut source)
    _coconut_where_problem_0 = "too few bytes" if _coconut_where_short_0 else f"Failed reading: {_coconut_where_lines_0[0]}"  #96 (line in Coconut source)
    _coconut_where_labels_0 = (["demandInput",] if _coconut_where_short_0 else []) + _coconut_where_lines_0[1:]  #97 (line in Coconut source)
    _coconut_where_trace_0 = "From:\t" + "\n\t".join(_coconut_where_labels_0) + "\n" if _coconut_where_labels_0 else "Empty call stack"  #98 (line in Coconut source)


    return f"{_coconut_where_problem_0}\n{_coconut_where_trace_0}\n"  #93 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_message)  #91 (line in Coconut source)


if TYPE_CHECKING:  #101 (line in Coconut source)
    def _result(decoder: Decoder) -> Result[T.Any]:  #101 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #101 (line in Coconut source)
            if _coconut.isinstance(decoder, _coconut.unhandled_data_type(_Decoded, 3)[0] or _Decoded) or _coconut.isinstance(decoder, _coconut.unhandled_data_type(_Failed, 3)[0] or _Failed) or _coconut.isinstance(decoder, _coconut.unhandled_data_type(_Waiting, 1)[0] or _Waiting):  #101 (line in Coconut source)
                pass  #101 (line in Coconut source)
            else:  #101 (line in Coconut source)
                _coconut.match_must_be_total(decoder)  #101 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, _Decoded, '_Decoded', 3)  # type: _coconut_matched_fields  #103 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, _Failed, '_Failed', 3)  # type: _coconut_matched_fields  #104 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, _Waiting, '_Waiting', 1)  # type: _coconut_matched_fields  #105 (line in Coconut source)
        if _coconut.isinstance(decoder, _Decoded):  #103 (line in Coconut source)
            _coconut_case_rest_2 = _coconut.data_fields_tuple(_coconut.fields_of(_Decoded)(decoder))[0]  #103 (line in Coconut source)
            x = _coconut.data_fields_tuple(_coconut.fields_of(_Decoded)(decoder))[2]  #103 (line in Coconut source)
            return Done(x, _coconut_case_rest_2)  #103 (line in Coconut source)
        if _coconut.isinstance(decoder, _Failed):  #104 (line in Coconut source)
            _coconut_case_rest_3 = _coconut.data_fields_tuple(_coconut.fields_of(_Failed)(decoder))[0]  #104 (line in Coconut source)
            msg = _coconut.data_fields_tuple(_coconut.fields_of(_Failed)(decoder))[2]  #104 (line in Coconut source)
            return Fail(_message(msg), _coconut_case_rest_3)  #104 (line in Coconut source)
        if _coconut.isinstance(decoder, _Waiting):  #105 (line in Coconut source)
            resume = _coconut.data_fields_tuple(_coconut.fields_of(_Waiting)(decoder))[0]  #105 (line in Coconut source)
            return Partial(lambda bs: _result(resume(Just(bs) if bs else nothing)))  #105 (line in Coconut source)


        raise _coconut.NotImplementedError  #101 (line in Coconut source)
else:  #101 (line in Coconut source)
    @_coconut_match_params('1 decoder', {"decoder": 'Decoder', "return": 'Result[T.Any]'})  #101 (line in Coconut source)
    def _result(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #101 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #101 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #101 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #101 (line in Coconut source)
        if not _coconut_match_check_1:  #103 (line in Coconut source)
            if _coconut_match_args_len == 1:  #103 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #103 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, _Decoded if TYPE_CHECKING or _coconut_type(_Decoded) is _coconut_type else _coconut_checkable(_Decoded)):  #103 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, _Decoded, '_Decoded', 3)  # type: _coconut_matched_fields  #103 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #103 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_9[0]  #103 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_9[2]  #103 (line in Coconut source)
                        if not _coconut_match_kwargs:  #103 (line in Coconut source)
                            _coconut_match_check_1 = True  #103 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_9 is None:  #103 (line in Coconut source)
                        _coconut_match_check_1 = None  #103 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_8, _Decoded, '_Decoded', 3, ())  #103 (line in Coconut source)
            if _coconut_match_check_1:  #103 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #103 (line in Coconut source)
                x = _coconut_match_set_name_x  #103 (line in Coconut source)

                return Done(x, rest)  #103 (line in Coconut source)

        if not _coconut_match_check_1:  #104 (line in Coconut source)
            if _coconut_match_args_len == 1:  #104 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0]  #104 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, _Failed if TYPE_CHECKING or _coconut_type(_Failed) is _coconut_type else _coconut_checkable(_Failed)):  #104 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_10, _Failed, '_Failed', 3)  # type: _coconut_matched_fields  #104 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #104 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_11[0]  #104 (line in Coconut source)
                        _coconut_match_set_name_msg = _coconut_match_temp_11[2]  #104 (line in Coconut source)
                        if not _coconut_match_kwargs:  #104 (line in Coconut source)
                            _coconut_match_check_1 = True  #104 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_11 is None:  #104 (line in Coconut source)
                        _coconut_match_check_1 = None  #104 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_10, _Failed, '_Failed', 3, ())  #104 (line in Coconut source)
            if _coconut_match_check_1:  #104 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #104 (line in Coconut source)
                msg = _coconut_match_set_name_msg  #104 (line in Coconut source)

                return Fail(_message(msg), rest)  #104 (line in Coconut source)

        if not _coconut_match_check_1:  #105 (line in Coconut source)
            if _coconut_match_args_len == 1:  #105 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0]  #105 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_12, _Waiting if TYPE_CHECKING or _coconut_type(_Waiting) is _coconut_type else _coconut_checkable(_Waiting)):  #105 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_fields(_coconut_match_temp_12, _Waiting, '_Waiting', 1)  # type: _coconut_matched_fields  #105 (line in Coconut source)
                    if _coconut_match_temp_13 is not None:  #105 (line in Coconut source)
                        _coconut_match_set_name_resume = _coconut_match_temp_13[0]  #105 (line in Coconut source)
                        if not _coconut_match_kwargs:  #105 (line in Coconut source)
                            _coconut_match_check_1 = True  #105 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_13 is None:  #105 (line in Coconut source)
                        _coconut_match_check_1 = None  #105 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_12, _Waiting, '_Waiting', 1, ())  #105 (line in Coconut source)
            if _coconut_match_check_1:  #105 (line in Coconut source)
                resume = _coconut_match_set_name_resume  #105 (line in Coconut source)

                return Partial(lambda bs: _result(resume(Just(bs) if bs else nothing)))  #105 (line in Coconut source)



        if not _coconut_match_check_1:  #101 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _result', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_0)  #101 (line in Coconut source)




_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #108 (line in Coconut source)

def runGet(m: Get[_coconut_typevar_A_1], bs: bytes) -> Either[str, _coconut_typevar_A_1]:  #108 (line in Coconut source)
    """
    runGet :: Get a -> ByteString -> Either String a
    """  #111 (line in Coconut source)
    return (fmap)(_coconut.operator.itemgetter((0)), runGetState(m, bs, 0))  #112 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runGet)  #108 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #115 (line in Coconut source)

@_coconut_tco  #119 (line in Coconut source)
def runGetState(m: Get[_coconut_typevar_A_2], bs: bytes, offset: int) -> Either[str, (_coconut.typing.Tuple[_coconut_typevar_A_2, bytes])]:  #115 (line in Coconut source)
    """
    runGetState :: Get a -> ByteString -> Int -> Either String (a, ByteString)
    -- starts at an offset, and returns the rest of the input too
    """  #119 (line in Coconut source)
    _coconut_case_match_to_0 = runGetOrFail(m, bs[offset:])  #120 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #121 (line in Coconut source)
    if TYPE_CHECKING:  #121 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #121 (line in Coconut source)
        _coconut_match_set_name_rest = _coconut.unmatched  #121 (line in Coconut source)
        _coconut_match_set_name_x = _coconut.unmatched  #121 (line in Coconut source)
        rest = _coconut.unmatched  #121 (line in Coconut source)
        x = _coconut.unmatched  #121 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #121 (line in Coconut source)
        _coconut_match_temp_14 = _coconut_match_fields(_coconut_case_match_to_0, Right, 'Right', 1)  # type: _coconut_matched_fields  #121 (line in Coconut source)
        if _coconut_match_temp_14 is not None:  #121 (line in Coconut source)
            _coconut_match_temp_15 = _coconut_match_temp_14[0]  #121 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_15, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_15, _coconut.list) or _coconut.isinstance(_coconut_match_temp_15, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_15, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_15) == 3):  #121 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_match_temp_15[0]  #121 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_15[2]  #121 (line in Coconut source)
                _coconut_case_match_check_0 = True  #121 (line in Coconut source)
    if _coconut_case_match_check_0:  #121 (line in Coconut source)
        rest = _coconut_match_set_name_rest  #121 (line in Coconut source)
        x = _coconut_match_set_name_x  #121 (line in Coconut source)
    if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_15, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_15, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_15, _coconut.str_like_types)):  #121 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case Right((rest, _, x))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #121 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #121 (line in Coconut source)
        return _coconut_tail_call_of(Right)((x, rest))  #121 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #122 (line in Coconut source)
        if TYPE_CHECKING:  #122 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #122 (line in Coconut source)
            _coconut_match_set_name_msg = _coconut.unmatched  #122 (line in Coconut source)
            msg = _coconut.unmatched  #122 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #122 (line in Coconut source)
            _coconut_match_temp_16 = _coconut_match_fields(_coconut_case_match_to_0, Left, 'Left', 1)  # type: _coconut_matched_fields  #122 (line in Coconut source)
            if _coconut_match_temp_16 is not None:  #122 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_temp_16[0]  #122 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_17, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_17, _coconut.list) or _coconut.isinstance(_coconut_match_temp_17, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_17, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_17) == 3):  #122 (line in Coconut source)
                    _coconut_match_set_name_msg = _coconut_match_temp_17[2]  #122 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #122 (line in Coconut source)
        if _coconut_case_match_check_0:  #122 (line in Coconut source)
            msg = _coconut_match_set_name_msg  #122 (line in Coconut source)
        if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_17, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_17, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_17, _coconut.str_like_types)):  #122 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case Left((_, _, msg))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #122 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #122 (line in Coconut source)
            return _coconut_tail_call_of(Left)(_message(msg))  #122 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #120 (line in Coconut source)
        if TYPE_CHECKING:  #120 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #120 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Right, 1)[0] or Right) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #120 (line in Coconut source)
                _coconut.match_already_handled()  #120 (line in Coconut source)
            elif _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #120 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #120 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = _coconut.data_fields_tuple(_coconut.fields_of(Right)(_coconut_case_match_to_0))[0]  #120 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.tuple) and _coconut.len(_coconut_exhaustiveness_field_0) == 3:  #120 (line in Coconut source)
                    _coconut.match_already_handled()  #120 (line in Coconut source)
                else:  #120 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut.tuple_leftover(_coconut_exhaustiveness_field_0, _coconut_exhaustiveness_field_0 if not _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #120 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_exhaustiveness_field_0)  #120 (line in Coconut source)
            elif _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #120 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #120 (line in Coconut source)
                _coconut_exhaustiveness_field_1 = _coconut.data_fields_tuple(_coconut.fields_of(Left)(_coconut_case_match_to_0))[0]  #120 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.tuple) and _coconut.len(_coconut_exhaustiveness_field_1) == 3:  #120 (line in Coconut source)
                    _coconut.match_already_handled()  #120 (line in Coconut source)
                else:  #120 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut.tuple_leftover(_coconut_exhaustiveness_field_1, _coconut_exhaustiveness_field_1 if not _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #120 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_exhaustiveness_field_1)  #120 (line in Coconut source)
            else:  #120 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #120 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #120 (line in Coconut source)

    raise _coconut_MatchError('match runGetOrFail(m, bs[offset:]):', _coconut_case_match_to_0)  #120 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(runGetState)  #115 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #125 (line in Coconut source)

@_coconut_tco  #129 (line in Coconut source)
def runGetLazy(m: Get[_coconut_typevar_A_3], chunks: _coconut.typing.Union[bytes, _coconut.typing.Iterable[bytes]]) -> Either[str, _coconut_typevar_A_3]:  #125 (line in Coconut source)
    """
    runGetLazy :: Get a -> LazyByteString -> Either String a
    -- takes a ByteString or an iterable of chunks
    """  #129 (line in Coconut source)
    return _coconut_tail_call_of(runGet)(m, _joined(chunks))  #130 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runGetLazy)  #125 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #133 (line in Coconut source)

@_coconut_tco  #136 (line in Coconut source)
def runGetLazyState(m: Get[_coconut_typevar_A_4], chunks: _coconut.typing.Union[bytes, _coconut.typing.Iterable[bytes]]) -> Either[str, (_coconut.typing.Tuple[_coconut_typevar_A_4, bytes])]:  #133 (line in Coconut source)
    """
    runGetLazyState :: Get a -> LazyByteString -> Either String (a, LazyByteString)
    """  #136 (line in Coconut source)
    return _coconut_tail_call_of(runGetState)(m, _joined(chunks), 0)  #137 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runGetLazyState)  #133 (line in Coconut source)


def _joined(chunks: _coconut.typing.Union[bytes, _coconut.typing.Iterable[bytes]]) -> bytes:  #140 (line in Coconut source)
    return (chunks if (_coconut.isinstance)(chunks, bytes) else b"".join(chunks))  #141 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_joined)  #140 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #145 (line in Coconut source)

@_coconut_tco  #149 (line in Coconut source)
def runGetPartial(m: Get[_coconut_typevar_A_5], bs: bytes) -> Result[_coconut_typevar_A_5]:  #145 (line in Coconut source)
    """
    runGetPartial :: Get a -> ByteString -> Result a
    -- decodes as much as it can of the first piece of the input
    """  #149 (line in Coconut source)
    return _coconut_tail_call_of(_result)(pushChunk(runGetIncremental(m), bs))  #150 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runGetPartial)  #145 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #153 (line in Coconut source)

@_coconut_tco  #158 (line in Coconut source)
def runGetChunk(m: Get[_coconut_typevar_A_6], _size: Maybe[int], bs: bytes) -> Result[_coconut_typevar_A_6]:  #153 (line in Coconut source)
    """
    runGetChunk :: Get a -> Maybe Int -> ByteString -> Result a
    -- runGetPartial; the size of the rest of the input, which tells cereal's
    --  remaining what to return, isn't needed here
    """  #158 (line in Coconut source)
    return _coconut_tail_call_of(runGetPartial)(m, bs)  #159 (line in Coconut source)


# Reading bytes:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runGetChunk)  #153 (line in Coconut source)


@_coconut_tco  #165 (line in Coconut source)
def ensure(n: int) -> Get[bytes]:  #165 (line in Coconut source)
    """
    ensure :: Int -> Get ByteString
    -- the input that there is so far, without consuming it, which is at
    --  least n bytes; fails if there aren't that many
    """  #170 (line in Coconut source)
    return _coconut_tail_call_of(Get)(  #171 (line in Coconut source)
        _Read(  #172 (line in Coconut source)
            lambda buf, start, end, _: Right(  #173 (line in Coconut source)
                (buf[start:end], start)  #174 (line in Coconut source)
            ) if end - start >= n else None))  #175 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ensure)  #165 (line in Coconut source)


@_coconut_tco  #180 (line in Coconut source)
def uncheckedLookAhead(n: int) -> Get[bytes]:  #180 (line in Coconut source)
    """
    uncheckedLookAhead :: Int -> Get ByteString
    -- up to n of the next bytes that there are so far, without consuming them
    """  #184 (line in Coconut source)
    return _coconut_tail_call_of(Get)(_Read(lambda buf, start, end, _: Right((buf[start:min(start + n, end)], start))))  #185 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(uncheckedLookAhead)  #180 (line in Coconut source)


@_coconut_tco  #188 (line in Coconut source)
def uncheckedSkip(n: int) -> Get[Unit]:  #188 (line in Coconut source)
    """
    uncheckedSkip :: Int -> Get ()
    -- skips up to n bytes of what there is so far
    """  #192 (line in Coconut source)
    return _coconut_tail_call_of(Get)(_Read(lambda _, start, end, _done: Right(((), min(start + n, end)))))  #193 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(uncheckedSkip)  #188 (line in Coconut source)


@_coconut_tco  #196 (line in Coconut source)
def getBytes(n: int) -> Get[bytes]:  #196 (line in Coconut source)
    """
    getBytes :: Int -> Get ByteString
    -- the next n bytes; fails if there aren't that many
    """  #200 (line in Coconut source)
    if n >= 0:  #203 (line in Coconut source)
        return _coconut_tail_call_of(Get)(_Read(_coconut_partial(_take, n)))  #202 (line in Coconut source)
    return _coconut_tail_call_of(Get.__fail__)("getBytes: negative length requested")  #204 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getBytes)  #196 (line in Coconut source)


getByteString = getBytes  #208 (line in Coconut source)
getLazyByteString = getBytes  #209 (line in Coconut source)
getShortByteString = getBytes  #210 (line in Coconut source)


# Containers:


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #216 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #216 (line in Coconut source)

@_coconut_tco  #219 (line in Coconut source)
def getTwoOf(first: Get[_coconut_typevar_A_7], second: Get[_coconut_typevar_B_1]) -> Get[(_coconut.typing.Tuple[_coconut_typevar_A_7, _coconut_typevar_B_1])]:  #216 (line in Coconut source)
    """
    getTwoOf :: Get a -> Get b -> Get (a, b)
    """  #219 (line in Coconut source)
    return _coconut_tail_call_of(first.__bind__)(lambda x: second.__fmap__(lambda y: (x, y)))  #220 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getTwoOf)  #216 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #223 (line in Coconut source)

@_coconut_tco  #227 (line in Coconut source)
def getListOf(m: Get[_coconut_typevar_A_8]) -> Get[T.List[_coconut_typevar_A_8]]:  #223 (line in Coconut source)
    """
    getListOf :: Get a -> Get [a]
    -- how many there are, as a Word64, and then each one
    """  #227 (line in Coconut source)
    return _coconut_tail_call_of(getWord64be.__bind__)(lambda n: _get_many(n, asGet(m), None))  #228 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getListOf)  #223 (line in Coconut source)


_coconut_typevar_E_0 = _coconut.typing.TypeVar("_coconut_typevar_E_0", infer_variance=True)  #231 (line in Coconut source)

@_coconut_tco  #235 (line in Coconut source)
def getIArrayOf(index: Get[T.Any], elem: Get[_coconut_typevar_E_0]) -> Get[Array[_coconut_typevar_E_0]]:  #231 (line in Coconut source)
    """
    getIArrayOf :: (Ix i, IArray a e) => Get i -> Get e -> Get (a i e)
    -- the bounds, and then a list
    """  #235 (line in Coconut source)
    return _coconut_tail_call_of(getTwoOf(index, index).__bind__)(lambda bnds: getListOf(elem).__fmap__(_coconut_partial(listArray, bnds)))  #236 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getIArrayOf)  #231 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #239 (line in Coconut source)

@_coconut_tco  #242 (line in Coconut source)
def getTreeOf(m: Get[_coconut_typevar_A_9]) -> Get[Tree[_coconut_typevar_A_9]]:  #239 (line in Coconut source)
    """
    getTreeOf :: Get a -> Get (Tree a)
    """  #242 (line in Coconut source)
    return _coconut_tail_call_of(m.__bind__)(lambda x: getListOf(getTreeOf(m)).__fmap__(lambda children: Node(x, children)))  #243 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getTreeOf)  #239 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #246 (line in Coconut source)

@_coconut_tco  #249 (line in Coconut source)
def getSeqOf(m: Get[_coconut_typevar_A_10]) -> Get[Seq[_coconut_typevar_A_10]]:  #246 (line in Coconut source)
    """
    getSeqOf :: Get a -> Get (Seq a)
    """  #249 (line in Coconut source)
    return _coconut_tail_call_of(getListOf(m).__fmap__)(lambda xs: Seq(*xs))  #250 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getSeqOf)  #246 (line in Coconut source)


_coconut_typevar_K_0 = _coconut.typing.TypeVar("_coconut_typevar_K_0", infer_variance=True)  #253 (line in Coconut source)
_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #253 (line in Coconut source)

@_coconut_tco  #256 (line in Coconut source)
def getMapOf(key: Get[_coconut_typevar_K_0], value: Get[_coconut_typevar_A_11]) -> Get[T.Mapping[_coconut_typevar_K_0, _coconut_typevar_A_11]]:  #253 (line in Coconut source)
    """
    getMapOf :: Ord k => Get k -> Get a -> Get (Map k a)
    """  #256 (line in Coconut source)
    return _coconut_tail_call_of(getListOf(getTwoOf(key, value)).__fmap__)(frozendict)  #257 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getMapOf)  #253 (line in Coconut source)


getIntMapOf = getMapOf  #260 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #263 (line in Coconut source)

@_coconut_tco  #266 (line in Coconut source)
def getSetOf(m: Get[_coconut_typevar_A_12]) -> Get[T.FrozenSet[_coconut_typevar_A_12]]:  #263 (line in Coconut source)
    """
    getSetOf :: Ord a => Get a -> Get (Set a)
    """  #266 (line in Coconut source)
    return _coconut_tail_call_of(getListOf(m).__fmap__)(frozenset)  #267 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getSetOf)  #263 (line in Coconut source)


getIntSetOf = getSetOf  #270 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #273 (line in Coconut source)

@_coconut_tco  #277 (line in Coconut source)
def getMaybeOf(m: Get[_coconut_typevar_A_13]) -> Get[Maybe[_coconut_typevar_A_13]]:  #273 (line in Coconut source)
    """
    getMaybeOf :: Get a -> Get (Maybe a)
    -- a byte that's 0 for Nothing, and otherwise the value after it
    """  #277 (line in Coconut source)
    return _coconut_tail_call_of(getWord8.__bind__)(  #278 (line in Coconut source)
        lambda tag: Get.__pure__(nothing) if tag == 0 else asGet(m).__fmap__(Just))  #279 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getMaybeOf)  #273 (line in Coconut source)


_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #283 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #283 (line in Coconut source)

@_coconut_tco  #287 (line in Coconut source)
def getEitherOf(left: Get[_coconut_typevar_A_14], right: Get[_coconut_typevar_B_2]) -> Get[Either[_coconut_typevar_A_14, _coconut_typevar_B_2]]:  #283 (line in Coconut source)
    """
    getEitherOf :: Get a -> Get b -> Get (Either a b)
    -- a byte that's 0 for a Left, and then the value
    """  #287 (line in Coconut source)
    return _coconut_tail_call_of(getWord8.__bind__)(  #288 (line in Coconut source)
        lambda tag: asGet(left).__fmap__(Left) if tag == 0 else asGet(right).__fmap__(Right))  #289 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getEitherOf)  #283 (line in Coconut source)


_coconut_typevar_A_15 = _coconut.typing.TypeVar("_coconut_typevar_A_15", infer_variance=True)  #293 (line in Coconut source)

@_coconut_tco  #297 (line in Coconut source)
def getNested(size: Get[int], m: Get[_coconut_typevar_A_15]) -> Get[_coconut_typevar_A_15]:  #293 (line in Coconut source)
    """
    getNested :: Get Int -> Get a -> Get a
    -- reads a size, and then runs m on exactly that many bytes
    """  #297 (line in Coconut source)
    return _coconut_tail_call_of(size.__bind__)(lambda n: isolate(n, m))  #298 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getNested)  #293 (line in Coconut source)


__all__ = [  #301 (line in Coconut source)
    "Get",  #302 (line in Coconut source)
    "runGet",  #303 (line in Coconut source)
    "runGetLazy",  #304 (line in Coconut source)
    "runGetState",  #305 (line in Coconut source)
    "runGetLazyState",  #306 (line in Coconut source)
    "Result",  #307 (line in Coconut source)
    "Fail",  #308 (line in Coconut source)
    "Partial",  #309 (line in Coconut source)
    "Done",  #310 (line in Coconut source)
    "runGetPartial",  #311 (line in Coconut source)
    "runGetChunk",  #312 (line in Coconut source)
    "ensure",  #313 (line in Coconut source)
    "isolate",  #314 (line in Coconut source)
    "label",  #315 (line in Coconut source)
    "skip",  #316 (line in Coconut source)
    "uncheckedSkip",  #317 (line in Coconut source)
    "lookAhead",  #318 (line in Coconut source)
    "lookAheadM",  #319 (line in Coconut source)
    "lookAheadE",  #320 (line in Coconut source)
    "uncheckedLookAhead",  #321 (line in Coconut source)
    "bytesRead",  #322 (line in Coconut source)
    "getBytes",  #323 (line in Coconut source)
    "remaining",  #324 (line in Coconut source)
    "isEmpty",  #325 (line in Coconut source)
    "getWord8",  #326 (line in Coconut source)
    "getInt8",  #327 (line in Coconut source)
    "getByteString",  #328 (line in Coconut source)
    "getLazyByteString",  #329 (line in Coconut source)
    "getShortByteString",  #330 (line in Coconut source)
    "getWord16be",  #331 (line in Coconut source)
    "getWord32be",  #332 (line in Coconut source)
    "getWord64be",  #333 (line in Coconut source)
    "getInt16be",  #334 (line in Coconut source)
    "getInt32be",  #335 (line in Coconut source)
    "getInt64be",  #336 (line in Coconut source)
    "getWord16le",  #337 (line in Coconut source)
    "getWord32le",  #338 (line in Coconut source)
    "getWord64le",  #339 (line in Coconut source)
    "getInt16le",  #340 (line in Coconut source)
    "getInt32le",  #341 (line in Coconut source)
    "getInt64le",  #342 (line in Coconut source)
    "getWordhost",  #343 (line in Coconut source)
    "getWord16host",  #344 (line in Coconut source)
    "getWord32host",  #345 (line in Coconut source)
    "getWord64host",  #346 (line in Coconut source)
    "getTwoOf",  #347 (line in Coconut source)
    "getListOf",  #348 (line in Coconut source)
    "getIArrayOf",  #349 (line in Coconut source)
    "getTreeOf",  #350 (line in Coconut source)
    "getSeqOf",  #351 (line in Coconut source)
    "getMapOf",  #352 (line in Coconut source)
    "getIntMapOf",  #353 (line in Coconut source)
    "getSetOf",  #354 (line in Coconut source)
    "getIntSetOf",  #355 (line in Coconut source)
    "getMaybeOf",  #356 (line in Coconut source)
    "getEitherOf",  #357 (line in Coconut source)
    "getNested"]  #358 (line in Coconut source)
